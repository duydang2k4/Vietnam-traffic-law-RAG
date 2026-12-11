"""Kiểm tra câu hỏi v4 (chưa có nhãn) và xuất phiếu gán nhãn mù.

Kiểm tra như v3: câu hỏi không nêu số hiệu điều/khoản/điểm; chuỗi từ chung dài nhất với văn
bản quy định gốc (kèm câu dẫn của khoản) không vượt ``--max-copy`` từ. Đối chiếu với nhãn
được thực hiện lại ở bước gán nhãn.

Phiếu mù ``blind_labelling.md`` chỉ chứa câu hỏi của các câu được chọn trong
``preregistration.md``, không có quy định gốc hay nhãn nháp.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v4.check_questions
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from ..safe_io import write_human_file
from ..scenario_v3.build_questions import NUMBERED, longest_common_run, words
from .sample_seeds import OUT

BLIND = ("V4-006", "V4-011", "V4-013", "V4-016", "V4-017", "V4-018", "V4-019", "V4-020",
         "V4-039", "V4-042", "V4-044", "V4-045", "V4-052", "V4-059", "V4-060")

BLIND_HEADER = """# Phiếu gán nhãn mù, bộ v4 (15 câu)

**Làm trước khi xem nhãn nháp.** Với mỗi câu, ghi mọi quy định (văn bản, điều, khoản, điểm) trong 7 văn bản
của corpus mà một câu trả lời **đầy đủ và đúng phạm vi câu hỏi** cần dựa vào. Được phép ghi quy định ở văn
bản khác. Không cần ghi câu dẫn của khoản khi đã ghi điểm (được tính tự động). Có thể tra cứu văn bản
gốc trong `data/raw/` hoặc nguồn công khai; không xem `seeds.json`, `questions_draft.json` hay kết quả hệ thống.

Corpus: Luật 35/2024/QH15 (Đường bộ), Luật 36/2024/QH15 (TTATGT đường bộ), NĐ 168/2024/NĐ-CP, NĐ 151/2024/NĐ-CP,
NĐ 94/2026/NĐ-CP, TT 38/2024/TT-BGTVT, TT 65/2024/TT-BCA.

Ghi theo dạng: `NĐ 168 – Điều 6, khoản 9, điểm b` (mỗi dòng một quy định), kèm ghi chú nếu phân vân.
"""


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--draft", type=Path, default=OUT / "questions_draft.json")
    parser.add_argument("--seeds", type=Path, default=OUT / "seeds.json")
    parser.add_argument("--max-copy", type=int, default=7)
    parser.add_argument("--overwrite-blind", action="store_true",
                        help="Ghi đè blind_labelling.md đã có (mặc định giữ nguyên vì chứa nhãn mù đã điền).")
    args = parser.parse_args(argv)

    seeds = {s["seed_id"]: s for s in json.loads(args.seeds.read_text(encoding="utf-8"))["seeds"]}
    questions = json.loads(args.draft.read_text(encoding="utf-8"))["questions"]
    errors = []
    if sorted(q["id"] for q in questions) != sorted(seeds):
        errors.append("Mã câu hỏi không khớp với seeds.json")
    for q in questions:
        text = q["question"]
        if NUMBERED.search(text):
            errors.append(f"{q['id']}: câu hỏi nêu số hiệu ({NUMBERED.search(text).group()})")
        run = longest_common_run(words(text), words(seeds[q["id"]]["text"]))
        if run > args.max_copy:
            errors.append(f"{q['id']}: chép {run} từ liên tiếp từ quy định gốc")
    by_id = {q["id"]: q for q in questions}
    lines = [BLIND_HEADER]
    for qid in BLIND:
        lines += ["---", f"### {qid}", "", f"**Câu hỏi:** {by_id[qid]['question']}", "",
                  "**Quy định cần tìm (bạn ghi):**", "", "- ", "", "**Ghi chú:**", ""]
    write_human_file(OUT / "blind_labelling.md", "\n".join(lines), overwrite=args.overwrite_blind)
    for e in errors:
        print(e, file=sys.stderr)
    print(json.dumps({"questions": len(questions), "errors": len(errors), "blind": len(BLIND)}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
