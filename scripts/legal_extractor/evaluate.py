"""Evaluate retrieval on the cross-reference question set.

Labels are paragraph (block) IDs and article IDs from the extracted documents,
so the same questions can score any chunking of those documents.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

KS = (1, 5, 10)


def _hit_units(result: dict, with_expansions: bool) -> tuple[set, set]:
    """(document stem, block id) and (document stem, article id) seen in a result."""
    chunks = [(m["source"]["filename"], m["chunk"]) for m in result["matches"]]
    if with_expansions:
        filename = result["matches"][0]["source"]["filename"]
        chunks += [(filename, chunk) for e in result.get("reference_expansions", []) for chunk in e["chunks"]]
    blocks, articles = set(), set()
    for filename, chunk in chunks:
        stem = Path(filename).stem
        # Articles come from the paragraphs, so a chunk spanning two articles
        # (fixed-size baselines) counts for both.
        for s in chunk["source_segments"]:
            blocks.add((stem, s["block_id"]))
            node = (s.get("source_node_id") or "").split("/")[0]
            if node.startswith("article:"):
                articles.add((stem, node))
    return blocks, articles


def score_question(question: dict, results: list[dict], with_expansions: bool) -> dict:
    stem = question["document"]["id"]
    seen_blocks, seen_articles = [], []
    for result in results:
        blocks, articles = _hit_units(result, with_expansions)
        seen_blocks.append(blocks)
        seen_articles.append(articles)
    row = {}
    for k in KS:
        blocks = set().union(*seen_blocks[:k]) if seen_blocks else set()
        articles = set().union(*seen_articles[:k]) if seen_articles else set()
        targets = [any((stem, b) in blocks for b in e["block_ids"]) for e in question["gold_evidence"]]
        row[f"source@{k}"] = any((stem, b) in blocks for b in question["gold_source_block_ids"])
        row[f"targets_all@{k}"] = all(targets)
        row[f"target_recall@{k}"] = sum(targets) / len(targets)
        row[f"articles_all@{k}"] = all(tuple(a) in articles for a in question["gold_target_articles"])
    return row


def summarize(rows: list[dict]) -> dict:
    if not rows:
        return {"n": 0}
    keys = [k for k in rows[0] if "@" in k]
    return {"n": len(rows), **{k: round(sum(r[k] for r in rows) / len(rows), 3) for k in keys}}


def evaluate(index, encoder, questions: list[dict], *, modes=("bm25", "dense", "hybrid"),
             fields=("question", "question_no_quote"), expand_references: int = 3) -> dict:
    per_question, report = [], {}
    for field in fields:
        for mode in modes:
            for question in questions:
                response = index.search(question[field], top_k=max(KS), mode=mode, encoder=encoder,
                                        expand_references=expand_references)
                for expanded in (False, True) if expand_references else (False,):
                    row = {"id": question["id"], "field": field, "mode": mode, "expanded": expanded,
                           "cross_chunk": not question["source_target_chunk_overlap"],
                           **score_question(question, response["results"], expanded)}
                    per_question.append(row)
    for field in fields:
        for mode in modes:
            for expanded in (False, True) if expand_references else (False,):
                rows = [r for r in per_question if r["field"] == field and r["mode"] == mode
                        and r["expanded"] == expanded]
                key = f"{field}|{mode}|{'expanded' if expanded else 'plain'}"
                report[key] = {"cross_chunk": summarize([r for r in rows if r["cross_chunk"]]),
                               "same_chunk": summarize([r for r in rows if not r["cross_chunk"]]),
                               "all": summarize(rows)}
    return {"summary": report, "per_question": per_question}


def main(argv=None) -> int:
    from .__main__ import configure_console
    from .retrieval import load_encoder_for_index, load_index

    configure_console()
    parser = argparse.ArgumentParser(description="Đánh giá tìm kiếm trên bộ câu hỏi dẫn chiếu.")
    parser.add_argument("--questions", type=Path, default=Path("data/ban_goc_20261210/evaluation/reference_questions_v2.json"))
    parser.add_argument("--index", type=Path, default=Path("data/ban_goc_20261210/retrieval_index"))
    parser.add_argument("--modes", default="bm25,dense,hybrid")
    parser.add_argument("--expand-references", type=int, default=3)
    parser.add_argument("--device", choices=("cpu", "cuda", "auto"), default="auto")
    parser.add_argument("--output", type=Path, help="Ghi báo cáo JSON đầy đủ (kể cả từng câu).")
    args = parser.parse_args(argv)
    try:
        modes = tuple(m.strip() for m in args.modes.split(",") if m.strip())
        if not modes or set(modes) - {"bm25", "dense", "hybrid"} or args.expand_references < 0:
            raise ValueError("--modes chỉ gồm bm25, dense, hybrid; --expand-references >= 0.")
        data = json.loads(args.questions.read_text(encoding="utf-8"))
        index = load_index(args.index)
        encoder = load_encoder_for_index(index, device=args.device) if set(modes) - {"bm25"} else None
        result = evaluate(index, encoder, data["questions"], modes=modes, expand_references=args.expand_references)
        result.update({"questions_file": str(args.questions), "index_generation": index.metadata.get("created_utc"),
                       "expand_references": args.expand_references})
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps(result["summary"], ensure_ascii=True, indent=1))
        return 0
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
