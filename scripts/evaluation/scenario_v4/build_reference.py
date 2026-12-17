"""Kiểm tra gold.json của v4, xuất review.md (để người dùng duyệt) và reference_questions_v4.json.

Kiểm tra:
* mọi node nhãn và node bị loại tồn tại trong văn bản trích xuất;
* số từ chép liên tiếp nhiều nhất từ văn bản nhãn: chỉ cảnh báo (câu hỏi đã cố định trước khi
  gán nhãn; giới hạn chép với quy định gốc do ``check_questions`` kiểm tra);
* nhãn nằm cùng văn bản với câu hỏi: ``compare_strucchunk_legal_kg.score`` chỉ chấm
  bằng chứng trong ``question["document"]``. Nếu có nhãn khác văn bản thì dừng để báo.

Định dạng xuất giống ``scenario_v3.build_questions`` (gold_evidence gồm block của node,
hậu duệ và câu dẫn của khoản với điểm). Loại câu R/F/S được gán sau khi chốt nhãn
(preregistration mục 4), nên ở đây để ``"type": "v4"``.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v4.build_reference
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from ..safe_io import write_human_file
from ..scenario_v3.build_candidates import ROOT, Doc
from ..scenario_v3.build_questions import chunk_blocks, longest_common_run, words

DATA = ROOT / "data/evaluation/scenario_v4"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--gold", type=Path, default=DATA / "gold.json")
    parser.add_argument("--questions", type=Path, default=DATA / "questions_draft.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/reference_questions_v4.json")
    parser.add_argument("--review", type=Path, default=DATA / "review.md")
    parser.add_argument("--overwrite-review", action="store_true",
                        help="Ghi đè phiếu duyệt đã có (mặc định giữ nguyên vì có thể chứa nhãn đã duyệt).")
    parser.add_argument("--max-copy", type=int, default=8)
    args = parser.parse_args(argv)
    gold = json.loads(args.gold.read_text(encoding="utf-8"))
    codes = gold["doc_codes"]
    questions = {q["id"]: q["question"] for q in json.loads(args.questions.read_text(encoding="utf-8"))["questions"]}
    docs, chunks, problems, out, review = {}, {}, [], [], []
    doc = lambda code: docs.setdefault(codes[code], Doc(codes[code]))
    for qid, entry in sorted(gold["questions"].items()):
        text = questions[qid]
        code = entry["gold"][0]["doc"]
        stem = codes[code]
        chunks.setdefault(stem, chunk_blocks(stem))
        for g in entry["gold"] + entry["excluded"]:
            if g["node_id"] not in doc(g["doc"]).nodes:
                problems.append(f"{qid}: node không tồn tại {g['doc']} {g['node_id']}")
        if any(g["doc"] != code for g in entry["gold"]):
            problems.append(f"{qid}: có nhãn khác văn bản, bộ chấm điểm hiện tại không hỗ trợ")
        if any(p.startswith(qid) for p in problems):
            continue
        evidence = [doc(code).evidence(g["node_id"]) for g in entry["gold"]]
        copy = max(longest_common_run(words(text), words(e["text"])) for e in evidence)
        if copy > args.max_copy:
            print(f"cảnh báo {qid}: trùng {copy} từ liên tiếp với văn bản nhãn", file=sys.stderr)
        all_blocks = {b for e in evidence for b in e["block_ids"]}
        out.append({
            "id": qid, "category": "scenario_v4", "type": "v4",
            "question": text, "question_no_quote": text,
            "document": {"id": stem, "source_filename": doc(code).filename},
            "reference": {"target_node_ids": [g["node_id"] for g in entry["gold"]], "source_node_id": entry["gold"][0]["node_id"]},
            "gold_evidence": [{"node_id": g["node_id"], "role": g["role"], "block_ids": e["block_ids"]}
                              for g, e in zip(entry["gold"], evidence)],
            "gold_source_block_ids": evidence[0]["block_ids"],
            "source_target_chunk_overlap": any(all_blocks <= c for c in chunks[stem]),
            "max_copied_words": copy, "label_status": gold["label_status"]})
        flag = " · ⚠ cần bạn quyết" if "needs_decision" in entry else ""
        review.append(f"### {qid} · {code}{flag}\n\n**Câu hỏi:** {text}\n\n*Nguồn nhãn:* {entry['source']}\n")
        if flag:
            review.append(f"> ⚠ {entry['needs_decision']}\n")
        for g, e in zip(entry["gold"], evidence):
            review.append(f"- [ ] `{g['node_id']}` — *{g['role']}*\n\n  > {e['text'].replace(chr(10), ' / ')}\n")
        for x in entry["excluded"]:
            review.append(f"- ~~`{x['doc']} {x['node_id']}`~~ không tính: {x['reason']}")
        review.append("\n**Nhận xét:** \n\n---\n")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    args.output.write_text(json.dumps({
        "schema_version": "4.0", "description": "Bộ câu hỏi v4 (60 câu), xem data/evaluation/scenario_v4/preregistration.md",
        "label_status": gold["label_status"], "questions": out}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    header = ("# Duyệt nhãn bộ câu hỏi v4 (60 câu)\n\n"
              "Quy tắc nhãn: preregistration.md mục 4 và sửa đổi 10/12/2026. Với mỗi câu: tick nhãn đúng và cần; "
              "ghi nhãn thiếu, nhãn thừa, hoặc node bị loại nhưng thực ra cần. Các câu có ⚠ cần bạn quyết.\n\n---\n")
    write_human_file(args.review, header + "\n".join(review) + "\n", overwrite=args.overwrite_review)
    print(json.dumps({"questions": len(out), "gold_nodes": sum(len(q["gold_evidence"]) for q in out),
                      "needs_decision": [k for k, v in gold["questions"].items() if "needs_decision" in v],
                      "single_chunk": sum(q["source_target_chunk_overlap"] for q in out),
                      "max_copied_words": max(q["max_copied_words"] for q in out)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
