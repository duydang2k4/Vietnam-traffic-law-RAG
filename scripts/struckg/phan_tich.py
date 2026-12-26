"""Thống kê cho chương phân tích phương pháp (Chương 4 của đồ án), tính trên kho văn bản và đồ thị hiện tại.

Không đọc bộ câu hỏi test hay kết quả hệ thống: mọi số liệu chỉ đến từ kho văn bản đã trích xuất, đồ thị
Legal KG, corpus StrucChunk và chính mã mở rộng của StrucKG (``method.StrucKG.expansions``).

1. Kho và đồ thị: số điều, khoản, điểm, câu, đơn vị truy hồi theo văn bản.
2. Kích thước đơn vị theo cách tính chi phí của bộ đánh giá: số từ nguồn (không tính breadcrumb), cộng
   trích đoạn dẫn chiếu với StrucChunk.
3. Cạnh dẫn chiếu có nhãn: số cạnh theo nhãn, tách Nghị định 168 và các văn bản còn lại.
   Kèm số đơn vị truy hồi theo loại: điểm, khoản không có điểm, câu dẫn của khoản có điểm, đơn vị cấp điều.
4. Phân tích mở rộng trên từng đơn vị truy hồi. Đơn vị hành vi là điểm hoặc khoản không có điểm thuộc khoản
   phạt tiền/cảnh cáo; đơn vị chỉ gồm câu dẫn của khoản có điểm được tách riêng, vì nó không mô tả hành vi: tập quy định đạt được bằng mở rộng ngược có lọc (câu hỏi
   rỗng, nên ``competence``/``owner`` không được đi theo), phần trong đó mà mở rộng xuôi một bước kiểu
   Legal KG (nút cha + đích dẫn chiếu) cũng đạt được, chi phí từ của từng phần mở rộng, phần bị bộ lọc chặn.
5. Thời gian của các bước không cần GPU (mở rộng, BM25, tìm kiếm FAISS phẳng).

    python -m scripts.struckg.phan_tich [--output docs/thesis_results/phan_tich_phuong_phap]
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
import time
from collections import Counter, defaultdict
from pathlib import Path

from ..legal_extractor.docx_reader import iter_paragraphs
from ..legal_kg.graph import Graph, expand
from .edges import FINE_LEAD, LABELS, allowed, load_edges
from .method import MAIN, StrucKG

ROOT = Path(__file__).resolve().parents[2]
KG = ROOT / "data/legal_kg"
EXTRACTED = ROOT / "data/extracted"
STRUCCHUNKS = ROOT / "data/strucchunks"
OUTPUT = ROOT / "docs/thesis_results/phan_tich_phuong_phap"
ND168 = "nghi_dinh_168_2024_nd_cp_tu_hop_nhat.docx"
DEV = ROOT / "data/evaluation/reference_questions_dev_40.json"


def describe(values: list[float]) -> dict:
    if not values:
        return {"n": 0}
    s = sorted(values)
    q = lambda p: s[min(len(s) - 1, int(round(p * (len(s) - 1))))]
    return {"n": len(s), "mean": round(statistics.fmean(s), 1), "median": q(0.5), "p90": q(0.9),
            "max": s[-1], "sum": sum(s)}


def sanction_article(graph: Graph, node_id: str) -> bool:
    article = graph.nodes[graph.article(node_id)]
    return article["document"] == ND168 and (article.get("title") or "").startswith("Xử phạt")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()

    graph_data = json.loads((KG / "graph.json").read_text(encoding="utf-8"))
    graph = Graph(graph_data)
    corpus = json.loads((KG / "corpus-point.json").read_text(encoding="utf-8"))
    documents = set(graph_data["documents"])
    edges = {k: v for k, v in load_edges(EXTRACTED).items() if k in documents}
    kg = StrucKG(graph, corpus, edges)
    words = lambda ids: sum(len(graph.nodes[s]["text"].split()) for s in ids)
    out: dict = {"documents": len(documents)}

    # 1. Kho và đồ thị ---------------------------------------------------------------------------
    kinds = Counter(n["kind"] for n in graph.nodes.values())
    per_doc = defaultdict(Counter)
    for n in graph.nodes.values():
        if n.get("document"):
            per_doc[n["document"]][n["kind"]] += 1
    for c in corpus:
        per_doc[c["document"]]["point_units"] += 1
    out["graph"] = {"nodes": dict(kinds), "relations": dict(Counter(e["relation"] for e in graph_data["edges"])),
                    "stats": graph_data["stats"], "point_units": len(corpus),
                    "corpus_words": sum(words(graph.sentences(a)) for a, n in graph.nodes.items()
                                        if n["kind"] == "article"),
                    "per_document": {d: dict(c) for d, c in sorted(per_doc.items())}}

    has_child = lambda node_id, kind: any(graph.nodes[c]["kind"] == kind for c in graph.children[node_id])

    def unit_kind(c: dict) -> str:
        kind = graph.nodes[c["node_id"]]["kind"]
        if kind == "clause":
            return "clause_lead_in" if has_child(c["node_id"], "point") else "clause_whole"
        if kind == "article":
            return "article_opening" if has_child(c["node_id"], "clause") else "article_whole"
        return kind

    out["graph"]["unit_kinds"] = dict(Counter(unit_kind(c) for c in corpus))

    # 2. Kích thước đơn vị ---------------------------------------------------------------------------
    articles = [a for a, n in graph.nodes.items() if n["kind"] == "article"]
    unit_cost = lambda c: words(graph.context_sentences(c["node_id"], c["member_sentence_ids"])
                                + c["member_sentence_ids"])
    block_text = {}
    for path in EXTRACTED.glob("*/document.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["source"]["filename"] in documents:
            for b in data["blocks"]:
                for p in iter_paragraphs(b):
                    block_text[(data["source"]["filename"], p["id"])] = p["text"]
    struc = {"all": [], "nd168_sanction": []}
    for path in STRUCCHUNKS.glob("*/chunks.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        filename = data["source"]["filename"] if isinstance(data["source"], dict) else data["source"]
        if filename not in documents:
            continue
        for ch in data["chunks"]:
            spans = defaultdict(list)
            for s in ch["source_segments"]:
                spans[s["block_id"]].append((s["start"], s["end"]))
            cost = sum(len(block_text.get((filename, b), "")[a:e].split()) for b, v in spans.items() for a, e in v)
            cost += sum(len(x["excerpt"].split()) for x in ch.get("cross_reference_context", []))
            struc["all"].append(cost)
            node = f"{filename}::{ch['article_node_id']}"
            if node in graph.nodes and sanction_article(graph, node):
                struc["nd168_sanction"].append(cost)
    naive = json.loads((KG / "corpus-naive100w.json").read_text(encoding="utf-8"))
    out["unit_words"] = {
        "article": describe([words(graph.sentences(a)) for a in articles]),
        "article_nd168_sanction": describe([words(graph.sentences(a)) for a in articles if sanction_article(graph, a)]),
        "point_unit": describe([unit_cost(c) for c in corpus]),
        "point_unit_nd168_sanction": describe([unit_cost(c) for c in corpus if sanction_article(graph, c["node_id"])]),
        "strucchunk": describe(struc["all"]),
        "strucchunk_nd168_sanction": describe(struc["nd168_sanction"]),
        "naive100w": describe([words(c["sentence_ids"]) for c in naive]),
    }

    # 3. Cạnh có nhãn ----------------------------------------------------------------------------------
    label_counts = {"nd168": Counter(), "other_documents": Counter()}
    sources = {"nd168": Counter(), "other_documents": Counter()}
    for name, doc in edges.items():
        group = "nd168" if name == ND168 else "other_documents"
        label_counts[group].update(e["label"] for e in doc.edges)
        seen = {}
        for e in doc.edges:  # nhãn của nguồn theo thứ tự LABELS, như DocumentEdges.reverse
            old = seen.get(e["source"])
            if old is None or LABELS.index(e["label"]) < LABELS.index(old):
                seen[e["source"]] = e["label"]
        sources[group].update(seen.values())
    out["edges"] = {"by_label": {g: {l: c[l] for l in LABELS} for g, c in label_counts.items()},
                    "total": {g: sum(c.values()) for g, c in label_counts.items()},
                    "skipped_targets": sum(d.skipped for d in edges.values())}

    # 4. Mở rộng trên từng đơn vị ---------------------------------------------------------------------
    def group_of(c: dict) -> str:
        if not sanction_article(graph, c["node_id"]):
            return "nd168_other" if c["document"] == ND168 else "other_documents"
        doc = edges[ND168]
        local = graph.nodes[c["node_id"]]["local_id"]
        if not FINE_LEAD.search(doc._lead(local)):
            return "nd168_sanction_other"
        return "nd168_lead_in" if unit_kind(c) == "clause_lead_in" else "nd168_behaviour"

    rows = defaultdict(list)
    all_policy = MAIN.with_(reverse="all")
    for c in corpus:
        unit = set(graph.context_sentences(c["node_id"], c["member_sentence_ids"]) + c["member_sentence_ids"])
        reverse = [x for x in kg.expansions(c, "", MAIN) if x["relation"] == "reverse"]
        rev_sent = set().union(*(x["sentence_ids"] for x in reverse)) - unit if reverse else set()
        lkg = expand(graph, c, "combined")
        lkg_sent = set().union(*(x["sentence_ids"] for x in lkg)) - unit if lkg else set()
        forward_sent = set().union(*(x["sentence_ids"] for x in lkg if x["relation"] == "cited")) - unit \
            if lkg else set()
        unfiltered = [x for x in kg.expansions(c, "", all_policy) if x["relation"] == "reverse"]
        unf_sent = set().union(*(x["sentence_ids"] for x in unfiltered)) - unit if unfiltered else set()
        # Nguồn ngược được đi theo mà mở rộng xuôi kiểu Legal KG đạt đủ mọi câu (kể cả câu dẫn).
        reached = sum(1 for x in reverse if set(x["sentence_ids"]) - unit <= lkg_sent)
        reached_cited = sum(1 for x in reverse if set(x["sentence_ids"]) - unit <= forward_sent)
        parent = [x for x in lkg if x["relation"] == "parent"]
        parent_words = words(set(parent[0]["sentence_ids"]) - unit) if parent else 0
        rows[group_of(c)].append({
            "node": c["node_id"], "unit_words": words(unit),
            "reverse_raw": len(edges[c["document"]].reverse(graph.nodes[c["node_id"]]["local_id"])),
            "reverse_sources": len(reverse), "reverse_labels": [x["label"] for x in reverse],
            "reverse_words": words(rev_sent), "reverse_reached_by_forward": reached,
            "reverse_reached_by_cited": reached_cited, "parent_words": parent_words,
            "parent_kind": graph.nodes[parent[0]["node_id"]]["kind"] if parent else None,
            "reverse_sentences_in_forward": len(rev_sent & lkg_sent), "reverse_sentences": len(rev_sent),
            "forward_words": words(forward_sent), "legal_kg_words": words(lkg_sent),
            "blocked_sources": len(unfiltered) - len(reverse),
            "blocked_labels": [x["label"] for x in unfiltered
                               if x["node_id"] not in {y["node_id"] for y in reverse}], "blocked_words": words(unf_sent - rev_sent),
        })
    analysis = {}
    for group in ("nd168_behaviour", "nd168_lead_in", "nd168_sanction_other", "nd168_other", "other_documents"):
        r = rows[group]
        with_rev = [x for x in r if x["reverse_sources"]]
        labels = Counter(l.split("@")[0] + ("@2" if "@2" in l else "") for x in r for l in x["reverse_labels"])
        has = lambda lab: sum(1 for x in r if any(l == lab for l in x["reverse_labels"]))
        analysis[group] = {
            "units": len(r), "with_reverse": len(with_rev),
            "with_consequence": has("consequence"), "with_preventive": has("preventive"),
            "with_consequence_or_preventive": sum(
                1 for x in r if {"consequence", "preventive"} & set(x["reverse_labels"])),
            "max_reverse_before_filter": max(x["reverse_raw"] for x in r),
            "with_aggravation": has("aggravation"), "with_second_hop": sum(
                1 for x in r if any("@2" in l for l in x["reverse_labels"])),
            "reverse_source_labels": dict(labels),
            "reverse_sources": describe([x["reverse_sources"] for x in with_rev]),
            "unit_words": describe([x["unit_words"] for x in r]),
            "reverse_words": describe([x["reverse_words"] for x in with_rev]),
            "unit_plus_reverse_words": describe([x["unit_words"] + x["reverse_words"] for x in with_rev]),
            "legal_kg_words": describe([x["legal_kg_words"] for x in r]),
            "forward_words": describe([x["forward_words"] for x in r]),
            "reverse_sources_total": sum(x["reverse_sources"] for x in r),
            "reverse_sources_reached_by_forward": sum(x["reverse_reached_by_forward"] for x in r),
            "reverse_sources_reached_by_cited": sum(x["reverse_reached_by_cited"] for x in r),
            "units_reached_by_forward": sum(1 for x in r if x["reverse_reached_by_forward"]),
            "units_reached_only_via_article_parent": sum(
                1 for x in r if x["reverse_reached_by_forward"] > x["reverse_reached_by_cited"]
                and x["parent_kind"] == "article"),
            "article_parent_words_when_reached": describe([
                x["parent_words"] for x in r if x["reverse_reached_by_forward"] > x["reverse_reached_by_cited"]
                and x["parent_kind"] == "article"]),
            "article_parent_fits_budget_1000": sum(
                1 for x in r if x["reverse_reached_by_forward"] > x["reverse_reached_by_cited"]
                and x["parent_kind"] == "article" and x["unit_words"] + x["parent_words"] <= 1000),
            "blocked_labels": dict(Counter(l for x in r for l in x["blocked_labels"])),
            "parent_kind": dict(Counter(x["parent_kind"] for x in r)),
            "reverse_sentences_total": sum(x["reverse_sentences"] for x in r),
            "reverse_sentences_in_forward": sum(x["reverse_sentences_in_forward"] for x in r),
            "units_with_blocked": sum(1 for x in r if x["blocked_sources"]),
            "blocked_sources_total": sum(x["blocked_sources"] for x in r),
            "blocked_words": describe([x["blocked_words"] for x in r if x["blocked_sources"]]),
        }
    out["expansion"] = analysis
    blocked_articles = Counter()
    for c in corpus:
        if group_of(c) == "nd168_behaviour":
            for source, label in edges[ND168].reverse(graph.nodes[c["node_id"]]["local_id"]):
                if not allowed(label, ""):
                    blocked_articles[f"{label} {source.split('/')[0]}"] += 1
    out["blocked_by_source_article"] = dict(blocked_articles.most_common())
    out["edges"]["distinct_targets_per_document"] = {k: len(v.incoming) for k, v in sorted(edges.items())}

    # Ví dụ của Chương 1: điểm b khoản 9 Điều 6 Nghị định 168.
    example = f"{ND168}::article:6/clause:9/point:b"
    chunk = next(c for c in corpus if c["node_id"] == example)
    out["example"] = {
        "unit": example, "unit_words": unit_cost(chunk),
        "filtered": [(x["node_id"].split("::")[1], x["label"], words(x["sentence_ids"]))
                     for x in kg.expansions(chunk, "", MAIN) if x["relation"] == "reverse"],
        "blocked": sorted({(s, l) for s, l in edges[ND168].reverse(graph.nodes[example]["local_id"])
                           if l not in {"consequence", "preventive", "aggravation", "other"}}),
        "legal_kg": [(x["relation"], x["node_id"].split("::")[1], words(x["sentence_ids"]))
                     for x in expand(graph, chunk, "combined")],
    }

    # 5. Thời gian (CPU) -------------------------------------------------------------------------------
    random.seed(20261221)
    sample = random.sample(corpus, 300)
    fresh = StrucKG(graph, corpus, {k: type(v).__new__(type(v)) for k, v in edges.items()})
    for k, v in edges.items():  # bản sao không có bộ nhớ đệm của DocumentEdges.reverse
        fresh.edges[k].__dict__.update({**v.__dict__, "_reverse": {}})
    start = time.perf_counter()
    for c in sample:
        fresh.expansions(c, "", MAIN)
    expand_ms = (time.perf_counter() - start) / len(sample) * 1000
    from .method import BM25
    start = time.perf_counter()
    bm25 = BM25([c["text"] for c in corpus])
    bm25_build = time.perf_counter() - start
    questions = [q["question"] for q in json.loads(DEV.read_text(encoding="utf-8"))["questions"]]
    start = time.perf_counter()
    for q in questions:
        bm25.search(q, 60)
    bm25_ms = (time.perf_counter() - start) / len(questions) * 1000
    import faiss
    import numpy as np
    from ..struckg.contextual import load_contextual_dense
    index = load_contextual_dense(KG)[0]
    vectors = np.random.default_rng(0).standard_normal((len(questions), index.d)).astype("float32")
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
    start = time.perf_counter()
    for v in vectors:
        index.search(v[None, :], 60)
    faiss_ms = (time.perf_counter() - start) / len(vectors) * 1000
    out["timing"] = {"expansion_ms_per_unit_uncached": round(expand_ms, 2),
                     "expansion_ms_per_query_30_units": round(expand_ms * 30, 1),
                     "bm25_build_s": round(bm25_build, 2), "bm25_ms_per_query": round(bm25_ms, 2),
                     "faiss_flat_ms_per_query": round(faiss_ms, 2), "faiss_vectors": index.ntotal,
                     "faiss_dimensions": index.d, "faiss_threads": faiss.omp_get_max_threads(),
                     "dev_questions": len(questions)}

    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "thong_ke.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("unit_words", "edges", "expansion", "example", "timing")},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
