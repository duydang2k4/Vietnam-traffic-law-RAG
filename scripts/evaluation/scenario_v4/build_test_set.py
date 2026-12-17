"""Tạo bộ test cuối cùng của luận văn (122 câu) thành một tệp câu hỏi riêng.

Gồm toàn bộ câu test của ``reference_questions_v3.json`` (theo ``split_v3.json``) và toàn bộ
``reference_questions_v4.json``; giữ nguyên nội dung từng câu, chỉ thêm trường ``stratum``:
``xu_phat`` khi quy định gốc nằm trong một điều NĐ 168 có tiêu đề "Xử phạt…", ngược lại ``khac``.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v4.build_test_set
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from ..scenario_v3.build_candidates import ROOT, Doc

EVAL = ROOT / "data/ban_goc_20261210/evaluation"


def stratum_of(question: dict, docs: dict) -> str:
    stem = question["document"]["id"]
    doc = docs.setdefault(stem, Doc(stem))
    title = doc.title(question["reference"]["source_node_id"].split("/")[0]).split(". ", 1)[1]
    return "xu_phat" if stem == "nghi_dinh_168_2024_nd_cp" and title.startswith("Xử phạt") else "khac"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=EVAL / "reference_questions_test_122.json")
    args = parser.parse_args(argv)
    test_ids = set(json.loads((EVAL / "split_v3.json").read_text(encoding="utf-8"))["test"])
    questions = [q for q in json.loads((EVAL / "reference_questions_v3.json").read_text(encoding="utf-8"))["questions"]
                 if q["id"] in test_ids]
    questions += json.loads((EVAL / "reference_questions_v4.json").read_text(encoding="utf-8"))["questions"]
    docs: dict = {}
    for q in questions:
        q["stratum"] = stratum_of(q, docs)
    ids = [q["id"] for q in questions]
    assert len(ids) == len(set(ids)) == 122, len(ids)
    args.output.write_text(json.dumps({
        "schema_version": "test-1.0",
        "description": "Bộ test cuối cùng của luận văn (122 câu), chốt 10/12/2026. Xem "
                       "data/evaluation/scenario_v4/preregistration.md và docs/thesis_results/ban_goc_20261210/bo_test_gop_122/bao_cao.md.",
        "strata": {"xu_phat": "quy định gốc nằm trong một điều NĐ 168 có tiêu đề 'Xử phạt…'", "khac": "các câu còn lại"},
        "questions": questions}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"questions": len(questions), "strata": Counter(q["stratum"] for q in questions)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
