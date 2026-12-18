"""Kiểm tra gold.json của v5, xuất review.md (tác giả duyệt) và reference_questions_v5.json.

Như ``scenario_v4.build_reference``, trên kho ngày 17/12/2026:
* mọi node nhãn và node bị loại tồn tại trong văn bản trích xuất; nhãn cùng văn bản với câu hỏi;
* bằng chứng gồm block của node, hậu duệ và câu dẫn của khoản với điểm; bỏ block rỗng;
* tầng tính theo quy tắc của bộ 122 câu (điều "Xử phạt…" của NĐ 168) và phải khớp tầng lúc lấy mẫu;
* số từ chép liên tiếp nhiều nhất với văn bản nhãn: chỉ cảnh báo (câu hỏi đã cố định trước khi gán nhãn).

Gộp vào bộ dev 40 / test 200 làm ở bước sau, khi tác giả đã duyệt xong nhãn.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v5.build_reference
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from ..migrate_test_122 import EXTRACTED, STRUCCHUNKS, sources
from ..safe_io import write_human_file
from ..scenario_v3.build_candidates import Doc
from ..scenario_v3.build_questions import chunk_blocks, longest_common_run, words
from .sample_seeds import OUT, SANCTION_DOC


def build(gold: dict, questions: dict, seeds: dict, max_copy: int) -> tuple[list, list, list]:
    codes = gold["doc_codes"]
    docs, chunks, problems, rows, review = {}, {}, [], [], []
    doc = lambda code: docs.setdefault(codes[code], Doc(codes[code], EXTRACTED))
    for qid, entry in sorted(gold["questions"].items()):
        text, seed = questions[qid], seeds[qid]
        code = entry["gold"][0]["doc"]
        stem = codes[code]
        for g in entry["gold"] + entry["excluded"]:
            if g["node_id"] not in doc(g["doc"]).nodes:
                problems.append(f"{qid}: node không tồn tại {g['doc']} {g['node_id']}")
        if any(g["doc"] != code for g in entry["gold"]) or stem != seed["document"]:
            problems.append(f"{qid}: nhãn khác văn bản của câu hỏi")
        if any(p.startswith(qid) for p in problems):
            continue
        d = doc(code)
        evidence = []
        for g in entry["gold"]:
            e = d.evidence(g["node_id"])
            blocks = [b for b in e["block_ids"] if d.text.get(b, "").strip()]
            if not blocks or "đã bị bãi bỏ" in e["text"].casefold():
                problems.append(f"{qid}: {g['node_id']} không có nội dung")
            evidence.append({"node_id": g["node_id"], "role": g["role"], "block_ids": blocks, "text": e["text"]})
        copy = max(longest_common_run(words(text), words(e["text"])) for e in evidence)
        if copy > max_copy:
            print(f"cảnh báo {qid}: trùng {copy} từ liên tiếp với văn bản nhãn", file=sys.stderr)
        title = d.nodes[entry["gold"][0]["node_id"].split("/")[0]].get("title", "") or ""
        stratum = "xu_phat" if stem == SANCTION_DOC and title.startswith("Xử phạt") else "khac"
        if stratum != seed["stratum"]:
            problems.append(f"{qid}: tầng {stratum} khác tầng lúc lấy mẫu {seed['stratum']}")
        if stem not in chunks:
            chunks[stem] = chunk_blocks(stem, STRUCCHUNKS)
        blocks = {b for e in evidence for b in e["block_ids"]}
        if not blocks <= set().union(*chunks[stem]):
            problems.append(f"{qid}: bằng chứng không nằm trong StrucChunk")
        rows.append({
            "id": qid, "split": seed["split"], "category": "scenario_v5", "type": "v5", "stratum": stratum,
            "question": text, "question_no_quote": text,
            "document": {"id": stem, "source_filename": d.filename},
            "reference": {"source_node_id": evidence[0]["node_id"], "target_node_ids": [e["node_id"] for e in evidence],
                          "seed_node_id": seed["node_id"]},
            "gold_evidence": [{k: e[k] for k in ("node_id", "role", "block_ids")} for e in evidence],
            "gold_source_block_ids": evidence[0]["block_ids"],
            "source_target_chunk_overlap": any(blocks <= c for c in chunks[stem]),
            "max_copied_words": copy, "label_status": gold["label_status"]})
        flag = " · ⚠ cần tác giả quyết" if "needs_decision" in entry else ""
        review.append(f"### {qid} · {seed['split']} · {stratum} · {code}{flag}\n\n**Câu hỏi:** {text}\n")
        if flag:
            review.append(f"> ⚠ {entry['needs_decision']}\n")
        for e in evidence:
            review.append(f"- [ ] `{e['node_id']}` — *{e['role']}*\n\n  > {e['text'].replace(chr(10), ' / ')}\n")
        for x in entry["excluded"]:
            review.append(f"- ~~`{x['doc']} {x['node_id']}`~~ không tính: {x['reason']}")
        review.append("\n**Nhận xét:** \n\n---\n")
    return rows, review, problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--gold", type=Path, default=OUT / "gold.json")
    parser.add_argument("--questions", type=Path, default=OUT / "questions_draft.json")
    parser.add_argument("--seeds", type=Path, default=OUT / "seeds.json")
    parser.add_argument("--output", type=Path, default=OUT / "reference_questions_v5.json")
    parser.add_argument("--review", type=Path, default=OUT / "review.md")
    parser.add_argument("--overwrite-review", action="store_true",
                        help="Ghi đè phiếu duyệt đã có (mặc định giữ nguyên vì có thể chứa nhận xét của tác giả).")
    parser.add_argument("--max-copy", type=int, default=8)
    args = parser.parse_args(argv)
    gold = json.loads(args.gold.read_text(encoding="utf-8"))
    questions = {q["id"]: q["question"] for q in json.loads(args.questions.read_text(encoding="utf-8"))["questions"]}
    seeds = {s["seed_id"]: s for s in json.loads(args.seeds.read_text(encoding="utf-8"))["seeds"]}
    if set(gold["questions"]) != set(questions) or set(questions) != set(seeds):
        print("Mã câu hỏi giữa gold.json, questions_draft.json và seeds.json không khớp", file=sys.stderr)
        return 1
    rows, review, problems = build(gold, questions, seeds, args.max_copy)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    args.output.write_text(json.dumps({
        "schema_version": "v5-1.0",
        "description": "10 câu dev (D5-) và 78 câu test (V5-) trên kho ngày 17/12/2026; xem scenario_v5/README.md",
        "label_status": gold["label_status"], "sources_sha256": sources(), "questions": rows},
        ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    header = ("# Duyệt nhãn bộ câu hỏi v5 (10 dev, 78 test)\n\n"
              "Câu hỏi và nhãn nháp được chuẩn bị với sự hỗ trợ của công cụ AI; tác giả duyệt và quyết định nhãn cuối. "
              "Quy tắc nhãn như bộ 122 câu (`scenario_v4/preregistration.md` mục 4 và hai sửa đổi ngày 10/12/2026). "
              "**Làm phiếu mù `blind_labelling.md` (15 câu) trước khi đọc phiếu này.** Với mỗi câu: tick nhãn đúng và cần; "
              "ghi nhãn thiếu, nhãn thừa, hoặc node bị loại nhưng thực ra cần. Các câu có ⚠ cần tác giả quyết.\n\n---\n")
    write_human_file(args.review, header + "\n".join(review) + "\n", overwrite=args.overwrite_review)
    print(json.dumps({"questions": len(rows), "gold_nodes": sum(len(q["gold_evidence"]) for q in rows),
                      "needs_decision": [k for k, v in gold["questions"].items() if "needs_decision" in v],
                      "single_chunk": sum(q["source_target_chunk_overlap"] for q in rows)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
