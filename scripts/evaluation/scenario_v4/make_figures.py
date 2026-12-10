"""Bảng và hình cho bộ test cuối cùng: gộp test v3 (62 câu) + v4 (60 câu) = 122 câu.

    python -m scripts.evaluation.scenario_v4.make_figures [--output docs/thesis_results/bo_test_gop_122]

Chỉ đọc kết quả từng câu đã ghi (comparison_v3_dev/test.json, comparison_v4.json); không chạy lại truy hồi.
Bộ gộp được chọn làm bộ test cuối cùng ngày 10/12/2026, sau khi đã thấy kết quả v4 (ghi ở
preregistration.md); vì vậy mọi hình chính đều kèm hai thành phần v3 test và v4.

Tầng của bộ gộp dùng một quy tắc cho cả 122 câu: ``xu_phat`` khi quy định gốc nằm trong một điều
NĐ 168 có tiêu đề "Xử phạt…", ngược lại ``khac``. (Tầng đăng ký trước của v4 tính theo đơn vị hành vi,
lệch 3 câu: V4-041, 043, 044; báo cáo v4 riêng ở ``report.py`` dùng tầng đăng ký trước.)
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from ..compare_strucchunk_legal_kg import bootstrap_indices, confidence_intervals, paired_difference, summarize
from ..make_thesis_figures import (ABLATIONS, BUDGETS, COLORS, GRID, MARKERS, NAMES, SYSTEMS, TEXT, TEXT2, plt,
                                   save)
from ..scenario_v3.build_candidates import Doc
from .report import SEED, rows

ROOT = Path(__file__).resolve().parents[3]
EVAL = ROOT / "data/evaluation"
CMP = EVAL / "chunking_comparison"
CONFIG = {"naive100w": "legal_kg|naive100w|dense|base", "strucchunk": "strucchunk|article|hybrid|plain",
          "legal_kg": "legal_kg|point|dense|combined", "struckg": "struckg|point|full"}
BASELINES = ["naive100w", "strucchunk", "legal_kg"]
STRATA = {"xu_phat": "Câu từ điều xử phạt", "khac": "Câu từ quy định khác"}
RESAMPLES = 2000


def load(name: str) -> dict:
    return json.loads((CMP / name).read_text(encoding="utf-8"))


def stratum_of(questions: list[dict]) -> dict[str, str]:
    docs, out = {}, {}
    for q in questions:
        stem = q["document"]["id"]
        d = docs.setdefault(stem, Doc(stem))
        title = d.title(q["reference"]["source_node_id"].split("/")[0]).split(". ", 1)[1]
        out[q["id"]] = "xu_phat" if stem == "nghi_dinh_168_2024_nd_cp" and title.startswith("Xử phạt") else "khac"
    return out


class Data:
    def __init__(self):
        self.dev, self.v3, self.v4 = load("comparison_v3_dev.json"), load("comparison_v3_test.json"), load("comparison_v4.json")
        split = set(json.loads((EVAL / "split_v3.json").read_text(encoding="utf-8"))["test"])
        qs = [q for q in json.loads((EVAL / "reference_questions_v3.json").read_text(encoding="utf-8"))["questions"]
              if q["id"] in split]
        qs += json.loads((EVAL / "reference_questions_v4.json").read_text(encoding="utf-8"))["questions"]
        self.stratum = stratum_of(qs)

    def get(self, part: str, key: str) -> list[dict]:
        """part: v3 | v4 | gop | gop_xu_phat | gop_khac | dev; rows sorted by id."""
        if part == "dev":
            return sorted(rows(self.dev, key), key=lambda r: r["id"])
        if part in ("v3", "v4"):
            return sorted(rows(getattr(self, part), key), key=lambda r: r["id"])
        r = self.get("v3", key) + self.get("v4", key)
        if part == "gop":
            return r
        return [x for x in r if self.stratum[x["id"]] == part.removeprefix("gop_")]

    def summary(self, part: str, key: str, metrics=("coverage@1000w", "complete@1000w")) -> dict:
        r = self.get(part, key)
        s, ci = summarize(r), confidence_intervals(r, bootstrap_indices(len(r), RESAMPLES, seed=SEED))
        return {"n": len(r), **{m: s[m] for m in s if m != "n"}, **{f"ci_{m}": ci[m] for m in metrics}}

    def diff(self, part: str, a: str, b: str, metric="coverage@1000w") -> dict:
        ra, rb = self.get(part, a), self.get(part, b)
        return paired_difference(ra, rb, bootstrap_indices(len(ra), RESAMPLES, seed=SEED))[metric]


def label(s: str) -> str:
    return NAMES[s].replace(" (đề xuất)", "\n(đề xuất)")


def bars_with_ci(ax, xs, vals, cis, colors, width):
    err = [[v - c[0] for v, c in zip(vals, cis)], [c[1] - v for v, c in zip(vals, cis)]]
    bars = ax.bar(xs, vals, width=width, color=colors, edgecolor="white", linewidth=2,
                  yerr=err, error_kw={"ecolor": TEXT2, "elinewidth": 1, "capsize": 3})
    for b, v, hi in zip(bars, vals, err[1]):
        ax.text(b.get_x() + b.get_width() / 2, v + hi + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=7.5, color=TEXT)


# --- Hình -------------------------------------------------------------------------------------
def fig_main(D: Data, out: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
    for ax, metric, title in zip(axes, ("coverage@1000w", "complete@1000w"),
                                 ("Độ phủ bằng chứng (coverage@1000w)", "Đủ mọi đích (complete@1000w)")):
        st = [D.summary("gop", CONFIG[s]) for s in SYSTEMS]
        bars_with_ci(ax, range(4), [x[metric] for x in st], [x[f"ci_{metric}"] for x in st],
                     [COLORS[s] for s in SYSTEMS], 0.62)
        ax.set_xticks(range(4), [label(s) for s in SYSTEMS], fontsize=8.5)
        ax.set_title(title, fontsize=10, color=TEXT, loc="left")
        ax.set_ylim(0, 1.12)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Trung bình trên câu hỏi")
    fig.text(0.0, -0.04, "Bộ test cuối cùng: test v3 (62) + v4 (60) = 122 câu; ngân sách 1000 từ; "
             "thanh lỗi: khoảng tin cậy 95% (bootstrap 2000 lần).", fontsize=8, color=TEXT2)
    save(fig, out, "hinh_1_ket_qua_chinh")


def fig_budget(D: Data, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    ends = []
    for s in SYSTEMS:
        st = D.summary("gop", CONFIG[s])
        ys = [st[f"coverage@{b}w"] for b in BUDGETS]
        ax.plot(BUDGETS, ys, color=COLORS[s], linewidth=2, marker=MARKERS[s], markersize=8,
                markeredgecolor="white", markeredgewidth=1.5)
        ends.append((ys[-1], s))
    placed = []
    for y, s in sorted(ends):
        y_lab = max([y] + [p + 0.035 for p in placed])
        placed.append(y_lab)
        ax.text(BUDGETS[-1] * 1.06, y_lab, f"{NAMES[s]}  {y:.3f}", va="center", fontsize=8.5, color=TEXT)
    ax.set_xscale("log")
    ax.set_xticks(BUDGETS, [str(b) for b in BUDGETS])
    ax.minorticks_off()
    ax.set_xlim(420, 2400)
    ax.set_ylim(0.4, 1.02)
    ax.set_xlabel("Ngân sách ngữ cảnh (từ)")
    ax.set_ylabel("coverage")
    ax.set_title("Độ phủ theo ngân sách ngữ cảnh, bộ test gộp (n = 122)", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_2_theo_ngan_sach")


def fig_parts(D: Data, out: Path) -> None:
    """Cùng chỉ số trên từng thành phần của bộ gộp: test v3, v4 và gộp."""
    parts = [("v3", "Test v3\n(n = 62)"), ("v4", "v4\n(n = 60)"), ("gop", "Gộp\n(n = 122)")]
    fig, ax = plt.subplots(figsize=(8.2, 3.8))
    width = 0.2
    for i, s in enumerate(SYSTEMS):
        st = [D.summary(p, CONFIG[s]) for p, _ in parts]
        xs = [j + (i - 1.5) * width for j in range(len(parts))]
        bars_with_ci(ax, xs, [x["coverage@1000w"] for x in st], [x["ci_coverage@1000w"] for x in st],
                     [COLORS[s]] * len(parts), width)
        ax.bar([0], [0], color=COLORS[s], label=NAMES[s])  # chỉ để có mục chú giải
    ax.set_xticks(range(len(parts)), [t for _, t in parts], fontsize=9)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("coverage@1000w")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=4, fontsize=8.5, frameon=False)
    ax.set_title("coverage@1000w theo thành phần của bộ test", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_3_theo_thanh_phan")


def fig_strata(D: Data, out: Path) -> None:
    parts = [(f"gop_{k}", f"{v}\n(n = {len(D.get(f'gop_{k}', CONFIG['struckg']))})") for k, v in STRATA.items()]
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    width = 0.2
    for i, s in enumerate(SYSTEMS):
        st = [D.summary(p, CONFIG[s]) for p, _ in parts]
        xs = [j + (i - 1.5) * width for j in range(len(parts))]
        bars_with_ci(ax, xs, [x["coverage@1000w"] for x in st], [x["ci_coverage@1000w"] for x in st],
                     [COLORS[s]] * len(parts), width)
        ax.bar([0], [0], color=COLORS[s], label=NAMES[s])
    ax.set_xticks(range(len(parts)), [t for _, t in parts], fontsize=9)
    ax.set_ylim(0, 1.12)
    ax.set_ylabel("coverage@1000w")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=4, fontsize=8.5, frameon=False)
    ax.set_title("coverage@1000w theo tầng câu hỏi, bộ test gộp", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_4_theo_tang")


def fig_diffs(D: Data, out: Path) -> None:
    parts = [("gop", "Gộp (122)"), ("v3", "Test v3 (62)"), ("v4", "v4 (60)"),
             ("gop_xu_phat", "Gộp – điều xử phạt"), ("gop_khac", "Gộp – quy định khác")]
    fig, ax = plt.subplots(figsize=(8, 5.6))
    y, ticks, labels = 0, [], []
    for b in BASELINES:
        ax.text(-0.33, y + 0.15, f"StrucKG − {NAMES[b]}", fontsize=9, color=TEXT, fontweight="bold", va="bottom")
        y -= 0.6
        for p, name in parts:
            d = D.diff(p, CONFIG["struckg"], CONFIG[b])
            lo, hi = d["ci95"]
            main = p == "gop"
            ax.plot([lo, hi], [y, y], color=TEXT if main else TEXT2, linewidth=2 if main else 1.2)
            ax.scatter([d["diff"]], [y], s=60 if main else 36, zorder=3, marker="o",
                       color=COLORS["struckg"] if main else "white", edgecolor=COLORS["struckg"], linewidth=1.5)
            ax.text(0.47, y, f"{d['diff']:+.3f}  [{lo:+.3f}; {hi:+.3f}]", va="center", fontsize=7.8,
                    color=TEXT if main else TEXT2)
            ticks.append(y)
            labels.append(name)
            y -= 0.55
        y -= 0.35
    ax.axvline(0, color=TEXT2, linewidth=1)
    ax.set_ylim(y + 0.2, 0.75)  # chừa chỗ cho dòng tiêu đề nhóm đầu tiên
    ax.set_yticks(ticks, labels, fontsize=8.5)
    ax.set_xlim(-0.33, 0.75)
    ax.set_xticks([-0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4])
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Hiệu số coverage@1000w (StrucKG − baseline), khoảng tin cậy 95%")
    ax.set_title("Hiệu số ghép cặp: StrucKG so với từng baseline", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_5_hieu_so")


def fig_ablation(D: Data, out: Path) -> None:
    keys = list(ABLATIONS)
    full = CONFIG["struckg"]
    fig, ax = plt.subplots(figsize=(8.2, 4.3))
    ys = list(range(len(keys)))[::-1]
    for y, k in zip(ys, keys):
        var = f"struckg|point|{k}"
        dg = D.diff("gop", var, full)
        dd = D.diff("dev", var, full)
        lo, hi = dg["ci95"]
        ax.plot([lo, hi], [y, y], color=TEXT, linewidth=1.6, zorder=1)
        ax.scatter([dd["diff"]], [y], s=90, facecolor="white", edgecolor=TEXT2, linewidth=1.6, marker="s", zorder=2,
                   label="dev v3 (n = 30)" if y == ys[0] else None)
        ax.scatter([dg["diff"]], [y], s=55, color=COLORS["struckg"], edgecolor="white", linewidth=1.2, zorder=3,
                   label="Bộ test gộp (n = 122), KTC 95%" if y == ys[0] else None)
        ax.text(0.17, y, f"gộp {dg['diff']:+.3f} [{lo:+.3f}; {hi:+.3f}] · dev {dd['diff']:+.3f}",
                va="center", fontsize=7.8, color=TEXT)
    ax.axvline(0, color=TEXT2, linewidth=1)
    ax.set_yticks(ys, [ABLATIONS[k] for k in keys])
    ax.set_xlim(-0.26, 0.16)
    ax.set_xlabel("Chênh lệch coverage@1000w so với cấu hình đầy đủ")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.16), ncol=2, fontsize=8.5, frameon=False)
    ax.set_title("Ablation StrucKG: bộ test gộp và dev v3", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_6_ablation")


def fig_questions(D: Data, out: Path) -> None:
    """Hiệu số từng câu StrucKG − Legal KG; cột theo màu hệ thống thắng."""
    a, b = D.get("gop", CONFIG["struckg"]), {r["id"]: r for r in D.get("gop", CONFIG["legal_kg"])}
    fig, axes = plt.subplots(2, 1, figsize=(9, 5.4), sharey=True)
    for ax, (k, name) in zip(axes, STRATA.items()):
        diffs = sorted(((r["coverage@1000w"] - b[r["id"]]["coverage@1000w"], r["id"]) for r in a
                        if D.stratum[r["id"]] == k), reverse=True)
        vals = [d for d, _ in diffs]
        ax.bar(range(len(vals)), vals, width=0.8, linewidth=0,
               color=[COLORS["struckg"] if v > 0 else COLORS["legal_kg"] for v in vals])
        win, lose = sum(v > 1e-9 for v in vals), sum(v < -1e-9 for v in vals)
        ax.axhline(0, color=TEXT2, linewidth=1)
        ax.set_xticks([])
        ax.set_xlim(-1, len(vals))
        ax.set_ylim(-1.4, 1.4)
        ax.set_yticks([-1, -0.5, 0, 0.5, 1])
        ax.grid(axis="x", visible=False)
        ax.set_title(f"{name} (n = {len(vals)}): StrucKG hơn {win} câu, Legal KG hơn {lose} câu, "
                     f"bằng nhau {len(vals) - win - lose} câu", fontsize=9, color=TEXT, loc="left")
        for i, (d, qid) in enumerate(diffs):
            if abs(d) >= 0.5:
                ax.text(i, d + (0.04 if d > 0 else -0.04), qid.replace("SC-", "").replace("V4-", "v4·"),
                        ha="center", va="bottom" if d > 0 else "top", fontsize=5.5, color=TEXT2, rotation=90)
    axes[0].set_ylabel("Δ coverage@1000w")
    axes[1].set_ylabel("Δ coverage@1000w")
    fig.text(0.0, -0.02, "Mỗi cột là một câu, xếp giảm dần. Cột xanh: StrucKG phủ nhiều hơn; cột cam: Legal KG phủ "
             "nhiều hơn. Nhãn: mã câu (số = SC-xxx của v3, v4·xxx = V4-xxx) với |Δ| ≥ 0.5.", fontsize=7.5, color=TEXT2)
    fig.suptitle("Hiệu số từng câu StrucKG − Legal KG, bộ test gộp", x=0.0, ha="left", fontsize=10, color=TEXT)
    fig.tight_layout()
    save(fig, out, "hinh_7_tung_cau")


# --- Bảng -------------------------------------------------------------------------------------
def write_csv(out: Path, slug: str, header: list[str], body: list[list]) -> None:
    with (out / f"{slug}.csv").open("w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([header, *body])


def tables(D: Data, out: Path) -> dict:
    ci = lambda p: f"[{p[0]:.3f}; {p[1]:.3f}]"
    numbers = {}
    body = []
    for s in SYSTEMS:
        st = D.summary("gop", CONFIG[s])
        numbers[s] = st
        body.append([NAMES[s], CONFIG[s], f"{st['coverage@500w']:.3f}", f"{st['coverage@1000w']:.3f}",
                     ci(st["ci_coverage@1000w"]), f"{st['coverage@2000w']:.3f}", f"{st['complete@1000w']:.3f}",
                     ci(st["ci_complete@1000w"])])
    write_csv(out, "bang_1_ket_qua_chinh", ["Hệ thống", "Cấu hình", "cov@500w", "cov@1000w", "KTC 95%",
                                            "cov@2000w", "complete@1000w", "KTC 95%"], body)
    parts = ["v3", "v4", "gop", "gop_xu_phat", "gop_khac"]
    body = [[NAMES[s]] + [f"{D.summary(p, CONFIG[s])['coverage@1000w']:.3f}" for p in parts] for s in SYSTEMS]
    write_csv(out, "bang_2_theo_thanh_phan_va_tang", ["Hệ thống", "Test v3 (62)", "v4 (60)", "Gộp (122)",
                                                       "Gộp – xử phạt", "Gộp – khác"], body)
    body = []
    for b in BASELINES:
        for p in parts:
            d = D.diff(p, CONFIG["struckg"], CONFIG[b])
            c = D.diff(p, CONFIG["struckg"], CONFIG[b], "complete@1000w")
            body.append([f"StrucKG − {NAMES[b]}", p, f"{d['diff']:+.3f}", ci(d["ci95"]), d["p_le_0"],
                         f"{c['diff']:+.3f}", ci(c["ci95"])])
    write_csv(out, "bang_3_hieu_so_cap", ["So sánh", "Bộ", "Δ cov@1000w", "KTC 95%", "P(Δ ≤ 0)",
                                          "Δ complete@1000w", "KTC 95%"], body)
    body = []
    for k in ["full", *ABLATIONS]:
        key = f"struckg|point|{k}"
        row = [ABLATIONS.get(k, "Cấu hình đầy đủ"), k]
        row += [f"{D.summary(p, key)['coverage@1000w']:.3f}" for p in ("dev", "v3", "v4", "gop")]
        if k != "full":
            d = D.diff("gop", key, CONFIG["struckg"])
            row += [f"{d['diff']:+.3f}", ci(d["ci95"])]
        else:
            row += ["", ""]
        body.append(row)
    write_csv(out, "bang_4_ablation", ["Biến thể", "Mã", "dev v3", "test v3", "v4", "gộp", "Δ gộp so với đầy đủ",
                                       "KTC 95%"], body)
    return numbers


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=ROOT / "docs/thesis_results/bo_test_gop_122")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    D = Data()
    for f in (fig_main, fig_budget, fig_parts, fig_strata, fig_diffs, fig_ablation, fig_questions):
        f(D, args.output)
    tables(D, args.output)
    print(f"Đã ghi hình và bảng vào {args.output}")


if __name__ == "__main__":
    main()
