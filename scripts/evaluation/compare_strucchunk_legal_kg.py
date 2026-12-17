"""So sánh StrucChunk, Legal KG (và phương pháp đề xuất) trên cùng câu hỏi, model, BM25 và thước đo.

Hai pipeline có bộ đánh giá riêng với định nghĩa khác nhau, nên script này chấm
mọi kết quả chỉ từ ``source_segments`` (block ID, khoảng ký tự, node ID cấu trúc)
mà cả hai pipeline đều giữ.

Điều kiện chung
* Cùng model nhúng BGE-M3 (kiểm tra model/revision). Legal KG giữ giới hạn token
  tài liệu theo từng cấp như repo gốc; StrucChunk giữ cách nhúng của bài gốc.
* Cùng BM25: ``bm25s`` mặc định + cùng tokenizer, dựng lại trên corpus Legal KG
  (thay cho BM25 tự viết của ``legal_kg.retrieval``) để chênh lệch không đến từ cài đặt.
* Câu hỏi lấy theo ``--split`` (mặc định ``dev``) từ file chia cố định; chỉ chạy
  ``test`` một lần khi đã chốt mọi cấu hình.

Thước đo (mỗi chỉ số có hậu tố @k hoặc @<n>w)
* ``coverage``: tỉ lệ từ của nội dung đích (mọi block của node đích) thực sự có
  trong ngữ cảnh, trung bình theo đích rồi theo câu. **Chỉ số chính: coverage@1000w.**
* ``targets_full``: tỉ lệ đích được đưa vào đầy đủ (coverage của đích >= 0.99);
  ``complete``: câu hỏi chỉ đúng khi mọi đích đều đầy đủ (chặt nhất).
* ``target_recall`` / ``targets_all``: đích được tính trúng nếu bất kỳ block nào của
  nó có trong ngữ cảnh (dễ, giữ để đối chiếu với bộ đánh giá gốc).
* ``cite_<cấp>``: recall trích dẫn strict theo cấp như ``src/metrics.py`` của bài
  Legal KG, gộp (micro); nhãn không có cấp đó bị loại khỏi mẫu số.
* ``words``: số từ ngữ cảnh = từ nguồn khác nhau (gộp khoảng ký tự trùng) + từ của
  các trích đoạn dẫn chiếu 200 ký tự của StrucChunk (khác nhau). Breadcrumb không tính.
  ``raw_words`` là số từ toàn bộ văn bản chunk/mở rộng (bỏ trùng theo nội dung).
* ``@<n>w`` (ngân sách): duyệt kết quả theo thứ hạng, tối đa ``--depth``; nhận chunk
  chính nếu tổng từ vẫn <= ngân sách (không thì bỏ cả nhóm), sau đó nhận từng phần
  mở rộng của nó nếu còn vừa.

Trích đoạn StrucChunk được tính chi phí nhưng không được tính trúng (giống bộ đánh
giá gốc): nó chỉ là 200 ký tự đầu của đích.

Phương pháp đề xuất StrucKG (``scripts/struckg``) chạy trên cùng corpus/chỉ mục cấp point
của Legal KG, cùng BM25 và encoder; mỗi biến thể ablation là một cấu hình
``struckg|point|<biến thể>``.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.compare_strucchunk_legal_kg            # dev
    python -m scripts.evaluation.compare_strucchunk_legal_kg --split test
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

from ..legal_extractor.docx_reader import iter_paragraphs

ROOT = Path(__file__).resolve().parents[2]

KS = (1, 5, 10)
BUDGETS = (500, 1000, 2000)
CUTS = ("article", "clause", "point")
KG_LEVELS = ("sentence", "point", "clause", "article", "naive100w")
KG_EXPANSIONS = ("base", "parent", "cited", "combined")
PRIMARY = "coverage@1000w"
FULL = 0.99
CI_METRICS = tuple(f"{m}@{s}" for m in ("coverage", "complete", "target_recall", "targets_all")
                   for s in ("5", "500w", "1000w", "2000w"))
FIELD = "question_no_quote"
# Hệ thống chính thức. Cấu hình Legal KG chọn trên dev trong các ứng viên mà bài báo
# nêu là mạnh nhất (Satz/Nummer ≈ câu/điểm, mở rộng cited/Hybrid ≈ cited/combined).
SYSTEMS = {
    "naive100w": "legal_kg|naive100w|dense|base",
    "strucchunk": "strucchunk|article|hybrid|plain",
    "struckg": "struckg|point|full",
}
KG_CANDIDATES = tuple(f"legal_kg|{level}|dense|{exp}" for level in ("sentence", "point")
                      for exp in ("cited", "combined"))
NOTES = {
    "strucchunk|article|hybrid|plain": "Baseline StrucChunk: cấu hình chính của bài (StrucChunk + Hybrid).",
    "strucchunk|article|*|refs": ("Không có trong bài StrucChunk: gắn nguyên chunk đích dẫn chiếu, tức là "
                                  "lai sang ý tưởng mở rộng của Legal KG. Dùng như phác thảo kết hợp, không phải baseline."),
    "struckg|point|*": ("Phương pháp đề xuất: truy hồi hybrid cấp điểm (nhúng kèm breadcrumb StrucChunk) + mở "
                        "rộng dẫn chiếu ngược có phân loại cạnh (+ bước 2 qua 'gây tai nạn') + dẫn chiếu xuôi. "
                        "Cấu hình chính chọn trên dev v3 (5 biến thể thử nghiệm + nhúng breadcrumb); các biến thể "
                        "khác là ablation."),
    "legal_kg|*": "Legal KG tái hiện với BGE-M3 (bài gốc: KaLM-Embedding-Gemma3-12B; không chạy được trên GPU 4 GB).",
}


def block_texts(extracted: Path) -> dict:
    texts = {}
    for path in sorted(extracted.glob("*/document.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        name = doc["source"]["filename"]
        for block in doc["blocks"]:
            for para in iter_paragraphs(block):
                texts[(name, para["id"])] = para["text"]
    return texts


def item(filename: str, text: str, segments: list[dict], extras: list[tuple[str, str]] = ()) -> dict:
    """One delivered unit: source segments plus non-source text that still costs words."""
    return {"filename": filename, "text": text,
            "segments": [(s["block_id"], s["start"], s["end"], s.get("source_node_id") or "")
                         for s in segments],
            "extras": [(filename, *e) for e in extras]}


def excerpts(chunk: dict) -> list[tuple[str, str]]:
    return [(c["target_node_id"], c["excerpt"]) for c in chunk.get("cross_reference_context", [])]


class Context:
    """Distinct text delivered so far, with incremental word counts."""

    def __init__(self, texts: dict):
        self.texts = texts
        self.intervals: dict[tuple, list[list[int]]] = defaultdict(list)
        self.block_words: dict[tuple, int] = {}
        self.extras: set[tuple] = set()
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
        """Extra words that adding ``it`` would cost."""
        extra = defaultdict(list)
        for block, a, b, _ in it["segments"]:
            extra[(it["filename"], block)].append([a, b])
        source = sum(self._count(k, self._merged(k, v)) - self.block_words.get(k, 0) for k, v in extra.items())
        return source + sum(len(e[2].split()) for e in set(it["extras"]) - self.extras)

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
        for e in set(it["extras"]) - self.extras:
            self.extras.add(e)
            self.words += len(e[2].split())
        self.raw_texts.add(it["text"])

    @property
    def raw_words(self) -> int:
        return sum(len(t.split()) for t in self.raw_texts)


def score(question: dict, ctx: Context) -> dict:
    name = question["document"]["source_filename"]
    targets, coverage = [], []
    for e in question["gold_evidence"]:
        keys = [(name, b) for b in e["block_ids"]]
        targets.append(any(k in ctx.blocks for k in keys))
        total = sum(len(ctx.texts.get(k, "").split()) for k in keys)
        got = sum(ctx.block_words.get(k, 0) for k in keys)
        coverage.append(got / total if total else float(targets[-1]))
    row = {"coverage": sum(coverage) / len(coverage),
           "targets_full": sum(c >= FULL for c in coverage) / len(coverage),
           "complete": all(c >= FULL for c in coverage),
           "target_recall": sum(targets) / len(targets), "targets_all": all(targets),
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
    """ranking: per rank, [main item, *expansion items]."""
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
        for main, *expansions in ranking:
            if ctx.words + ctx.cost(main) > budget:
                continue
            ctx.add(main)
            for it in expansions:
                if ctx.words + ctx.cost(it) <= budget:
                    ctx.add(it)
        for key, value in score(question, ctx).items():
            if key != "raw_words":
                row[f"{key}@{budget}w"] = value
    return row


def _metric_value(values: list):
    if isinstance(values[0], tuple):
        total = sum(v[1] for v in values)
        return sum(v[0] for v in values) / total if total else None
    return sum(values) / len(values)


def summarize(rows: list[dict]) -> dict:
    out = {"n": len(rows)}
    if not rows:
        return out
    for key in rows[0]:
        if key == "id":
            continue
        value = _metric_value([r[key] for r in rows])
        out[key] = None if value is None else round(value, 4)
    return out


def bootstrap_indices(n: int, resamples: int, seed: int):
    import numpy as np
    return np.random.default_rng(seed).integers(0, n, size=(resamples, n))


def confidence_intervals(rows: list[dict], indices) -> dict:
    import numpy as np
    out = {}
    for metric in CI_METRICS:
        values = np.array([float(r[metric]) for r in rows])
        means = values[indices].mean(axis=1)
        out[metric] = [round(float(np.percentile(means, 2.5)), 4), round(float(np.percentile(means, 97.5)), 4)]
    return out


def paired_difference(rows_a: list[dict], rows_b: list[dict], indices) -> dict:
    """A − B per question, with a paired-bootstrap 95% CI and the share of resamples where A ≤ B."""
    import numpy as np
    by_id = {r["id"]: r for r in rows_b}
    out = {}
    for metric in CI_METRICS:
        diff = np.array([float(r[metric]) - float(by_id[r["id"]][metric]) for r in rows_a])
        means = diff[indices].mean(axis=1)
        out[metric] = {"diff": round(float(diff.mean()), 4),
                       "ci95": [round(float(np.percentile(means, 2.5)), 4),
                                round(float(np.percentile(means, 97.5)), 4)],
                       "p_le_0": round(float((means <= 0).mean()), 4)}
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


def SharedBM25(texts: list[str]):
    """bm25s with the same defaults and tokenizer as the StrucChunk index (shared with StrucKG)."""
    from ..struckg import BM25
    return BM25(texts)


def evaluate_struckg(graph, corpus, dense, encoder, meta, bm25, questions, fields, args, texts, per_config):
    from ..struckg import ABLATIONS, StrucKG, load_edges
    from ..struckg.contextual import load_contextual_dense
    breadcrumb = load_contextual_dense(args.kg_dir)
    if breadcrumb is None:
        raise ValueError("Thiếu chỉ mục nhúng breadcrumb của StrucKG: python -m scripts.struckg index-contextual")
    if (breadcrumb[1]["model"], breadcrumb[1]["revision"]) != (meta["model"], meta["revision"]):
        raise ValueError("Chỉ mục nhúng breadcrumb không cùng model/revision.")
    method = StrucKG(graph, corpus, load_edges(args.extracted), dense=dense, encoder=encoder, metadata=meta,
                     bm25=bm25, breadcrumb_dense=breadcrumb[0])
    for field in fields:
        for q in questions:
            rankings: dict[tuple, list[int]] = {}
            for variant, config in ABLATIONS.items():
                key = (config.retrieval, config.embedding)
                if key not in rankings:
                    rankings[key] = method.rank(q[field], args.depth, config)
                ranking = []
                for i in rankings[key]:
                    chunk = corpus[i]
                    ranking.append([item(chunk["document"], chunk["text"], chunk["source_segments"]),
                                    *(item(chunk["document"], x["text"], x["source_segments"])
                                      for x in method.expansions(chunk, q[field], config))])
                per_config[f"struckg|point|{variant}|{field}"].append(
                    {"id": q["id"], **evaluate_ranking(q, ranking, texts)})


def load_split(path: Path, questions_path: Path, split: str) -> set[str] | None:
    if split == "all":
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if data["questions_sha256"] != hashlib.sha256(questions_path.read_bytes()).hexdigest():
        raise ValueError(f"{path} được tạo cho bộ câu hỏi khác; chạy lại python -m scripts.evaluation.make_split.")
    return set(data[split])


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--questions", type=Path, default=ROOT / "data/evaluation/reference_questions_test_122.json")
    parser.add_argument("--split-file", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/split_v2.json")
    parser.add_argument("--split", choices=("dev", "test", "all"), default="all")
    parser.add_argument("--extracted", type=Path, default=ROOT / "data/extracted")
    parser.add_argument("--strucchunk-index", type=Path, default=ROOT / "data/retrieval_index")
    parser.add_argument("--kg-dir", type=Path, default=Path("data/legal_kg"))
    parser.add_argument("--kg-levels", default=",".join(KG_LEVELS))
    parser.add_argument("--fields", default="question_no_quote,question",
                        help="v3: chỉ question_no_quote (hai trường giống nhau).")
    parser.add_argument("--depth", type=int, default=30, help="Số kết quả xét cho đánh giá theo ngân sách.")
    parser.add_argument("--expand-references", type=int, default=3)
    parser.add_argument("--resamples", type=int, default=2000)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--dev-report", type=Path,
                        help="Báo cáo dev chứa cấu hình đã chọn (khi --split test/all). Mặc định: tên --output "
                             "với _<split> đổi thành _dev.")
    args = parser.parse_args(argv)
    output = args.output or ROOT / f"data/evaluation/ket_qua/comparison_{args.split}.json"

    from ..legal_extractor.retrieval import load_encoder_for_index, load_index
    from ..legal_kg.graph import expand
    from ..legal_kg.retrieval import KGIndex, load_artifacts, load_dense

    questions = json.loads(args.questions.read_text(encoding="utf-8"))["questions"]
    keep = load_split(args.split_file, args.questions, args.split)
    questions = [q for q in questions if keep is None or q["id"] in keep]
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
                        # Hybrid may match two context variants of one group; deliver them as one unit.
                        main = [item(m["source"]["filename"], m["chunk"]["text"], m["chunk"]["source_segments"],
                                     excerpts(m["chunk"])) for m in hit["matches"]]
                        group = [{**main[0], "segments": [s for m in main for s in m["segments"]],
                                  "extras": [e for m in main for e in m["extras"]]}]
                        if expanded:
                            group += [item(name, c["text"], c["source_segments"], excerpts(c))
                                      for e in hit["reference_expansions"] for c in e["chunks"]]
                        ranking.append(group)
                    key = f"strucchunk|article|{mode}|{'refs' if expanded else 'plain'}|{field}"
                    per_config[key].append({"id": q["id"], **evaluate_ranking(q, ranking, texts)})
        print(f"strucchunk {field} xong ({time.time() - started:.0f}s)", file=sys.stderr, flush=True)

    encoder = STAdapter(model)
    info = struc.metadata["embedding"]
    for level in [x for x in args.kg_levels.split(",") if x]:
        graph, corpus = load_artifacts(args.kg_dir, level)
        corpus_words[f"legal_kg|{level}"] = sum(len(c["text"].split()) for c in corpus) / len(corpus)
        dense, meta = load_dense(args.kg_dir, level)
        if (meta["backend"], meta["model"], meta["revision"]) != ("sentence-transformers", info["model"],
                                                                   info["revision"]):
            raise ValueError(f"Chỉ mục KG {level} không cùng model/revision với StrucChunk.")
        index = KGIndex(graph, corpus, dense=dense, encoder=encoder, metadata=meta)
        bm25 = SharedBM25([c["text"] for c in corpus])
        if level == "point":
            evaluate_struckg(graph, corpus, dense, encoder, meta, bm25, questions, fields, args, texts, per_config)
            print(f"struckg {level} xong ({time.time() - started:.0f}s)", file=sys.stderr, flush=True)
        expansions_cache: dict[tuple, list[dict]] = {}
        for field in fields:
            for mode in ("bm25", "dense"):
                for q in questions:
                    if mode == "bm25":
                        chunks = [corpus[i] for i in bm25.search(q[field], args.depth)]
                    else:
                        chunks = [hit["chunk"] for hit in
                                  index.search(q[field], top_k=args.depth, mode="dense", expansion="base")["results"]]
                    for expansion in KG_EXPANSIONS:
                        ranking = []
                        for chunk in chunks:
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

    indices = bootstrap_indices(len(questions), args.resamples, seed=20261207)
    cross = {q["id"]: not q["source_target_chunk_overlap"] for q in questions}
    kinds = {q["id"]: q.get("type") for q in questions}
    summary = {}
    for key, rows in per_config.items():
        summary[key] = {"all": summarize(rows), "ci95": confidence_intervals(rows, indices),
                        "cross_chunk": summarize([r for r in rows if cross[r["id"]]]),
                        "same_chunk": summarize([r for r in rows if not cross[r["id"]]])}
        for kind in sorted(set(kinds.values()) - {None}):
            summary[key][f"type_{kind}"] = summarize([r for r in rows if kinds[r["id"]] == kind])

    # Chọn cấu hình Legal KG trên dev theo chỉ số chính; ở test dùng lại lựa chọn đã ghi.
    candidates = {c: summary[f"{c}|{FIELD}"]["all"][PRIMARY] for c in KG_CANDIDATES if f"{c}|{FIELD}" in summary}
    systems = dict(SYSTEMS)
    if args.split == "dev":
        if candidates:
            systems["legal_kg"] = max(candidates, key=lambda c: (candidates[c], c))
    else:
        dev_report = args.dev_report or output.with_name(output.name.replace(f"_{args.split}", "_dev"))
        if not dev_report.is_file():
            raise ValueError(f"Cần {dev_report} để dùng lại cấu hình đã chọn trên dev.")
        systems.update(json.loads(dev_report.read_text(encoding="utf-8"))["systems"])
    comparisons = {}
    named = {name: f"{cfg}|{FIELD}" for name, cfg in systems.items() if f"{cfg}|{FIELD}" in per_config}
    for a in named:
        for b in named:
            if a < b:
                comparisons[f"{a} - {b}"] = paired_difference(per_config[named[a]], per_config[named[b]], indices)

    report = {"split": args.split, "questions_file": str(args.questions), "question_count": len(questions),
              "primary_metric": PRIMARY, "primary_field": FIELD,
              "depth": args.depth, "budgets_words": BUDGETS, "ks": KS, "bootstrap_resamples": args.resamples,
              "strucchunk_expand_references": args.expand_references,
              "strucchunk_index_generation": struc.metadata.get("created_utc"),
              "model": info["model"], "revision": info["revision"],
              "bm25": "bm25s defaults (k1=1.5, b=0.75, lucene) + unicode-nfc-casefold tokenizer, cả hai hệ thống",
              "corpus_mean_words": corpus_words,
              "systems": systems, "kg_candidates_on_primary": candidates, "notes": NOTES,
              "label_note": ("Nhãn sinh tự động từ resolver dùng để dựng cạnh dẫn chiếu của cả hai hệ thống; "
                             "các biến thể mở rộng theo dẫn chiếu được lợi trực tiếp từ điều đó."),
              "comparisons": comparisons, "summary": summary,
              "per_question": {k: [{x: (list(v) if isinstance(v, tuple) else v) for x, v in r.items()}
                                   for r in rows] for k, rows in per_config.items()}}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã ghi {output} ({time.time() - started:.0f}s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
