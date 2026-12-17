"""Báo cáo v4 theo preregistration.md mục 6: v4 riêng, gộp v3 test + v4, theo tầng (xu_phat / khac).

Đọc kết quả từng câu của ``compare_strucchunk_legal_kg`` (comparison_v4.json, comparison_v3_test.json),
không chạy lại hệ thống. Hiệu số ghép cặp là StrucKG − từng baseline, bootstrap cùng số lần và cùng seed
với script so sánh. Ablation StrucKG báo cáo so với ``full``.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v4.report
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from ..compare_strucchunk_legal_kg import (CI_METRICS, ROOT, bootstrap_indices, confidence_intervals,
                                           paired_difference, summarize)

EVAL = ROOT / "data/evaluation"
GOC = ROOT / "data/ban_goc_20261210/evaluation"
FIELD = "question_no_quote"
SYSTEMS = {"naive100w": "legal_kg|naive100w|dense|base", "strucchunk": "strucchunk|article|hybrid|plain",
           "legal_kg": "legal_kg|point|dense|combined", "struckg": "struckg|point|full"}
METRICS = ("coverage@500w", "coverage@1000w", "coverage@2000w", "complete@1000w")
SEED = 20261207


def rows(result: dict, key: str) -> list[dict]:
    # JSON lưu cặp (trúng, tổng) của cite_* thành list; summarize cần tuple.
    return [{k: tuple(v) if isinstance(v, list) else v for k, v in r.items()}
            for r in result["per_question"][f"{key}|{FIELD}"]]


def block(sets: dict[str, list[dict]], resamples: int) -> dict:
    """sets: system/variant name -> per-question rows (same ids, same order)."""
    n = len(next(iter(sets.values())))
    indices = bootstrap_indices(n, resamples, seed=SEED)
    out = {"n": n, "systems": {}, "struckg_minus": {}}
    for name, r in sets.items():
        s = summarize(r)
        ci = confidence_intervals(r, indices)
        out["systems"][name] = {m: s[m] for m in METRICS} | {"ci95_coverage@1000w": ci["coverage@1000w"]}
    for name, r in sets.items():
        if name != "struckg" and name in SYSTEMS:
            d = paired_difference(sets["struckg"], r, indices)
            out["struckg_minus"][name] = {m: d[m] for m in ("coverage@1000w", "complete@1000w")}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--v4", type=Path, default=GOC / "chunking_comparison/comparison_v4.json")
    parser.add_argument("--v3-test", type=Path, default=GOC / "chunking_comparison/comparison_v3_test.json")
    parser.add_argument("--seeds", type=Path, default=EVAL / "scenario_v4/seeds.json")
    parser.add_argument("--output", type=Path, default=GOC / "chunking_comparison/report_v4.json")
    parser.add_argument("--resamples", type=int, default=2000)
    args = parser.parse_args(argv)
    v4 = json.loads(args.v4.read_text(encoding="utf-8"))
    v3 = json.loads(args.v3_test.read_text(encoding="utf-8"))
    stratum = {s["seed_id"]: s["stratum"] for s in json.loads(args.seeds.read_text(encoding="utf-8"))["seeds"]}
    ablations = sorted(k.split("|")[2] for k in v4["per_question"] if k.startswith("struckg|point|") and k.endswith(FIELD))

    def pick(result, ids=None, keys=SYSTEMS):
        out = {}
        for name, key in keys.items():
            r = sorted(rows(result, key), key=lambda x: x["id"])
            out[name] = [x for x in r if ids is None or x["id"] in ids]
        return out

    report = {"note": "StrucKG − baseline, bootstrap ghép cặp; preregistration.md mục 6.",
              "v4": block(pick(v4), args.resamples)}
    for name in ("xu_phat", "khac"):
        ids = {k for k, v in stratum.items() if v == name}
        report[f"v4_{name}"] = block(pick(v4, ids), args.resamples)
    pooled = {name: pick(v3)[name] + pick(v4)[name] for name in SYSTEMS}
    report["v3_test_plus_v4"] = block(pooled, args.resamples)
    abl = {name: sorted(rows(v4, f"struckg|point|{name}"), key=lambda x: x["id"]) for name in ablations}
    indices = bootstrap_indices(len(abl["full"]), args.resamples, seed=SEED)
    report["v4_ablations_minus_full"] = {
        name: {"coverage@1000w": summarize(r)["coverage@1000w"],
               "diff_vs_full": paired_difference(r, abl["full"], indices)["coverage@1000w"]}
        for name, r in abl.items() if name != "full"}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    def show(title, b):
        print(f"\n## {title} (n={b['n']})")
        print("| hệ thống | cov@500w | cov@1000w [CI95] | cov@2000w | complete@1000w |\n|---|---|---|---|---|")
        for name, s in b["systems"].items():
            print(f"| {name} | {s['coverage@500w']:.3f} | {s['coverage@1000w']:.3f} {s['ci95_coverage@1000w']} | "
                  f"{s['coverage@2000w']:.3f} | {s['complete@1000w']:.3f} |")
        for name, d in b["struckg_minus"].items():
            c = d["coverage@1000w"]
            print(f"- StrucKG − {name}: cov@1000w {c['diff']:+.3f} {c['ci95']}, P(≤0)={c['p_le_0']}")
    for key in ("v4", "v4_xu_phat", "v4_khac", "v3_test_plus_v4"):
        show(key, report[key])
    print("\n## Ablation trên v4 (cov@1000w, so với full)")
    for name, a in report["v4_ablations_minus_full"].items():
        d = a["diff_vs_full"]
        print(f"- {name}: {a['coverage@1000w']:.3f} ({d['diff']:+.3f} {d['ci95']})")
    assert set(CI_METRICS) >= {"coverage@1000w", "complete@1000w"}
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
