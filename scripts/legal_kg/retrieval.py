"""Dense retrieval and optional lexical control over an independent KG corpus."""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import sys
import unicodedata
import uuid
from collections import Counter, defaultdict
from pathlib import Path

from .graph import Graph, build_corpus, build_graph, expand


PAPER_MODEL = "tencent/KaLM-Embedding-Gemma3-12B-2511"
BGE_MODEL = "BAAI/bge-m3"
BGE_REVISION = "5617a9f61b028005a4858fdac845db406aefb181"
QUERY_INSTRUCTION = ("Instruct: Given a description of a road traffic case in Vietnam, "
                     "retrieve the applicable Vietnamese statutory provisions.\nQuery: ")
DOC_LENGTHS = {"article": 512, "clause": 256, "point": 256, "sentence": 512, "naive100w": 256}
TOKEN_PATTERN = re.compile(r"[^\W_]+", re.UNICODE)


def _digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(part)
    return h.hexdigest()


def _write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def build_artifacts(input_path: Path, output: Path, levels: list[str]) -> dict:
    data = build_graph(input_path)
    graph = Graph(data)
    corpora = {level: build_corpus(graph, level) for level in levels}
    if not all(corpora.values()):
        raise ValueError("Không có nội dung điều luật để lập chỉ mục.")
    # A dense index remains valid if every indexed record is unchanged.  This
    # permits graph-only citation/metadata updates without re-encoding texts.
    reusable = {}
    old_graph = output / "graph.json"
    if old_graph.is_file():
        old_graph_sha = _digest(old_graph)
        for level, corpus in corpora.items():
            try:
                old_corpus = output / f"corpus-{level}.json"
                old_meta = json.loads((output / f"dense-{level}.json").read_text(encoding="utf-8"))
                index_name = old_meta.get("index_file", f"dense-{level}.faiss")
                if Path(index_name).name != index_name:
                    continue
                if (old_meta.get("version") == 1 and old_meta.get("level") == level
                        and old_meta.get("graph_sha256") == old_graph_sha
                        and old_meta.get("corpus_sha256") == _digest(old_corpus)
                        and old_meta.get("index_sha256") == _digest(output / index_name)
                        and json.loads(old_corpus.read_text(encoding="utf-8")) == corpus):
                    reusable[level] = old_meta
            except (OSError, ValueError, KeyError, TypeError):
                continue
    output.mkdir(parents=True, exist_ok=True)
    _write_json(output / "graph.json", data)
    for level, corpus in corpora.items():
        corpus_path = output / f"corpus-{level}.json"
        _write_json(corpus_path, corpus)
        _write_json(output / f"corpus-{level}.meta.json", {
            "graph_sha256": _digest(output / "graph.json"), "corpus_sha256": _digest(corpus_path)})
        if level in reusable:
            meta = reusable[level]
            meta["graph_sha256"] = _digest(output / "graph.json")
            meta["corpus_sha256"] = _digest(corpus_path)
            _write_json(output / f"dense-{level}.json", meta)
    return {"documents": len(data["documents"]), "nodes": len(data["nodes"]),
            "edges": len(data["edges"]), "references": data["stats"],
            "reused_dense_levels": sorted(reusable),
            "skipped_annexes": data["skipped_annexes"],
            "corpora": {level: {"chunks": len(corpus),
                                  "mean_words": sum(len(c["text"].split()) for c in corpus) / len(corpus)}
                        for level, corpus in corpora.items()}}


def load_artifacts(path: Path, level: str, *, allow_stale: bool = False) -> tuple[Graph, list[dict]]:
    data = json.loads((path / "graph.json").read_text(encoding="utf-8"))
    if data.get("version") != 1:
        raise ValueError("Phiên bản đồ thị không được hỗ trợ.")
    if not allow_stale:
        for doc in data["documents"].values():
            source = Path(doc["extracted_path"])
            if not source.is_file() or _digest(source) != doc["extracted_sha256"]:
                raise ValueError(f"Dữ liệu trích xuất đã thay đổi hoặc không tồn tại: {source}; hãy build lại.")
    corpus_path = path / f"corpus-{level}.json"
    corpus_meta = json.loads((path / f"corpus-{level}.meta.json").read_text(encoding="utf-8"))
    if (_digest(path / "graph.json") != corpus_meta["graph_sha256"]
            or _digest(corpus_path) != corpus_meta["corpus_sha256"]):
        raise ValueError("Corpus không khớp với đồ thị; hãy build lại cấp này.")
    corpus = json.loads(corpus_path.read_text(encoding="utf-8"))
    if not corpus or any(c["node_id"] not in data["nodes"] for c in corpus):
        raise ValueError("Corpus rỗng hoặc không khớp với đồ thị.")
    return Graph(data), corpus


def _libraries():
    try:
        import numpy as np
        import faiss
    except ImportError as exc:
        raise RuntimeError("Cần numpy và faiss; cài requirements-retrieval.txt.") from exc
    return np, faiss


class Encoder:
    """KaLM's manual last-token pooling, or an explicitly selected ST model."""
    def __init__(self, backend: str, model: str, revision: str | None, device: str,
                 download: bool, trust_remote_code: bool = False):
        if not download:
            os.environ.setdefault("HF_HUB_OFFLINE", "1")
        import torch
        if device == "auto":
            device = "cuda" if torch.cuda.is_available() else "cpu"
        if device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("Không có CUDA khả dụng.")
        self.backend, self.device, self.torch = backend, device, torch
        self.precision = ("bfloat16" if backend == "kalm" else "float16") if device == "cuda" else "float32"
        options = {"revision": revision, "local_files_only": not download,
                   "trust_remote_code": trust_remote_code}
        if backend == "kalm":
            from transformers import AutoModel, AutoTokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(model, **options)
            dtype = torch.bfloat16 if device == "cuda" else torch.float32
            self.model = AutoModel.from_pretrained(model, torch_dtype=dtype, **options).to(device).eval()
        elif backend == "sentence-transformers":
            from sentence_transformers import SentenceTransformer
            model_options = {"torch_dtype": torch.float16} if device == "cuda" else {}
            self.model = SentenceTransformer(model, device=device, model_kwargs=model_options, **options)
        else:
            raise ValueError(f"Encoder không hợp lệ: {backend}")

    def encode(self, texts: list[str], *, is_query: bool, max_length: int, batch_size: int):
        np, _ = _libraries()
        if not texts or batch_size < 1 or max_length < 1:
            raise ValueError("Cần văn bản, batch-size và max-length hợp lệ.")
        if self.backend == "kalm":
            torch = self.torch
            if is_query:
                texts = [QUERY_INSTRUCTION + text for text in texts]
            batches = []
            for i in range(0, len(texts), batch_size):
                inputs = self.tokenizer(texts[i:i + batch_size], padding=True, truncation=True,
                                        max_length=max_length, return_tensors="pt").to(self.device)
                with torch.no_grad():
                    hidden = self.model(input_ids=inputs["input_ids"],
                                        attention_mask=inputs["attention_mask"]).last_hidden_state
                mask = inputs["attention_mask"]
                last = mask.cumsum(1).argmax(1)
                vectors = hidden[torch.arange(hidden.size(0), device=hidden.device), last]
                batches.append(torch.nn.functional.normalize(vectors.float(), dim=-1).cpu().numpy())
            vectors = np.concatenate(batches, axis=0)
        else:
            self.model.max_seq_length = max_length
            vectors = self.model.encode(texts, batch_size=batch_size, normalize_embeddings=True,
                                        convert_to_numpy=True, show_progress_bar=False)
        vectors = np.asarray(vectors, dtype="float32")
        if vectors.ndim != 2 or len(vectors) != len(texts) or not np.isfinite(vectors).all():
            raise ValueError("Embedding sai kích thước hoặc không hữu hạn.")
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        if np.any(norms == 0):
            raise ValueError("Embedding có vector rỗng.")
        return np.ascontiguousarray(vectors / norms, dtype="float32")


def build_dense(path: Path, level: str, *, backend: str = "sentence-transformers", model: str | None = None,
                revision: str | None = None, device: str = "auto", download: bool = False,
                trust_remote_code: bool = False, batch_size: int = 8,
                max_length: int | None = None, encoder=None) -> dict:
    _, corpus = load_artifacts(path, level)
    if batch_size < 1:
        raise ValueError("batch-size phải lớn hơn 0.")
    model = model or (PAPER_MODEL if backend == "kalm" else BGE_MODEL)
    if model == BGE_MODEL and revision is None:
        revision = BGE_REVISION
    if max_length is not None and max_length < 1:
        raise ValueError("max-length phải lớn hơn 0.")
    max_length = max_length or DOC_LENGTHS[level]
    np, faiss = _libraries()
    encoder = encoder or Encoder(backend, model, revision, device, download, trust_remote_code)
    index = None
    for start in range(0, len(corpus), batch_size):
        batch = [c["text"] for c in corpus[start:start + batch_size]]
        vectors = encoder.encode(batch, is_query=False, max_length=max_length, batch_size=batch_size)
        vectors = np.ascontiguousarray(vectors, dtype="float32")
        if index is None:
            index = faiss.IndexFlatIP(vectors.shape[1])
        index.add(vectors)
        if (start // batch_size) % max(1, 100 // batch_size) == 0 or start + batch_size >= len(corpus):
            print(f"Embedding {min(start + batch_size, len(corpus))}/{len(corpus)}", file=sys.stderr, flush=True)
    generation = uuid.uuid4().hex
    tmp = path / f".dense-{level}-{generation}.faiss.tmp"
    target = path / f"dense-{level}-{generation}.faiss"
    # FAISS native fopen fails on non-ASCII Windows paths (e.g. "Đồ_án");
    # serialize in memory and let Python write the Unicode path.
    tmp.write_bytes(faiss.serialize_index(index).tobytes())
    tmp.replace(target)
    metadata = {"version": 1, "level": level, "backend": backend, "model": model,
                "revision": revision, "trust_remote_code": trust_remote_code,
                "index_precision": getattr(encoder, "precision", "external"),
                "document_max_length": max_length, "query_max_length": 2048,
                "chunks": len(corpus), "dimensions": index.d,
                "index_file": target.name,
                "graph_sha256": _digest(path / "graph.json"),
                "corpus_sha256": _digest(path / f"corpus-{level}.json"),
                "index_sha256": _digest(target)}
    _write_json(path / f"dense-{level}.json", metadata)
    return metadata


def load_dense(path: Path, level: str):
    metadata = json.loads((path / f"dense-{level}.json").read_text(encoding="utf-8"))
    if metadata.get("version") != 1 or metadata.get("level") != level:
        raise ValueError("Metadata chỉ mục không khớp phiên bản hoặc cấp corpus.")
    index_name = metadata.get("index_file", f"dense-{level}.faiss")
    if Path(index_name).name != index_name:
        raise ValueError("Đường dẫn chỉ mục không hợp lệ.")
    index_path = path / index_name
    for name, file in (("graph_sha256", path / "graph.json"),
                       ("corpus_sha256", path / f"corpus-{level}.json"),
                       ("index_sha256", index_path)):
        if _digest(file) != metadata[name]:
            raise ValueError(f"Chỉ mục không khớp {file.name}; hãy index lại.")
    np, faiss = _libraries()
    index = faiss.deserialize_index(np.frombuffer(index_path.read_bytes(), dtype=np.uint8))
    if index.ntotal != metadata["chunks"] or index.d != metadata["dimensions"]:
        raise ValueError("Kích thước chỉ mục không khớp metadata.")
    return index, metadata


def tokenize(text: str) -> list[str]:
    return TOKEN_PATTERN.findall(unicodedata.normalize("NFC", text).casefold())


class LexicalControl:
    """Optional BM25 baseline; not the paper's dense retrieval condition."""
    def __init__(self, corpus: list[dict]):
        self.docs = [Counter(tokenize(item["text"])) for item in corpus]
        self.lengths = [sum(doc.values()) for doc in self.docs]
        self.avg = sum(self.lengths) / len(self.lengths) if self.lengths else 0
        self.postings = defaultdict(list)
        for i, doc in enumerate(self.docs):
            for token, count in doc.items():
                self.postings[token].append((i, count))

    def search(self, query: str, top_k: int) -> list[tuple[int, float]]:
        scores = defaultdict(float)
        n = len(self.docs)
        for token in set(tokenize(query)):
            posting = self.postings.get(token, [])
            if not posting:
                continue
            idf = math.log(1 + (n - len(posting) + 0.5) / (len(posting) + 0.5))
            for idx, count in posting:
                denom = count + 1.2 * (0.25 + 0.75 * self.lengths[idx] / self.avg)
                scores[idx] += idf * count * 2.2 / denom
        return sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))[:top_k]


class KGIndex:
    def __init__(self, graph: Graph, corpus: list[dict], *, dense=None, encoder=None,
                 metadata: dict | None = None):
        self.graph, self.corpus, self.dense, self.encoder = graph, corpus, dense, encoder
        self.metadata = metadata or {}
        self.lexical = None

    def search(self, query: str, *, top_k: int = 5, mode: str = "dense", expansion: str = "base") -> dict:
        if not query.strip() or top_k < 1:
            raise ValueError("Cần câu hỏi không rỗng và top-k >= 1.")
        if expansion not in {"base", "parent", "cited", "combined"}:
            raise ValueError("Kiểu mở rộng không hợp lệ.")
        if mode == "bm25":
            if self.lexical is None:
                self.lexical = LexicalControl(self.corpus)
            pairs = self.lexical.search(query, top_k)
        elif mode == "dense":
            if self.dense is None or self.encoder is None:
                raise ValueError("Chưa xây dựng chỉ mục dense hoặc chưa tải encoder.")
            vector = self.encoder.encode([query], is_query=True,
                                         max_length=self.metadata.get("query_max_length", 2048), batch_size=1)
            scores, indices = self.dense.search(vector, min(top_k, len(self.corpus)))
            pairs = [(int(i), float(s)) for i, s in zip(indices[0], scores[0]) if i >= 0]
        else:
            raise ValueError(f"Phương pháp retrieval không hợp lệ: {mode}")
        results = []
        for rank, (idx, score) in enumerate(pairs, 1):
            chunk = self.corpus[idx]
            source = self.graph.data["documents"][chunk["document"]]
            results.append({"rank": rank, "score": score, "source": source["source"],
                            "metadata": source["metadata"], "citation": self.graph.citation(chunk["node_id"]),
                            "chunk": chunk, "expansions": expand(self.graph, chunk, expansion)})
        return {"query": query, "mode": mode, "expansion": expansion, "results": results}
