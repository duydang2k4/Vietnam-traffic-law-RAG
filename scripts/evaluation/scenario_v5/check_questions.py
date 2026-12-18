"""Kiểm tra câu hỏi v5 (chưa có nhãn) và xuất phiếu gán nhãn mù.

Như v4: câu hỏi không nêu số hiệu điều/khoản/điểm; chuỗi từ chung dài nhất với quy định gốc (kèm câu
dẫn của khoản) không vượt ``--max-copy`` từ. Phiếu mù ``blind_labelling.md`` gồm 15 câu test (6
``xu_phat``, 9 ``khac``), chọn theo thứ tự SHA-256 của ``v5-blind|<mã>`` trong từng tầng; chỉ có câu hỏi.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v5.check_questions
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from ..safe_io import write_human_file
from ..scenario_v3.build_questions import NUMBERED, longest_common_run, words
from .sample_seeds import OUT

BLIND_COUNT = {"xu_phat": 6, "khac": 9}

BLIND_HEADER = """# Phiếu gán nhãn mù, bộ v5 (15 câu test)

**Làm trước khi xem nhãn nháp** (`gold.json`, `review.md`). Với mỗi câu, ghi mọi quy định (văn bản, điều, khoản,
điểm) mà một câu trả lời **đầy đủ và đúng phạm vi câu hỏi** cần dựa vào, theo quy tắc nhãn của bộ 122 câu
(`scenario_v4/preregistration.md` mục 4 và hai sửa đổi ngày 10/12/2026). Chỉ ghi quy định trong văn bản chứa
câu trả lời; không cần ghi câu dẫn của khoản khi đã ghi điểm. Có thể tra `data/raw/` hoặc nguồn công khai;
không xem `seeds.json`, `questions_draft.json` hay kết quả hệ thống.

Ghi theo dạng: `NĐ 168 – Điều 6, khoản 9, điểm b` (mỗi dòng một quy định), kèm ghi chú nếu phân vân.
"""


def blind_ids(seeds: list[dict]) -> list[str]:
    out = []
    for stratum, count in BLIND_COUNT.items():
        ids = [s["seed_id"] for s in seeds if s["split"] == "test" and s["stratum"] == stratum]
        out += sorted(ids, key=lambda i: hashlib.sha256(f"v5-blind|{i}".encode()).hexdigest())[:count]
    return sorted(out)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--draft", type=Path, default=OUT / "questions_draft.json")
    parser.add_argument("--seeds", type=Path, default=OUT / "seeds.json")
    parser.add_argument("--max-copy", type=int, default=7)
    parser.add_argument("--overwrite-blind", action="store_true",
                        help="Ghi đè blind_labelling.md đã có (mặc định giữ nguyên vì chứa nhãn mù đã điền).")
    args = parser.parse_args(argv)

    seeds = json.loads(args.seeds.read_text(encoding="utf-8"))["seeds"]
    by_seed = {s["seed_id"]: s for s in seeds}
    questions = json.loads(args.draft.read_text(encoding="utf-8"))["questions"]
    errors = []
    if sorted(q["id"] for q in questions) != sorted(by_seed):
        errors.append("Mã câu hỏi không khớp với seeds.json")
    for q in questions:
        text = q["question"]
        if NUMBERED.search(text):
            errors.append(f"{q['id']}: câu hỏi nêu số hiệu ({NUMBERED.search(text).group()})")
        run = longest_common_run(words(text), words(by_seed[q["id"]]["text"]))
        if run > args.max_copy:
            errors.append(f"{q['id']}: chép {run} từ liên tiếp từ quy định gốc")
    by_id = {q["id"]: q for q in questions}
    blind = blind_ids(seeds)
    lines = [BLIND_HEADER]
    for qid in blind:
        lines += ["---", f"### {qid}", "", f"**Câu hỏi:** {by_id[qid]['question']}", "",
                  "**Quy định cần tìm (bạn ghi):**", "", "- ", "", "**Ghi chú:**", ""]
    write_human_file(OUT / "blind_labelling.md", "\n".join(lines), overwrite=args.overwrite_blind)
    for e in errors:
        print(e, file=sys.stderr)
    print(json.dumps({"questions": len(questions), "errors": len(errors), "blind": blind}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
