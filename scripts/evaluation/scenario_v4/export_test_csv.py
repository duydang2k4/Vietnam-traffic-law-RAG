"""Xuất bộ test gộp 122 câu ra CSV: câu hỏi + nội dung văn bản của các quy định cần tìm.

Cùng định dạng với ``data/evaluation/cau_hoi_test_v3_noi_dung.csv``. Nội dung bằng chứng lấy
đúng các block trong ``gold_evidence[].block_ids`` (câu dẫn của khoản + điểm) từ
``data/extracted/<văn bản>/document.json``.

    python -m scripts.evaluation.scenario_v4.export_test_csv
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from scripts.legal_extractor.docx_reader import displayed_text

LABELS = {"article": "Điều", "clause": "khoản", "point": "điểm"}


def citation(node_id: str, doc_label: str) -> str:
    parts = [p.split(":") for p in node_id.split("/")]
    return " ".join(f"{LABELS[k]} {n}" for k, n in reversed(parts)) + f" — {doc_label}"


def index_blocks(blocks: list, out: dict) -> dict:
    for block in blocks:
        out[block["id"]] = block
        for row in block.get("rows", []):
            for cell in row["cells"]:
                index_blocks(cell["blocks"], out)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--input", type=Path, default=Path("data/evaluation/reference_questions_test_122.json"))
    parser.add_argument("--extracted", type=Path, default=Path("data/extracted"))
    parser.add_argument("--output", type=Path, default=Path("data/evaluation/cau_hoi_test_122_noi_dung.csv"))
    args = parser.parse_args(argv)

    questions = json.loads(args.input.read_text(encoding="utf-8"))["questions"]
    docs: dict[str, tuple[str, dict]] = {}
    rows = []
    for q in questions:
        name = q["document"]["id"]
        if name not in docs:
            doc = json.loads((args.extracted / name / "document.json").read_text(encoding="utf-8"))
            meta = doc["metadata"]
            docs[name] = (f"{meta['type']} {meta['number']}", index_blocks(doc["blocks"], {}))
        label, blocks = docs[name]
        cites, evidence = [], []
        for g in q["gold_evidence"]:
            cite = citation(g["node_id"], label)
            cites.append(cite)
            body = "\n".join(displayed_text(blocks[b]).strip() for b in g["block_ids"])
            evidence.append(f"{cite} ({g['role']})\n{body}")
        rows.append({"ma_cau": q["id"], "loai_cau": q["type"], "tang": q["stratum"], "cau_hoi": q["question"],
                     "van_ban": label, "cac_quy_dinh_can_tim": " | ".join(cites),
                     "noi_dung_bang_chung": "\n\n---\n\n".join(evidence),
                     "tep_van_ban_goc": q["document"]["source_filename"]})

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} câu -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
