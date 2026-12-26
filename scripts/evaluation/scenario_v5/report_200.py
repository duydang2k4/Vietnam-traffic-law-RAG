"""Bảng và hình cho bộ test 200 câu (``preregistration.md`` mục 6), vào ``docs/thesis_results/bo_test_200``.

* Hình 1–6, bảng 1–4: như bộ 122 câu (``scenario_v4.make_figures``), tính trên 200 câu; ablation kèm dev 40.
* Bảng 5, hình 7: kết quả theo các nhóm đã đăng ký: 78 câu mới (kết quả chính để kiểm chứng), từng tầng của
  78 câu, 6 văn bản mới (30 câu), 122 câu (hậu kiểm), 200 câu và từng tầng của 200 câu.
* Bảng 6: hiệu số ghép cặp StrucKG − từng baseline theo nhóm. Bảng 7: ablation trên 78 câu mới.
* Bảng 8: bỏ bộ lọc nhãn cạnh ở ba mức ngân sách (200 câu). Phân tích thêm sau khi có kết quả, không đăng ký trước.

Chỉ đọc kết quả từng câu đã ghi (``comparison_200.json``, ``comparison_dev_40.json``); không chạy lại truy hồi.

    python -m scripts.evaluation.scenario_v5.report_200
"""
from __future__ import annotations

import argparse
from pathlib import Path

from ..make_thesis_figures import COLORS, NAMES, SYSTEMS, TEXT, TEXT2, plt, save
from ..migrate_test_122 import EVAL, load
from ..scenario_v4 import make_figures as mf

ROOT = Path(__file__).resolve().parents[3]
QUESTIONS = EVAL / "reference_questions_test_200.json"
RESULTS = EVAL / "ket_qua/comparison_200.json"
DEV = EVAL / "ket_qua/comparison_dev_40.json"
OUTPUT = ROOT / "docs/thesis_results/bo_test_200"
# Sáu văn bản chưa có câu hỏi nào trong bộ 122 câu (scenario_v5/README.md).
NEW_DOCS = {"vbhn_58_vbhn_bxd", "vbhn_65_2026_vbhn_nd_bxd", "thong_tu_108_2026_tt_bca", "vbhn_41_vbhn_bca",
            "vbhn_27_vbhn_bxd", "vbhn_26_vbhn_bxd"}


def groups(questions: list[dict]) -> dict[str, set[str]]:
    new = {q["id"] for q in questions if q["id"].startswith("V5-")}
    by = lambda ids, s: {q["id"] for q in questions if q["id"] in ids and q["stratum"] == s}
    every = {q["id"] for q in questions}
    return {
        "78 câu mới": new,
        "78 câu mới · xử phạt": by(new, "xu_phat"),
        "78 câu mới · quy định khác": by(new, "khac"),
        "6 văn bản mới": {q["id"] for q in questions if q["id"] in new and q["document"]["id"] in NEW_DOCS},
        "122 câu (hậu kiểm)": every - new,
        "200 câu": every,
        "200 câu · xử phạt": by(every, "xu_phat"),
        "200 câu · quy định khác": by(every, "khac"),
    }


class Groups:
    def __init__(self, D: mf.Data, questions: list[dict]):
        self.D, self.groups = D, groups(questions)

    def get(self, group: str, key: str) -> list[dict]:
        return [r for r in self.D.get("test", key) if r["id"] in self.groups[group]]

    def summary(self, group: str, key: str) -> dict:
        r = self.get(group, key)
        s = mf.summarize(r)
        ci = mf.confidence_intervals(r, mf.bootstrap_indices(len(r), mf.RESAMPLES, seed=mf.SEED))
        return {**s, "ci": ci}

    def diff(self, group: str, a: str, b: str, metric: str = "coverage@1000w") -> dict:
        ra, rb = self.get(group, a), self.get(group, b)
        return mf.paired_difference(ra, rb, mf.bootstrap_indices(len(ra), mf.RESAMPLES, seed=mf.SEED))[metric]


def ci(p) -> str:
    return f"[{p[0]:.3f}; {p[1]:.3f}]"


def tables(G: Groups, out: Path) -> None:
    body = []
    for g, ids in G.groups.items():
        row = [g, len(ids)]
        for s in SYSTEMS:
            st = G.summary(g, mf.CONFIG[s])
            row += [f"{st['coverage@1000w']:.3f}", f"{st['complete@1000w']:.3f}"]
        st = G.summary(g, mf.CONFIG["struckg"])
        row += [ci(st["ci"]["coverage@1000w"]), ci(st["ci"]["complete@1000w"])]
        body.append(row)
    header = ["Nhóm", "n"]
    for s in SYSTEMS:
        header += [f"{NAMES[s]} cov@1000w", "complete@1000w"]
    header += ["StrucKG KTC 95% cov", "StrucKG KTC 95% complete"]
    mf.write_csv(out, "bang_5_theo_nhom", header, body)

    body = []
    for b in mf.BASELINES:
        for g in G.groups:
            d = G.diff(g, mf.CONFIG["struckg"], mf.CONFIG[b])
            c = G.diff(g, mf.CONFIG["struckg"], mf.CONFIG[b], "complete@1000w")
            body.append([f"StrucKG − {NAMES[b]}", g, len(G.groups[g]), f"{d['diff']:+.3f}", ci(d["ci95"]), d["p_le_0"],
                         f"{c['diff']:+.3f}", ci(c["ci95"])])
    mf.write_csv(out, "bang_6_hieu_so_theo_nhom", ["So sánh", "Nhóm", "n", "Δ cov@1000w", "KTC 95%", "P(Δ ≤ 0)",
                                                   "Δ complete@1000w", "KTC 95%"], body)

    body = []
    full = mf.CONFIG["struckg"]
    names = G.D.ablations()
    for k in ["full", *names]:
        key = f"struckg|point|{k}"
        row = [names.get(k, "Cấu hình đầy đủ"), k]
        for g in ("78 câu mới", "78 câu mới · xử phạt"):
            st = G.summary(g, key)
            row += [f"{st['coverage@1000w']:.3f}", f"{st['complete@1000w']:.3f}"]
            if k == "full":
                row += ["", ""]
            else:
                d = G.diff(g, key, full)
                row += [f"{d['diff']:+.3f}", ci(d["ci95"])]
        body.append(row)
    mf.write_csv(out, "bang_7_ablation_78", ["Biến thể", "Mã",
                                             "78 câu cov@1000w", "complete@1000w", "Δ cov", "KTC 95%",
                                             "78 câu xử phạt cov@1000w", "complete@1000w", "Δ cov", "KTC 95%"], body)


def filter_by_budget(G: Groups, out: Path) -> None:
    """Biến thể không lọc nhãn cạnh so với cấu hình đầy đủ ở 500, 1000 và 2000 từ (hiệu số = không lọc − đầy đủ)."""
    import numpy as np
    full = G.get("200 câu", mf.CONFIG["struckg"])
    other = {r["id"]: r for r in G.get("200 câu", "struckg|point|no_filter")}
    indices = mf.bootstrap_indices(len(full), mf.RESAMPLES, seed=mf.SEED)
    body = []
    for budget in (500, 1000, 2000):
        row = [budget]
        for metric in (f"coverage@{budget}w", f"complete@{budget}w"):
            a = np.array([float(r[metric]) for r in full])
            b = np.array([float(other[r["id"]][metric]) for r in full])
            d = b - a
            row += [f"{a.mean():.3f}", f"{b.mean():.3f}", f"{d.mean():+.3f}",
                    ci(np.percentile(d[indices].mean(axis=1), [2.5, 97.5])), int((d < 0).sum()), int((d > 0).sum())]
        body.append(row)
    columns = ["có lọc", "không lọc", "Δ", "KTC 95%", "số câu kém hơn khi bỏ lọc", "số câu tốt hơn khi bỏ lọc"]
    mf.write_csv(out, "bang_8_bo_loc_theo_ngan_sach",
                 ["Ngân sách", *(f"cov {c}" for c in columns), *(f"complete {c}" for c in columns)], body)


def fig_groups(G: Groups, out: Path) -> None:
    """Hiệu số StrucKG − Legal KG theo nhóm, hai thước đo."""
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.6), sharey=True)
    names = list(G.groups)
    ys = list(range(len(names)))[::-1]
    for ax, metric in zip(axes, ("coverage@1000w", "complete@1000w")):
        for y, g in zip(ys, names):
            d = G.diff(g, mf.CONFIG["struckg"], mf.CONFIG["legal_kg"], metric)
            lo, hi = d["ci95"]
            main = g == "78 câu mới"
            ax.plot([lo, hi], [y, y], color=TEXT if main else TEXT2, linewidth=2 if main else 1.2)
            ax.scatter([d["diff"]], [y], s=60 if main else 36, zorder=3,
                       color=COLORS["struckg"] if main else "white", edgecolor=COLORS["struckg"], linewidth=1.5)
            ax.text(0.62, y, f"{d['diff']:+.3f} [{lo:+.3f}; {hi:+.3f}]", va="center", fontsize=7.5,
                    color=TEXT if main else TEXT2)
        ax.axvline(0, color=TEXT2, linewidth=1)
        ax.set_xlim(-0.2, 0.6)
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel(f"Δ {metric} (StrucKG − Legal KG)")
    axes[0].set_yticks(ys, [f"{g} (n = {len(G.groups[g])})" for g in names], fontsize=8.5)
    axes[0].set_title("coverage@1000w", fontsize=9.5, color=TEXT, loc="left")
    axes[1].set_title("complete@1000w", fontsize=9.5, color=TEXT, loc="left")
    fig.suptitle("Hiệu số ghép cặp StrucKG − Legal KG theo nhóm câu hỏi (KTC 95%)", x=0.0, ha="left",
                 fontsize=10, color=TEXT)
    fig.text(0.0, -0.02, "Chấm đặc: 78 câu mới, kết quả chính để kiểm chứng (chưa ai xem kết quả hệ thống trước khi "
             "chốt nhãn). 122 câu là hậu kiểm.", fontsize=7.5, color=TEXT2)
    fig.tight_layout()
    save(fig, out, "hinh_7_theo_nhom")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args(argv)
    mf.main(["--questions", str(QUESTIONS), "--results", str(RESULTS), "--dev", str(DEV),
             "--dev-label", "Tập phát triển (n = 40)", "--output", str(args.output)])
    G = Groups(mf.Data(QUESTIONS, [RESULTS], DEV, "Tập phát triển (n = 40)"), load(QUESTIONS)["questions"])
    tables(G, args.output)
    filter_by_budget(G, args.output)
    fig_groups(G, args.output)
    print(f"Đã ghi bảng 5–8 và hình 7 vào {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
