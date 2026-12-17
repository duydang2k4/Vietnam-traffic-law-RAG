"""Chia bộ câu hỏi thành dev/test cố định, dùng chung cho mọi hệ thống.

* Gom theo (văn bản, điều nguồn): các câu hỏi cùng một điều nguồn luôn nằm
  cùng một phía, tránh việc tinh chỉnh trên dev nhìn thấy gần như cùng câu ở test.
* Phân tầng theo văn bản: mỗi văn bản góp khoảng ``--dev-share`` số câu cho dev.
* Thứ tự nhóm xác định bằng SHA-256 của khóa nhóm cộng ``--seed`` nên chạy lại
  luôn cho cùng kết quả, không phụ thuộc thứ tự trong file.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.make_split
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def source_article(question: dict) -> str:
    match = re.match(r"^article:[^/]+", question["reference"]["source_node_id"])
    return match.group() if match else question["reference"]["source_node_id"]


def make_split(questions: list[dict], dev_share: float, seed: str, stratify: str = "document",
               dev_count: int | None = None) -> dict[str, str]:
    """Groups are (document, source article); each group sits in the stratum of its most common
    ``stratify`` value (document, or question type R/F/S), so a group never straddles dev/test."""
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for q in questions:
        groups[(q["document"]["id"], source_article(q))].append(q)
    strata: dict[str, list[tuple]] = defaultdict(list)
    for key, members in groups.items():
        value = (key[0] if stratify == "document"
                 else Counter(q[stratify] for q in members).most_common(1)[0][0])
        strata[value].append(key)
    total = len(questions)
    assignment = {}
    for stratum, keys in sorted(strata.items()):
        size = sum(len(groups[k]) for k in keys)
        want = round(size * (dev_count / total if dev_count else dev_share))
        # v2 (stratify=document) keeps its original ordering string.
        tag = (lambda k: f"{seed}|{k[0]}|{k[1]}") if stratify == "document" else               (lambda k: f"{seed}|{stratum}|{k[0]}|{k[1]}")
        order = sorted(keys, key=lambda k: hashlib.sha256(tag(k).encode()).hexdigest())
        dev = 0
        for key in order:
            ids = [q["id"] for q in groups[key]]
            # Nhận nhóm vào dev nếu làm số câu dev gần mục tiêu hơn (không vượt quá xa).
            side = "dev" if abs(dev + len(ids) - want) < abs(dev - want) else "test"
            if side == "dev":
                dev += len(ids)
            for qid in ids:
                assignment[qid] = side
    return assignment


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--questions", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/reference_questions_v2.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/split_v2.json")
    parser.add_argument("--dev-share", type=float, default=1 / 3)
    parser.add_argument("--dev-count", type=int, help="Số câu dev mục tiêu (thay cho --dev-share).")
    parser.add_argument("--stratify", choices=("document", "type"), default="document")
    parser.add_argument("--seed", default="v2-23",
                        help="v2-23: seed đầu tiên (trong 200) cân bằng dev/test theo số câu, câu cross-chunk và câu nhiều đích; chọn không dựa trên kết quả hệ thống.")
    args = parser.parse_args(argv)
    data = json.loads(args.questions.read_text(encoding="utf-8"))
    questions = data["questions"]
    assignment = make_split(questions, args.dev_share, args.seed, args.stratify, args.dev_count)
    by_side = {side: sorted(q for q, s in assignment.items() if s == side) for side in ("dev", "test")}
    stats = {side: {"questions": len(by_side[side]),
                    "by_document": dict(Counter(q["document"]["id"] for q in questions if assignment[q["id"]] == side)),
                    "cross_chunk": sum(not q["source_target_chunk_overlap"] for q in questions
                                       if assignment[q["id"]] == side),
                    "by_type": dict(Counter(q.get("type", "-") for q in questions if assignment[q["id"]] == side)),
                    "multi_target": sum(len(q["reference"]["target_node_ids"]) > 1 for q in questions
                                        if assignment[q["id"]] == side)}
             for side in ("dev", "test")}
    output = {"questions_file": args.questions.relative_to(ROOT).as_posix() if args.questions.is_relative_to(ROOT)
              else str(args.questions),
              "questions_sha256": hashlib.sha256(args.questions.read_bytes()).hexdigest(),
              "method": f"grouped by (document, source article), stratified by {args.stratify}, sha256 order",
              "dev_share": args.dev_share, "dev_count": args.dev_count, "seed": args.seed, "stats": stats, **by_side}
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
