"""So nhãn mù của tác giả (``blind_labelling.md``) với nhãn của bộ v5 (``gold.json``).

Mỗi quy định được quy về tập đơn vị lá (điểm, hoặc khoản/điều không có con) để ghi cả khoản hay liệt kê
từng điểm của khoản đều được tính như nhau. Ghi chú "Phân vân: ... `quy định`" được đọc thành nhãn phân vân
và báo riêng (không tính vào nhãn chính). Chỉ đọc các câu trong phiếu mù; nhãn của chúng không đổi khi duyệt.

    python -m scripts.evaluation.scenario_v5.blind_agreement
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from ..migrate_test_122 import EXTRACTED
from ..scenario_v3.build_candidates import Doc
from .sample_seeds import OUT

# Tên văn bản tác giả ghi → mã trong gold.json (văn bản hợp nhất trong kho chứa văn bản gốc đó).
DOC_NAMES = {
    "NĐ 168": "NĐ168", "NĐ 94/2026/NĐ-CP": "NĐ94",
    "NĐ 158/2024": "VBHN58", "NĐ 165/2024": "VBHN65",
    "TT 79/2024/TT-BCA": "VBHN41", "TT 14/2025/TT-BXD": "VBHN27", "TT 12/2025/TT-BXD": "VBHN26",
    "Luật TTATGTĐB 2024": "VBHN55",
}
LABEL = re.compile(r"^(?P<doc>.+?) – Điều (?P<a>\w+)(?:, khoản (?P<c>\w+))?(?:, điểm (?P<p>\w+))?$")


def node_id(text: str) -> tuple[str, str]:
    m = LABEL.match(text.strip())
    if not m or m["doc"] not in DOC_NAMES:
        raise ValueError(f"không đọc được quy định: {text!r}")
    parts = [f"article:{m['a']}"] + [f"{k}:{m[g]}" for k, g in (("clause", "c"), ("point", "p")) if m[g]]
    return DOC_NAMES[m["doc"]], "/".join(parts)


def parse(sheet: str) -> dict:
    out = {}
    for block in re.split(r"^### ", sheet, flags=re.M)[1:]:
        qid = block.split("\n", 1)[0].strip()
        body = block.split("**Quy định cần tìm (bạn ghi):**", 1)[1]
        labels, _, note = body.partition("**Ghi chú:**")
        main = [node_id(line[2:]) for line in labels.splitlines() if line.startswith("- ")]
        unsure_text = note.split("Phân vân", 1)[1] if "Phân vân" in note else ""
        unsure = [node_id(t) for t in re.findall(r"`([^`]+ – Điều [^`]+)`", unsure_text)]
        out[qid] = {"labels": main, "unsure": unsure}
    return out


def leaves(doc: Doc, nid: str) -> set[str]:
    kids = doc.children[nid]
    return {nid} if not kids else set().union(*(leaves(doc, k) for k in kids))


def compare(blind: dict, gold: dict) -> dict:
    docs: dict[str, Doc] = {}

    def units(pairs) -> set[tuple[str, str]]:
        found = set()
        for code, nid in pairs:
            d = docs.setdefault(code, Doc(gold["doc_codes"][code], EXTRACTED))
            if nid not in d.nodes:
                raise ValueError(f"{code} {nid} không có trong văn bản")
            found |= {(code, leaf) for leaf in leaves(d, nid)}
        return found

    rows, tp, fp, fn, tp_u, fn_u = [], 0, 0, 0, 0, 0
    for qid, b in blind.items():
        entry = gold["questions"][qid]
        if "decision" in entry:
            raise ValueError(f"{qid}: nhãn đã đổi khi duyệt, phiếu mù không còn so được với nhãn nháp")
        g = units((x["doc"], x["node_id"]) for x in entry["gold"])
        mine, unsure = units(b["labels"]), units(b["unsure"])
        tp += len(g & mine); fp += len(mine - g); fn += len(g - mine)
        tp_u += len(g & (mine | unsure)); fn_u += len(g - mine - unsure)
        rows.append({"id": qid, "exact": g == mine,
                     "missing": sorted(f"{c} {n}" for c, n in g - mine),
                     "extra": sorted(f"{c} {n}" for c, n in mine - g),
                     "missing_but_unsure": sorted(f"{c} {n}" for c, n in (g - mine) & unsure)})
    return {
        "questions": len(rows), "exact_match": sum(r["exact"] for r in rows),
        "units": {"gold": tp + fn, "blind": tp + fp, "agree": tp,
                  "precision": round(tp / (tp + fp), 4), "recall": round(tp / (tp + fn), 4)},
        "units_with_unsure": {"agree": tp_u, "recall": round(tp_u / (tp_u + fn_u), 4)},
        "rows": rows,
    }


def main() -> int:
    gold = json.loads((OUT / "gold.json").read_text(encoding="utf-8"))
    blind = parse((OUT / "blind_labelling.md").read_text(encoding="utf-8"))
    result = {"description": "Phiếu mù 15 câu test (tác giả, làm trước khi xem nhãn nháp) so với nhãn bộ v5; "
                             "đơn vị so là quy định lá (điểm, hoặc khoản/điều không có con)",
              **compare(blind, gold)}
    (OUT / "blind_agreement.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                                              encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
