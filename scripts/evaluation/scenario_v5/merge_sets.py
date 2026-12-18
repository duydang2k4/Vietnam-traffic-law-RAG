"""Gộp bộ v5 vào tập dev 40 câu (30 + 10) và bộ test 200 câu (122 + 78) (``preregistration.md`` mục 4).

Mã câu, tầng và nhãn giữ nguyên. Dừng nếu: SHA-256 nguồn của ba bộ khác nhau hoặc khác kho hiện tại; nhãn v5
chưa được tác giả duyệt; mã câu trùng; thành phần sai; dev và test dùng chung điều gốc.

    python -m scripts.evaluation.scenario_v5.merge_sets
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from ..migrate_test_122 import DEV, EVAL, TEST, export_csv, load, sources
from ..scenario_v3.build_candidates import article_of
from .sample_seeds import OUT

DEV_40 = "reference_questions_dev_40.json"
TEST_200 = "reference_questions_test_200.json"
DEV_40_CSV = "cau_hoi_dev_40_noi_dung.csv"
TEST_200_CSV = "cau_hoi_test_200_noi_dung.csv"
STRATA = {"dev": {"xu_phat": 16, "khac": 24}, "test": {"xu_phat": 93, "khac": 107}}


def source_articles(rows: list) -> set[tuple[str, str]]:
    """(văn bản, điều) của quy định gốc; câu v5 dùng quy định gốc của mẫu (``seed_node_id``)."""
    return {(q["document"]["id"], article_of(q["reference"].get("seed_node_id") or q["reference"]["source_node_id"]))
            for q in rows}


def merge(test: dict, dev: dict, v5: dict, hashes: dict) -> tuple[dict, dict]:
    if not v5["label_status"].startswith("author_reviewed"):
        raise ValueError("Nhãn v5 chưa được tác giả duyệt")
    if not test["sources_sha256"] == dev["sources_sha256"] == v5["sources_sha256"] == hashes:
        raise ValueError("SHA-256 nguồn không khớp giữa các bộ hoặc với data/raw; chạy lại reproduce questions")
    parts = {s: [q for q in v5["questions"] if q["split"] == s] for s in ("dev", "test")}
    dev_rows, test_rows = dev["questions"] + parts["dev"], test["questions"] + parts["test"]
    ids = [q["id"] for q in dev_rows + test_rows]
    if len(ids) != len(set(ids)) or (len(dev_rows), len(test_rows)) != (40, 200):
        raise ValueError("Sai thành phần hoặc trùng mã câu")
    for name, rows in (("dev", dev_rows), ("test", test_rows)):
        if Counter(q["stratum"] for q in rows) != STRATA[name]:
            raise ValueError(f"Sai số câu theo tầng ở {name}: {Counter(q['stratum'] for q in rows)}")
    shared = source_articles(dev_rows) & source_articles(test_rows)
    if shared:
        raise ValueError(f"Dev và test dùng chung điều gốc: {sorted(shared)}")
    common = dict(strata=test["strata"], sources_sha256=hashes)
    return (
        dict(schema_version="dev-2.0",
             description="Tập dev 40 câu: 30 câu của reference_questions_dev_30.json và 10 câu D5- của bộ v5 "
                         "(scenario_v5, tác giả duyệt ngày 18/12/2026). Không dùng chung điều gốc với bộ test.",
             parts={"dev_30": len(dev["questions"]), "v5_dev": len(parts["dev"])}, **common, questions=dev_rows),
        dict(schema_version="test-2.0",
             description="Bộ test 200 câu: 122 câu của reference_questions_test_122.json (hậu kiểm) và 78 câu V5- "
                         "của bộ v5 (scenario_v5, tác giả duyệt ngày 18/12/2026, chưa ai xem kết quả hệ thống "
                         "trước khi chốt nhãn).",
             parts={"test_122": len(test["questions"]), "v5_test": len(parts["test"])}, **common, questions=test_rows),
    )


def main() -> int:
    dev40, test200 = merge(load(EVAL / TEST), load(EVAL / DEV), load(OUT / "reference_questions_v5.json"), sources())
    for name, data, csv in ((DEV_40, dev40, DEV_40_CSV), (TEST_200, test200, TEST_200_CSV)):
        (EVAL / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        export_csv(["--input", str(EVAL / name), "--output", str(EVAL / csv)])
        print(name, data["parts"], dict(Counter(q["stratum"] for q in data["questions"])),
              sum(len(q["gold_evidence"]) for q in data["questions"]), "bằng chứng")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
