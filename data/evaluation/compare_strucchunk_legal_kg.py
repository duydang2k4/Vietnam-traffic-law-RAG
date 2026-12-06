"""So sánh StrucChunk và Legal KG trên cùng bộ câu hỏi, cùng model và cùng thước đo.

Hai pipeline có bộ đánh giá riêng với định nghĩa khác nhau (hit theo block của
StrucChunk; recall trích dẫn theo cấp của Legal KG), nên số liệu không so trực
tiếp được. Script này chấm mọi kết quả chỉ từ ``source_segments`` (block ID và
node ID cấu trúc) mà cả hai pipeline đều giữ:

* ``target_recall@k`` / ``targets_all@k``: như ``legal_extractor.evaluate``, một
  đích được tính trúng khi bất kỳ block nào của nó có trong ngữ cảnh (macro theo câu).
* ``cite_<cấp>@k``: recall trích dẫn strict theo cấp như ``src/metrics.py`` của bài
  báo, gộp (micro) qua câu hỏi; nhãn không có cấp đó bị loại khỏi mẫu số.
* ``words@k``: số từ nguồn *khác nhau* được đưa vào ngữ cảnh (gộp khoảng ký tự
  trùng nhau), không tính breadcrumb/tiêu đề lặp. ``raw_words@k`` là số từ của
  toàn bộ văn bản chunk/mở rộng (đã bỏ trùng theo nội dung).
* ``@budget``: duyệt kết quả theo thứ hạng (mỗi kết quả kèm phần mở rộng của nó),
  nhận nguyên một mục nếu tổng từ nguồn khác nhau vẫn <= ngân sách, ngược lại bỏ
  qua mục đó và xét mục kế tiếp; xét tối đa ``--depth`` kết quả.

Trích đoạn dẫn chiếu 200 ký tự trong văn bản StrucChunk được tính vào raw_words
nhưng không được tính trúng (giống bộ đánh giá gốc).

Chạy tại thư mục gốc:
    python data/evaluation/compare_strucchunk_legal_kg.py
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from scripts.legal_extractor.docx_reader import iter_paragraphs  # noqa: E402

KS = (1, 5, 10)
BUDGETS = (500, 1000, 2000)
CUTS = ("article", "clause", "point")
KG_LEVELS = ("sentence", "point", "clause", "article", "naive100w")
KG_EXPANSIONS = ("base", "parent", "cited", "combined")


def block_texts(extracted: Path) -> dict:
    texts = {}
    for path in sorted(extracted.glob("*/document.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        name = doc["source"]["filename"]
        for block in doc["blocks"]:
            for para in iter_paragraphs(block):
                texts[(name, para["id"])] = para["text"]
    return texts


def item(filename: str, text: str, segments: list[dict]) -> dict:
    return {"filename": filename, "text": text,
            "segments": [(s["block_id"], s["start"], s["end"], s.get("source_node_id") or "")
                         for s in segments]}


class Context:
    """Distinct source text delivered so far, with incremental word counts."""

    def __init__(self, texts: dict):
        self.texts = texts
        self.intervals: dict[tuple, list[list[int]]] = defaultdict(list)
        self.block_words: dict[tuple, int] = {}
        self.words = 0
        self.raw_texts: set[str] = set()
        self.blocks: set[tuple] = set()
        self.nodes: set[tuple] = set()

    def _count(self, key, intervals) -> int:
        text = self.texts.get(key, "")
        return sum(len(text[a:b].split()) for a, b in intervals)

    def _merged(self, key, extra) -> list[list[int]]:
        spans = sorted([*self.intervals[key], *extra])
        merged: list[list[int]] = []
        for a, b in spans:
            if merged and a <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], b)
            else:
                merged.append([a, b])
        return merged

    def cost(self, it: dict) -> int:
        """Extra distinct words that adding ``it`` would cost."""
        extra = defaultdict(list)
        for block, a, b, _ in it["segments"]:
            extra[(it["filename"], block)].append([a, b])
        return sum(self._count(k, self._merged(k, v)) - self.block_words.get(k, 0) for k, v in extra.items())

    def add(self, it: dict) -> None:
        extra = defaultdict(list)
        for block, a, b, node in it["segments"]:
            key = (it["filename"], block)
            extra[key].append([a, b])
            self.blocks.add(key)
            parts = node.split("/") if node else []
            for depth in range(1, len(parts) + 1):
                self.nodes.add((it["filename"], "/".join(parts[:depth])))
        for key, spans in extra.items():
            self.intervals[key] = self._merged(key, spans)
            new = self._count(key, self.intervals[key])
            self.words += new - self.block_words.get(key, 0)
            self.block_words[key] = new
        self.raw_texts.add(it["text"])

    @property
    def raw_words(self) -> int:
        return sum(len(t.split()) for t in self.raw_texts)


def score(question: dict, ctx: Context) -> dict:
    name = question["document"]["source_filename"]
    targets = [any((name, b) in ctx.blocks for b in e["block_ids"]) for e in question["gold_evidence"]]
    row = {"target_recall": sum(targets) / len(targets), "targets_all": all(targets),
           "source": any((name, b) in ctx.blocks for b in question["gold_source_block_ids"]),
           "words": ctx.words, "raw_words": ctx.raw_words}
    for cut in CUTS:
        hits = total = 0
        for target in dict.fromkeys(question["reference"]["target_node_ids"]):
            parts = target.split("/")
            prefix = [p for p in parts if p.split(":")[0] in CUTS]
            depth = [p.split(":")[0] for p in prefix]
            if cut not in depth:
                continue
            total += 1
            hits += (name, "/".join(parts[:depth.index(cut) + 1])) in ctx.nodes
        row[f"cite_{cut}"] = (hits, total)
    return row


def evaluate_ranking(question: dict, ranking: list[list[dict]], texts: dict) -> dict:
    """ranking: one list of items (chunk + its expansions) per rank."""
    row = {}
    for k in KS:
        ctx = Context(texts)
        for group in ranking[:k]:
            for it in group:
                ctx.add(it)
        for key, value in score(question, ctx).items():
            row[f"{key}@{k}"] = value
    for budget in BUDGETS:
        ctx = Context(texts)
        for group in ranking:
            for it in group:
                if ctx.words + ctx.cost(it) <= budget:
                    ctx.add(it)
        for key, value in score(question, ctx).items():
            if key != "raw_words":
                row[f"{key}@{budget}w"] = value
    return row


def summarize(rows: list[dict]) -> dict:
    out = {"n": len(rows)}
    for key in rows[0]:
        if key == "id":
            continue
        values = [r[key] for r in rows]
        if isinstance(values[0], tuple):
            hits, total = sum(v[0] for v in values), sum(v[1] for v in values)
            out[key] = round(hits / total, 4) if total else None
        else:
            out[key] = round(sum(values) / len(values), 4)
    return out


class STAdapter:
    """Lets one loaded BGE-M3 SentenceTransformer serve the Legal KG index too."""

    precision = "float16"

    def __init__(self, model):
        self.model = model

    def encode(self, texts, *, is_query, max_length, batch_size):
        import numpy as np
        old = self.model.max_seq_length
        self.model.max_seq_length = max_length
        try:
            vectors = self.model.encode(texts, batch_size=batch_size, normalize_embeddings=True,
                                        convert_to_numpy=True, show_progress_bar=False)
        finally:
            self.model.max_seq_length = old
        return np.ascontiguousarray(vectors, dtype="float32")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--questions", type=Path, default=ROOT / "data/evaluation/reference_questions_v2.json")
    parser.add_argument("--extracted", type=Path, default=ROOT / "data/extracted")
    parser.add_argument("--strucchunk-index", type=Path, default=ROOT / "data/retrieval_index")
    parser.add_argument("--kg-dir", type=Path, default=Path("data/legal_kg"))
    parser.add_argument("--kg-levels", default=",".join(KG_LEVELS))
    parser.add_argument("--fields", default="question_no_quote,question")
    parser.add_argument("--depth", type=int, default=30, help="Số kết quả xét cho đánh giá theo ngân sách.")
    parser.add_argument("--expand-references", type=int, default=3)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--output", type=Path,
                        default=ROOT / "data/evaluation/chunking_comparison/strucchunk_vs_legal_kg.json")
    args = parser.parse_args(argv)

    from scripts.legal_extractor.retrieval import load_encoder_for_index, load_index
    from scripts.legal_kg.graph import expand
    from scripts.legal_kg.retrieval import KGIndex, load_artifacts, load_dense

    questions = json.loads(args.questions.read_text(encoding="utf-8"))["questions"]
    fields = [f for f in args.fields.split(",") if f]
    texts = block_texts(args.extracted)
    per_config: dict[str, list[dict]] = defaultdict(list)
    corpus_words = {}
    started = time.time()

    struc = load_index(args.strucchunk_index)
    model = load_encoder_for_index(struc, device=args.device)
    corpus_words["strucchunk"] = sum(len(r["chunk"]["text"].split()) for r in struc.records) / len(struc.records)
    for field in fields:
        for mode in ("bm25", "dense", "hybrid"):
            for q in questions:
                res = struc.search(q[field], top_k=args.depth, mode=mode, encoder=model,
                                   expand_references=args.expand_references)
                for expanded in (False, True):
                    ranking = []
                    for hit in res["results"]:
                        name = hit["matches"][0]["source"]["filename"]
                        group = [item(m["source"]["filename"], m["chunk"]["text"], m["chunk"]["source_segments"])
                                 for m in hit["matches"]]
                        if expanded:
                            group += [item(name, c["text"], c["source_segments"])
                                      for e in hit["reference_expansions"] for c in e["chunks"]]
                        ranking.append(group)
                    key = f"strucchunk|article|{mode}|{'refs' if expanded else 'plain'}|{field}"
                    per_config[key].append({"id": q["id"], **evaluate_ranking(q, ranking, texts)})
        print(f"strucchunk {field} xong ({time.time() - started:.0f}s)", file=sys.stderr, flush=True)

    encoder = STAdapter(model)
    for level in [x for x in args.kg_levels.split(",") if x]:
        graph, corpus = load_artifacts(args.kg_dir, level)
        corpus_words[f"legal_kg|{level}"] = sum(len(c["text"].split()) for c in corpus) / len(corpus)
        dense, meta = load_dense(args.kg_dir, level)
        info = struc.metadata["embedding"]
        if (meta["backend"], meta["model"], meta["revision"]) != ("sentence-transformers", info["model"],
                                                                   info["revision"]):
            raise ValueError(f"Chỉ mục KG {level} không cùng model/revision với StrucChunk.")
        index = KGIndex(graph, corpus, dense=dense, encoder=encoder, metadata=meta)
        expansions_cache: dict[tuple, list[dict]] = {}
        for field in fields:
            for mode in ("bm25", "dense"):
                for q in questions:
                    res = index.search(q[field], top_k=args.depth, mode=mode, expansion="base")
                    for expansion in KG_EXPANSIONS:
                        ranking = []
                        for hit in res["results"]:
                            chunk = hit["chunk"]
                            cache_key = (chunk["chunk_id"], expansion)
                            if cache_key not in expansions_cache:
                                expansions_cache[cache_key] = [
                                    item(chunk["document"], x["text"], x["source_segments"])
                                    for x in expand(graph, chunk, expansion)]
                            ranking.append([item(chunk["document"], chunk["text"], chunk["source_segments"]),
                                            *expansions_cache[cache_key]])
                        key = f"legal_kg|{level}|{mode}|{expansion}|{field}"
                        per_config[key].append({"id": q["id"], **evaluate_ranking(q, ranking, texts)})
            print(f"legal_kg {level} {field} xong ({time.time() - started:.0f}s)", file=sys.stderr, flush=True)

    cross = {q["id"]: not q["source_target_chunk_overlap"] for q in questions}
    summary = {}
    for key, rows in per_config.items():
        summary[key] = {"all": summarize(rows),
                        "cross_chunk": summarize([r for r in rows if cross[r["id"]]]),
                        "same_chunk": summarize([r for r in rows if not cross[r["id"]]])}
    report = {"questions_file": str(args.questions), "question_count": len(questions),
              "depth": args.depth, "budgets_words": BUDGETS, "ks": KS,
              "strucchunk_expand_references": args.expand_references,
              "strucchunk_index_generation": struc.metadata.get("created_utc"),
              "model": struc.metadata["embedding"]["model"], "revision": struc.metadata["embedding"]["revision"],
              "corpus_mean_words": corpus_words,
              "note": ("Nhãn sinh tự động từ resolver dùng để dựng cạnh dẫn chiếu của cả hai hệ thống; "
                       "các biến thể mở rộng theo dẫn chiếu được lợi trực tiếp từ điều đó."),
              "summary": summary,
              "per_question": {k: [{x: (list(v) if isinstance(v, tuple) else v) for x, v in r.items()}
                                   for r in rows] for k, rows in per_config.items()}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã ghi {args.output} ({time.time() - started:.0f}s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
