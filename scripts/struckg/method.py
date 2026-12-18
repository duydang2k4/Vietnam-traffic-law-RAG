"""StrucKG: truy hồi đơn vị điểm/khoản + mở rộng dẫn chiếu hai chiều + ghép ngữ cảnh có cấu trúc.

Các bước
1. Truy hồi trên corpus cấp ``point`` của Legal KG (điểm; khoản không có điểm), bằng
   hybrid BM25 (bm25s, cùng tokenizer với StrucChunk) + dense BGE-M3, hợp nhất RRF k=60
   với 2×top_k ứng viên mỗi bên như StrucChunk. Vector dense nhúng đơn vị kèm breadcrumb
   kiểu StrucChunk (``contextual.py``); BM25 và văn bản đưa vào ngữ cảnh không đổi.
2. Với mỗi đơn vị, mở rộng:
   * ngược: các quy định dẫn chiếu tới đơn vị (hoặc khoản chứa nó), lọc theo nhãn cạnh
     (``edges.allowed``); từ cạnh ``aggravation`` đi thêm một bước tới hệ quả/ngăn chặn;
   * xuôi: các đích mà đơn vị dẫn chiếu tới (như ``cited`` của Legal KG);
   * cha (tùy chọn): khoản/điều chứa đơn vị (như ``parent`` của Legal KG).
   Mỗi phần mở rộng được hiển thị kèm câu dẫn của khoản (nơi ghi mức phạt).
3. ``assemble``: lấy theo thứ hạng đến hết ngân sách từ, phần mở rộng chỉ vào sau đơn vị
   gốc; trình bày gom theo văn bản/điều, đúng thứ tự văn bản, có breadcrumb.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path

from ..legal_kg.graph import Graph, expand
from .edges import SECOND_HOP, DocumentEdges, allowed, load_edges


@dataclass(frozen=True)
class Config:
    retrieval: str = "hybrid"      # hybrid | dense | bm25
    embedding: str = "breadcrumb"  # breadcrumb (contextual.py, kiểu StrucChunk) | plain (văn bản Legal KG)
    reverse: str = "filtered"      # filtered | filtered_no_other | all | none
    competence: str = "base"       # base | wide (mẫu nhận diện câu hỏi thẩm quyền, edges.allowed)
    second_hop: bool = True
    forward: bool = True
    parent: bool = False
    rrf_k: int = 60

    def with_(self, **changes) -> "Config":
        return replace(self, **changes)


# Cấu hình chính (chọn trên dev v3) và các biến thể ablation. Nhúng breadcrumb được đưa vào cấu hình
# chính sau khi thử trên dev v3 (coverage@1000w 0.933 -> 0.974, không câu nào giảm; v2 không đổi).
MAIN = Config()
ABLATIONS = {
    "full": MAIN,
    "no_reverse": MAIN.with_(reverse="none", second_hop=False),
    "no_filter": MAIN.with_(reverse="all"),
    "no_second_hop": MAIN.with_(second_hop=False),
    "no_forward": MAIN.with_(forward=False),
    "with_parent": MAIN.with_(parent=True),
    "dense_only": MAIN.with_(retrieval="dense"),
    "no_breadcrumb_embedding": MAIN.with_(embedding="plain"),
    # Ứng viên tinh chỉnh trên dev 40 (scenario_v5/preregistration.md, Sửa đổi 1).
    "no_other_reverse": MAIN.with_(reverse="filtered_no_other"),
    "wide_competence": MAIN.with_(competence="wide"),
}


class BM25:
    """bm25s with the same defaults and tokenizer as the StrucChunk index."""

    def __init__(self, texts: list[str]):
        import bm25s
        from ..legal_extractor.retrieval import tokenize
        self.tokenize = tokenize
        self.model = bm25s.BM25()
        self.model.index([tokenize(t) for t in texts], show_progress=False)

    def search(self, query: str, top_k: int) -> list[int]:
        tokens = [t for t in self.tokenize(query) if t in self.model.vocab_dict]
        if not tokens:
            return []
        scores = self.model.get_scores(tokens)
        pairs = sorted(((i, float(s)) for i, s in enumerate(scores) if s > 0), key=lambda p: (-p[1], p[0]))
        return [i for i, _ in pairs[:top_k]]


def reciprocal_rank_fusion(rankings: list[list[int]], k: int = 60) -> list[int]:
    score: dict[int, float] = {}
    for ranking in rankings:
        for rank, i in enumerate(ranking, 1):
            score[i] = score.get(i, 0.0) + 1.0 / (k + rank)
    return [i for i, _ in sorted(score.items(), key=lambda p: (-p[1], p[0]))]


class StrucKG:
    def __init__(self, graph: Graph, corpus: list[dict], edges: dict[str, DocumentEdges], *,
                 dense=None, encoder=None, metadata: dict | None = None, bm25: BM25 | None = None,
                 breadcrumb_dense=None):
        if corpus and corpus[0].get("granularity") != "point":
            raise ValueError("StrucKG dùng corpus cấp point của Legal KG.")
        self.graph, self.corpus, self.edges = graph, corpus, edges
        self.dense, self.encoder, self.metadata = dense, encoder, metadata or {}
        self.bm25 = bm25
        self.dense_by_embedding = {"plain": dense, "breadcrumb": breadcrumb_dense}
        self._rendered: dict[str, dict] = {}

    @classmethod
    def load(cls, kg_dir: Path, extracted: Path, *, encoder=None, with_dense: bool = True) -> "StrucKG":
        from ..legal_kg.retrieval import load_artifacts, load_dense
        from .contextual import load_contextual_dense
        graph, corpus = load_artifacts(Path(kg_dir), "point")
        dense, metadata = load_dense(Path(kg_dir), "point") if with_dense else (None, None)
        breadcrumb = load_contextual_dense(Path(kg_dir)) if with_dense else None
        return cls(graph, corpus, load_edges(Path(extracted)), dense=dense, encoder=encoder, metadata=metadata,
                   breadcrumb_dense=breadcrumb[0] if breadcrumb else None)

    # 1. Truy hồi -----------------------------------------------------------------------------
    def _dense(self, query: str, top_k: int, embedding: str = "plain") -> list[int]:
        dense = self.dense_by_embedding.get(embedding)
        if dense is None or self.encoder is None:
            raise ValueError(f"Chưa tải chỉ mục dense '{embedding}' hoặc encoder.")
        vector = self.encoder.encode([query], is_query=True,
                                     max_length=self.metadata.get("query_max_length", 2048), batch_size=1)
        _, indices = dense.search(vector, min(top_k, len(self.corpus)))
        return [int(i) for i in indices[0] if i >= 0]

    def _bm25(self, query: str, top_k: int) -> list[int]:
        if self.bm25 is None:
            self.bm25 = BM25([c["text"] for c in self.corpus])
        return self.bm25.search(query, top_k)

    def rank(self, query: str, top_k: int, config: Config = MAIN) -> list[int]:
        if not query.strip() or top_k < 1:
            raise ValueError("Cần câu hỏi không rỗng và top-k >= 1.")
        if config.retrieval == "dense":
            return self._dense(query, top_k, config.embedding)
        if config.retrieval == "bm25":
            return self._bm25(query, top_k)
        if config.retrieval != "hybrid":
            raise ValueError(f"Kiểu truy hồi không hợp lệ: {config.retrieval}")
        return reciprocal_rank_fusion([self._dense(query, 2 * top_k, config.embedding), self._bm25(query, 2 * top_k)],
                                      k=config.rrf_k)[:top_k]

    # 2. Mở rộng ------------------------------------------------------------------------------
    def render(self, node_id: str) -> dict:
        """Node text with the clause lead-in for a point, as Legal KG renders expansions."""
        if node_id not in self._rendered:
            members = self.graph.sentences(node_id)
            self._rendered[node_id] = self.graph.render(node_id, self.graph.context_sentences(node_id, members)
                                                        + members)
        return self._rendered[node_id]

    def reverse_nodes(self, chunk: dict, query: str, config: Config) -> list[tuple[str, str]]:
        """(graph node id, label) reached by reverse edges from ``chunk``."""
        if config.reverse == "none":
            return []
        node = self.graph.nodes[chunk["node_id"]]
        doc = self.edges.get(node["document"])
        if doc is None or node.get("local_id") not in doc.nodes:
            return []
        out: dict[str, str] = {}
        for source, label in doc.reverse(node["local_id"]):
            if not allowed(label, query, config.reverse, config.competence):
                continue
            out.setdefault(source, label)
            if config.second_hop and label == "aggravation":
                for second, label2 in doc.reverse(source):
                    if label2 in SECOND_HOP:
                        out.setdefault(second, f"{label2}@2")
        prefix = f"{node['document']}::"
        return [(prefix + s, label) for s, label in out.items() if prefix + s in self.graph.nodes]

    def expansions(self, chunk: dict, query: str, config: Config = MAIN) -> list[dict]:
        """Ordered expansions of one retrieved unit: reverse, then forward, then parent."""
        result, seen = [], {chunk["node_id"]}
        for node_id, label in self.reverse_nodes(chunk, query, config):
            if node_id not in seen:
                seen.add(node_id)
                result.append({"relation": "reverse", "label": label, "node_id": node_id, **self.render(node_id)})
        if config.forward or config.parent:
            for x in expand(self.graph, chunk, "combined"):
                if x["relation"] == "cited" and not config.forward or x["relation"] == "parent" and not config.parent:
                    continue
                if x["node_id"] not in seen:
                    seen.add(x["node_id"])
                    result.append({**x, "label": x["relation"]})
        # parent last: it is the costliest expansion.
        return sorted(result, key=lambda x: x["relation"] == "parent")

    def search(self, query: str, *, top_k: int = 30, config: Config = MAIN) -> dict:
        results = []
        for rank, i in enumerate(self.rank(query, top_k, config), 1):
            chunk = self.corpus[i]
            results.append({"rank": rank, "chunk": chunk, "citation": self.graph.citation(chunk["node_id"]),
                            "expansions": self.expansions(chunk, query, config)})
        return {"query": query, "config": config.__dict__, "results": results}

    # 3. Ghép ngữ cảnh ------------------------------------------------------------------------
    def assemble(self, search_result: dict, budget_words: int = 1000) -> dict:
        """Fill ``budget_words`` in rank order (an expansion only after its unit), then lay the chosen
        sentences out per document and article in document order with breadcrumbs."""
        chosen: dict[str, set[str]] = {}
        words = 0

        def cost(ids: list[str]) -> int:
            return sum(len(self.graph.nodes[s]["text"].split()) for s in ids
                       if s not in chosen.get(self.graph.nodes[s]["document"], ()))

        def take(ids: list[str]) -> None:
            for s in ids:
                chosen.setdefault(self.graph.nodes[s]["document"], set()).add(s)

        for hit in search_result["results"]:
            members = hit["chunk"]["sentence_ids"]
            unit = self.graph.context_sentences(hit["chunk"]["node_id"], members) + members
            if words + cost(unit) > budget_words:
                continue
            words += cost(unit)
            take(unit)
            for x in hit["expansions"]:
                if words + cost(x["sentence_ids"]) <= budget_words:
                    words += cost(x["sentence_ids"])
                    take(x["sentence_ids"])
        parts = []
        for document, ids in chosen.items():
            meta = self.graph.data["documents"][document]["metadata"]
            title = " ".join(x for x in (meta.get("type"), meta.get("number")) if x) or document
            parts.append(f"## {title}")
            parts.append(self.graph.render(next(iter(ids)), sorted(ids, key=lambda s: self.graph.nodes[s]["order"]))
                         ["text"])
        return {"words": words, "text": "\n\n".join(parts),
                "citations": self.graph.covering_citations([s for ids in chosen.values() for s in ids])}

