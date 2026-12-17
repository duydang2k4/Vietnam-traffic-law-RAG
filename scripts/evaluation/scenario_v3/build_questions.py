"""Kiểm tra questions_draft.json, xuất reference_questions_v3.json (định dạng của bộ so sánh) và review.md.

Kiểm tra cho từng câu:
* mọi node nhãn tồn tại trong văn bản trích xuất;
* câu hỏi không nêu số hiệu điều/khoản/điểm;
* câu hỏi không chép nguyên văn: chuỗi từ chung dài nhất với văn bản nhãn <= ``--max-copy`` từ.

Định dạng xuất tương thích ``compare_strucchunk_legal_kg.py``:
``question`` = ``question_no_quote`` (câu hỏi tình huống không có trích dẫn),
``gold_evidence`` gồm block của node + hậu duệ (+ câu dẫn của khoản cha với điểm),
``reference.target_node_ids`` = các node nhãn (cho cite_<cấp>),
``source_target_chunk_overlap`` = True khi một chunk StrucChunk chứa được toàn bộ nhãn.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v3.build_questions
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from ..safe_io import write_human_file
from .build_candidates import DATA, ROOT, Doc

NUMBERED = re.compile(r"\b(?:Điều|khoản|điểm)\s+(?:\d+|[a-zđ]\b)", re.IGNORECASE)
WORD = re.compile(r"[^\W_]+", re.UNICODE)


def words(text: str) -> list[str]:
    return WORD.findall(text.casefold())


def longest_common_run(a: list[str], b: list[str]) -> int:
    best, prev = 0, [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
        prev = cur
    return best


def chunk_blocks(stem: str, chunks_dir: Path = ROOT / "data/ban_goc_20261210/strucchunks") -> list[set[str]]:
    data = json.loads((chunks_dir / stem / "chunks.json").read_text(encoding="utf-8"))
    return [{s["block_id"] for s in c["source_segments"]} for c in data["chunks"]]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--draft", type=Path, default=DATA / "questions_draft.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/reference_questions_v3.json")
    parser.add_argument("--review", type=Path, default=DATA / "review.md")
    parser.add_argument("--overwrite-review", action="store_true",
                        help="Ghi đè phiếu duyệt đã có (mặc định giữ nguyên vì có thể chứa nhãn đã duyệt).")
    parser.add_argument("--max-copy", type=int, default=8)
    args = parser.parse_args(argv)
    draft = json.loads(args.draft.read_text(encoding="utf-8"))
    docs, chunks, problems, out, review = {}, {}, [], [], []
    for q in draft["questions"]:
        stem = q["document"]
        doc = docs.setdefault(stem, Doc(stem))
        chunks.setdefault(stem, chunk_blocks(stem))
        missing = [g["node_id"] for g in q["gold"] if g["node_id"] not in doc.nodes]
        if missing:
            problems.append(f"{q['id']}: node không tồn tại {missing}")
            continue
        if NUMBERED.search(q["question"]):
            problems.append(f"{q['id']}: câu hỏi nêu số hiệu: {NUMBERED.search(q['question']).group()}")
        evidence = [doc.evidence(g["node_id"]) for g in q["gold"]]
        copy = max(longest_common_run(words(q["question"]), words(e["text"])) for e in evidence)
        if copy > args.max_copy:
            problems.append(f"{q['id']}: chép {copy} từ liên tiếp từ văn bản nhãn")
        all_blocks = {b for e in evidence for b in e["block_ids"]}
        out.append({
            "id": q["id"], "category": f"scenario_{q['type']}", "type": q["type"],
            "question": q["question"], "question_no_quote": q["question"],
            "document": {"id": stem, "source_filename": doc.filename},
            "reference": {"target_node_ids": [g["node_id"] for g in q["gold"]], "source_node_id": q["gold"][0]["node_id"]},
            "gold_evidence": [{"node_id": g["node_id"], "role": g["role"], "block_ids": e["block_ids"]}
                              for g, e in zip(q["gold"], evidence)],
            "gold_source_block_ids": evidence[0]["block_ids"],
            "source_target_chunk_overlap": any(all_blocks <= c for c in chunks[stem]),
            "max_copied_words": copy, "label_status": draft["label_status"]})
        review.append(f"### {q['id']} · loại {q['type']} · {stem}\n\n**Câu hỏi:** {q['question']}\n")
        for g, e in zip(q["gold"], evidence):
            review.append(f"- [ ] `{g['node_id']}` — *{g['role']}* ({doc.title(g['node_id'])})\n\n"
                          f"  > {e['text'].replace(chr(10), ' / ')}\n")
        for node, why in q.get("excluded", {}).items():
            review.append(f"- ~~`{node}`~~ bị loại: {why}")
        review.append("\n**Nhận xét:** \n\n---\n")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    args.output.write_text(json.dumps({
        "schema_version": "3.0", "description": draft["description"], "label_status": draft["label_status"],
        "rejected_candidates": draft.get("rejected_candidates", {}), "questions": out},
        ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    header = ("# Duyệt bộ câu hỏi tình huống v3 (pilot)\n\n"
              "Với mỗi câu: tick các nhãn đúng và cần thiết; ghi nhãn thiếu (node id hoặc mô tả), "
              "câu hỏi mơ hồ, hoặc nhãn bị loại nhưng thực ra cần.\n\n---\n")
    write_human_file(args.review, header + "\n".join(review) + "\n", overwrite=args.overwrite_review)
    from collections import Counter
    print(json.dumps({"questions": len(out), "by_type": dict(Counter(q["type"] for q in out)),
                      "single_chunk": sum(q["source_target_chunk_overlap"] for q in out),
                      "max_copied_words": max(q["max_copied_words"] for q in out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
