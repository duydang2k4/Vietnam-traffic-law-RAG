"""Bảng và hình trên test v3 (62 câu), kèm hồi quy v2 và kiểm chứng nhãn cạnh; sinh lại từ báo cáo đã ghi.

Kết quả chính của luận văn là bộ test gộp 122 câu (``scenario_v4.make_figures``). Script này giữ
bảng/hình của test v3 riêng (thành phần của bộ gộp) và hai bảng không có ở bộ gộp: hồi quy v2 (bảng 5)
và kiểm chứng bộ phân loại cạnh (bảng 6).

    python -m scripts.evaluation.make_thesis_figures [--output docs/thesis_results/ban_goc_20261210/v3_test_62]

Chỉ đọc ``chunking_comparison/comparison_*.json`` và điểm kiểm chứng bộ phân loại cạnh; không
chạy lại truy hồi. Ghi ``tables.md`` (Markdown), mỗi bảng một ``.csv`` và mỗi hình ``.png``
(300 dpi) + ``.svg`` + ``.pdf``.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
EVAL = ROOT / "data/evaluation"  # nhãn cạnh
GOC = ROOT / "data/ban_goc_20261210/evaluation"
CMP = GOC / "chunking_comparison"
FIELD = "question_no_quote"

SYSTEMS = ["naive100w", "strucchunk", "legal_kg", "struckg"]
NAMES = {"naive100w": "Naive 100 từ", "strucchunk": "StrucChunk", "legal_kg": "Legal KG",
         "struckg": "StrucKG (đề xuất)"}
# Bảng màu phân loại (4 ô đầu của bảng tham chiếu), kiểm định theo thứ tự vẽ: CVD ΔE cặp kề ≥ 11.8,
# thị giác thường ≥ 23.8. Bộ cũ (tím #6a4ce2 cho Legal KG) chỉ đạt ΔE 4.9 với StrucKG khi mù màu đỏ-lục.
# Màu đi theo hệ thống, không theo thứ hạng. Vàng/xanh ngọc/cam < 3:1 trên nền trắng nên luôn kèm nhãn số.
COLORS = {"naive100w": "#f2a600", "strucchunk": "#00b894", "legal_kg": "#f47230", "struckg": "#257de0"}
MARKERS = {"naive100w": "s", "strucchunk": "^", "legal_kg": "D", "struckg": "o"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"
TYPES = {"R": "R: dẫn chiếu ngược", "F": "F: dẫn chiếu xuôi", "S": "S: một quy định"}
TYPE_TICKS = {"R": "R\ndẫn chiếu ngược", "F": "F\ndẫn chiếu xuôi", "S": "S\nmột quy định"}
ABLATIONS = {"no_reverse": "Bỏ mở rộng ngược", "no_filter": "Không lọc nhãn cạnh",
             "no_second_hop": "Bỏ bước 2", "no_forward": "Bỏ mở rộng xuôi",
             "with_parent": "Thêm mở rộng cha", "dense_only": "Chỉ dense (bỏ BM25)",
             "no_breadcrumb_embedding": "Nhúng không breadcrumb"}
BUDGETS = (500, 1000, 2000)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "svg.fonttype": "none", "savefig.dpi": 300, "savefig.bbox": "tight",
    # Tái lập từng byte: ID trong SVG không ngẫu nhiên; font TrueType nhúng trong PDF.
    "svg.hashsalt": "vn-traffic-law-rag", "pdf.fonttype": 42,
})
# Bỏ ngày tạo khỏi metadata để chạy lại cho đúng cùng tệp (kiểm tra bằng git diff).
_NO_DATE = {"svg": {"Date": None}, "pdf": {"CreationDate": None, "ModDate": None}, "png": {}}


def load(name: str) -> dict:
    return json.loads((CMP / name).read_text(encoding="utf-8"))


def stats(report: dict, config: str) -> dict:
    return report["summary"][f"{config}|{FIELD}"]


def fmt(x: float | None, digits: int = 3) -> str:
    return "—" if x is None else f"{x:.{digits}f}"


def ci(pair) -> str:
    return f"[{pair[0]:.3f}; {pair[1]:.3f}]"


class Tables:
    def __init__(self, out: Path):
        self.out, self.md = out, []

    def add(self, slug: str, caption: str, header: list[str], rows: list[list], note: str = "") -> None:
        with (self.out / f"{slug}.csv").open("w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows([header, *rows])
        def cell(c) -> str:
            return str(c).replace("|", "\\|")  # tên cấu hình chứa "|"

        def numeric(i: int) -> bool:
            return all(str(r[i]).lstrip("+-[").replace("—", "0")[:1].isdigit() for r in rows)

        self.md += [f"### {caption}", "", "| " + " | ".join(header) + " |",
                    "|" + "|".join("---:" if numeric(i) else "---" for i in range(len(header))) + "|"]
        self.md += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
        self.md += ["", f"*{note}*" if note else "", f"Tệp: `{slug}.csv`", ""]

    def write(self, header: str) -> None:
        (self.out / "tables.md").write_text(header + "\n\n" + "\n".join(self.md), encoding="utf-8")


def type_counts(questions: Path, split: Path, part: str) -> dict[str, int]:
    ids = set(json.loads(split.read_text(encoding="utf-8"))[part])
    counts: dict[str, int] = {}
    for q in json.loads(questions.read_text(encoding="utf-8"))["questions"]:
        if q["id"] in ids:
            counts[q["type"]] = counts.get(q["type"], 0) + 1
    return counts


def save(fig, out: Path, slug: str) -> None:
    """Ghi PNG (300 dpi, xem nhanh), SVG và PDF (vector, chèn vào LaTeX bằng \\includegraphics)."""
    for ext in ("png", "svg", "pdf"):
        fig.savefig(out / f"{slug}.{ext}", metadata=_NO_DATE[ext])
    plt.close(fig)


def bar_labels(ax, bars, values, fmt_str="{:.3f}", pad=0.012):
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + pad, fmt_str.format(v), ha="center", va="bottom",
                fontsize=8.5, color=TEXT)


# --- Hình -------------------------------------------------------------------------------------
def fig_main(test: dict, out: Path, n: int) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
    for ax, metric, title in zip(axes, ("coverage@1000w", "complete@1000w"),
                                 ("Độ phủ bằng chứng (coverage@1000w)", "Đủ mọi đích (complete@1000w)")):
        vals, errs = [], [[], []]
        for s in SYSTEMS:
            st = stats(test, test["systems"][s])
            v, (lo, hi) = st["all"][metric], st["ci95"][metric]
            vals.append(v)
            errs[0].append(v - lo)
            errs[1].append(hi - v)
        x = range(len(SYSTEMS))
        bars = ax.bar(x, vals, width=0.62, color=[COLORS[s] for s in SYSTEMS], edgecolor="white", linewidth=2,
                      yerr=errs, error_kw={"ecolor": TEXT2, "elinewidth": 1, "capsize": 3})
        for b, v, e in zip(bars, vals, errs[1]):
            ax.text(b.get_x() + b.get_width() / 2, v + e + 0.015, f"{v:.3f}", ha="center", va="bottom",
                    fontsize=8.5, color=TEXT)
        ax.set_xticks(list(x), [NAMES[s].replace(" (đề xuất)", "\n(đề xuất)") for s in SYSTEMS], fontsize=8.5)
        ax.set_title(title, fontsize=10, color=TEXT, loc="left")
        ax.set_ylim(0, 1.12)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Trung bình trên câu hỏi")
    fig.text(0.0, -0.04, f"Tập test v3, n = {n} câu; ngân sách 1000 từ; thanh lỗi: khoảng tin cậy 95% "
             "(bootstrap 2000 lần).", fontsize=8, color=TEXT2)
    save(fig, out, "hinh_1_ket_qua_chinh")


def fig_budget(test: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    ends = []
    for s in SYSTEMS:
        st = stats(test, test["systems"][s])["all"]
        ys = [st[f"coverage@{b}w"] for b in BUDGETS]
        ax.plot(BUDGETS, ys, color=COLORS[s], linewidth=2, marker=MARKERS[s], markersize=7,
                markeredgecolor="white", markeredgewidth=1.5, label=NAMES[s])
        ends.append((ys[-1], s))
    # Nhãn trực tiếp ở đầu mút phải, tách nhau tối thiểu 0.035 để không chồng.
    placed = []
    for y, s in sorted(ends):
        y_lab = max([y] + [p + 0.035 for p in placed])
        placed.append(y_lab)
        ax.text(BUDGETS[-1] * 1.06, y_lab, f"{NAMES[s]}  {y:.3f}", va="center", fontsize=8.5, color=TEXT)
    ax.set_xscale("log")
    ax.set_xticks(BUDGETS, [f"{b}" for b in BUDGETS])
    ax.minorticks_off()
    ax.set_xlim(420, 2400)
    ax.set_ylim(0.4, 1.02)
    ax.set_xlabel("Ngân sách ngữ cảnh (từ)")
    ax.set_ylabel("coverage")
    ax.set_title("Độ phủ theo ngân sách ngữ cảnh, tập test v3", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_2_theo_ngan_sach")


def fig_types(test: dict, out: Path, counts: dict[str, int]) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6), sharey=True)
    width = 0.2
    for ax, metric, title in zip(axes, ("coverage@1000w", "complete@1000w"), ("coverage@1000w", "complete@1000w")):
        for i, s in enumerate(SYSTEMS):
            st = stats(test, test["systems"][s])
            vals = [st[f"type_{t}"][metric] for t in TYPES]
            xs = [j + (i - 1.5) * width for j in range(len(TYPES))]
            bars = ax.bar(xs, vals, width=width, color=COLORS[s], edgecolor="white", linewidth=1.5,
                          label=NAMES[s])
            for b, v in zip(bars, vals):
                ax.text(b.get_x() + b.get_width() / 2, v + 0.01, f"{v:.2f}", ha="center", va="bottom",
                        fontsize=6.8, color=TEXT, rotation=90)
        ax.set_xticks(range(len(TYPES)), [f"{TYPE_TICKS[t]}\n(n = {counts.get(t, 0)})" for t in TYPES], fontsize=8.5)
        ax.set_title(title, fontsize=10, color=TEXT, loc="left")
        ax.set_ylim(0, 1.18)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Trung bình trên câu hỏi")
    axes[1].legend(loc="upper center", bbox_to_anchor=(-0.05, -0.2), ncol=4, fontsize=8.5, frameon=False)
    save(fig, out, "hinh_3_theo_loai_cau")


def fig_ablation(dev: dict, test: dict, out: Path) -> None:
    keys = list(ABLATIONS)
    def delta(report, k, metric="coverage@1000w"):
        full = stats(report, "struckg|point|full")["all"][metric]
        return stats(report, f"struckg|point|{k}")["all"][metric] - full
    fig, ax = plt.subplots(figsize=(7.8, 4.1))
    ys = range(len(keys))[::-1]
    for y, k in zip(ys, keys):
        d, t = delta(dev, k), delta(test, k)
        ax.plot([d, t], [y, y], color=GRID, linewidth=2, zorder=1)
    # dev: ô vuông rỗng, lớn hơn, để không bị điểm test che khi hai giá trị trùng nhau.
    ax.scatter([delta(dev, k) for k in keys], list(ys), s=110, facecolor="white", edgecolor=TEXT2,
               linewidth=2, marker="s", zorder=2, label="dev v3 (n = 30)")
    ax.scatter([delta(test, k) for k in keys], list(ys), s=55, color=COLORS["struckg"], marker="o", edgecolor="white",
               linewidth=1.2, zorder=3, label="test v3 (n = 62)")

    def sig(v: float) -> str:
        return f"{v:+.3f}" if abs(v) >= 5e-4 else "0.000"

    for y, k in zip(ys, keys):
        d, t = delta(dev, k), delta(test, k)
        ax.text(max(t, d, 0) + 0.012, y, f"dev {sig(d)} · test {sig(t)}", va="center", fontsize=8, color=TEXT)
    ax.axvline(0, color=TEXT2, linewidth=1)
    ax.set_yticks(list(ys), [ABLATIONS[k] for k in keys])
    ax.set_xlabel("Chênh lệch coverage@1000w so với cấu hình đầy đủ")
    ax.set_xlim(-0.24, 0.16)
    ax.grid(axis="y", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.16), ncol=2, fontsize=8.5, frameon=False)
    ax.set_title("Ablation StrucKG: dev và test v3", fontsize=10, color=TEXT, loc="left")
    save(fig, out, "hinh_4_ablation")


# --- Bảng -------------------------------------------------------------------------------------
def tables(tb: Tables, dev3: dict, test3: dict, test2: dict, counts: dict[str, int]) -> None:
    n3 = test3["question_count"]
    rows = []
    for s in SYSTEMS:
        st = stats(test3, test3["systems"][s])
        a, c = st["all"], st["ci95"]
        rows.append([NAMES[s], f"`{test3['systems'][s]}`", fmt(a["coverage@500w"]), fmt(a["coverage@1000w"]),
                     ci(c["coverage@1000w"]), fmt(a["coverage@2000w"]), fmt(a["complete@1000w"]),
                     ci(c["complete@1000w"])])
    tb.add("bang_1_ket_qua_chinh", f"Bảng 1. Kết quả chính trên tập test v3 (n = {n3})",
           ["Hệ thống", "Cấu hình", "cov@500w", "cov@1000w", "KTC 95%", "cov@2000w", "complete@1000w", "KTC 95%"],
           rows, "Cấu hình Legal KG được chọn trên dev; KTC: khoảng tin cậy bootstrap 2000 lần, seed 20261207.")

    rows = []
    for s in SYSTEMS:
        st = stats(test3, test3["systems"][s])
        rows.append([NAMES[s]] + [f"{st[f'type_{t}']['coverage@1000w']:.3f} / {st[f'type_{t}']['complete@1000w']:.3f}"
                                  for t in TYPES])
    tb.add("bang_2_theo_loai_cau", "Bảng 2. Kết quả theo loại câu hỏi trên test v3 (coverage@1000w / complete@1000w)",
           ["Hệ thống"] + [f"{TYPES[t]} (n = {counts.get(t, 0)})" for t in TYPES], rows)

    rows = []
    for other in ("naive100w", "strucchunk", "legal_kg"):
        key = next(k for k in test3["comparisons"] if {*k.split(" - ")} == {other, "struckg"})
        sign = -1 if key.startswith("struckg") else 1  # luôn báo StrucKG − hệ thống khác
        r = []
        for metric in ("coverage@1000w", "complete@1000w"):
            d = test3["comparisons"][key][metric]
            lo, hi = sorted((-sign * d["ci95"][0], -sign * d["ci95"][1]))
            r += [f"{-sign * d['diff']:+.3f}", f"[{lo:+.3f}; {hi:+.3f}]"]
        rows.append([f"StrucKG − {NAMES[other]}"] + r)
    tb.add("bang_3_hieu_so_cap", "Bảng 3. Hiệu số ghép cặp trên test v3",
           ["So sánh", "Δ coverage@1000w", "KTC 95%", "Δ complete@1000w", "KTC 95%"], rows,
           "Bootstrap ghép cặp trên cùng tập câu hỏi; KTC không chứa 0 nghĩa là khác biệt có ý nghĩa ở mức 5%.")

    rows = []
    for k in ["full", *ABLATIONS]:
        name = "Cấu hình đầy đủ" if k == "full" else ABLATIONS[k]
        d = stats(dev3, f"struckg|point|{k}")["all"]
        t = stats(test3, f"struckg|point|{k}")["all"]
        rows.append([name, f"`{k}`", fmt(d["coverage@1000w"]), fmt(t["coverage@1000w"]),
                     fmt(d["complete@1000w"]), fmt(t["complete@1000w"])])
    tb.add("bang_4_ablation", "Bảng 4. Ablation StrucKG trên dev v3 (n = 30) và test v3 (n = 62)",
           ["Biến thể", "Mã", "cov@1000w dev", "cov@1000w test", "complete@1000w dev", "complete@1000w test"], rows,
           "Mọi biến thể dùng cùng corpus cấp point và ngân sách 1000 từ.")

    rows = []
    for s in SYSTEMS:
        st = stats(test2, test2["systems"][s])
        rows.append([NAMES[s], f"`{test2['systems'][s]}`", fmt(st["all"]["coverage@1000w"]),
                     ci(st["ci95"]["coverage@1000w"]), fmt(st["all"]["complete@1000w"])])
    key = next(k for k in test2["comparisons"] if {*k.split(" - ")} == {"legal_kg", "struckg"})
    d = test2["comparisons"][key]["coverage@1000w"]
    tb.add("bang_5_hoi_quy_v2", f"Bảng 5. Kiểm tra hồi quy trên test v2 (n = {test2['question_count']})",
           ["Hệ thống", "Cấu hình", "cov@1000w", "KTC 95%", "complete@1000w"], rows,
           f"Hiệu số {key} về coverage@1000w: {d['diff']:+.3f}, KTC 95% [{d['ci95'][0]:+.3f}; {d['ci95'][1]:+.3f}] "
           "(không có ý nghĩa thống kê). Nhãn v2 sinh tự động từ chính resolver dẫn chiếu.")

    scores = [("Mẫu 1", "v1", "edge_labels/score_classifier_v1.json", "độc lập"),
              ("Mẫu 1", "v2", "edge_labels/score_classifier_v2.json", "lạc quan: luật sửa sau khi đọc mẫu 1"),
              ("Mẫu 1", "v3", "edge_labels/score_classifier_v3.json",
               "lạc quan; E005, E011 được gán theo hướng dẫn cũ (exception hẹp)"),
              ("Mẫu 2", "v2", "edge_labels_v2/score.json", "độc lập"),
              ("Mẫu 2", "v3", "edge_labels_v2/score_classifier_v3.json", "lạc quan: luật sửa sau khi đọc mẫu 2")]
    rows = []
    for sample, version, path, note in scores:
        p = EVAL / path
        if not p.is_file():
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        f = r["follow_decision"]
        rows.append([sample, version, r["labelled"], fmt(r["accuracy"]), fmt(f["accuracy"]),
                     f["followed_but_should_not"], f["skipped_but_should_follow"], note])
    tb.add("bang_6_kiem_chung_nhan_canh", "Bảng 6. Kiểm chứng bộ phân loại cạnh so với nhãn người gán",
           ["Mẫu", "Bộ phân loại", "Số cạnh", "Đúng nhãn", "Đúng quyết định", "Đi theo nhầm", "Bỏ nhầm", "Ghi chú"],
           rows, "Mẫu phân tầng theo nhãn dự đoán; số cạnh mẫu 1 giảm từ 104 xuống 88 vì các cạnh trỏ tới phụ lục, chương bị loại từ v2. Bộ dùng cho test là v3.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=ROOT / "docs/thesis_results/ban_goc_20261210/v3_test_62")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    dev3, test3, test2 = load("comparison_v3_dev.json"), load("comparison_v3_test.json"), load("comparison_test.json")
    counts = type_counts(GOC / "reference_questions_v3.json", GOC / "split_v3.json", "test")

    fig_main(test3, args.output, test3["question_count"])
    fig_budget(test3, args.output)
    fig_types(test3, args.output, counts)
    fig_ablation(dev3, test3, args.output)

    tb = Tables(args.output)
    tables(tb, dev3, test3, test2, counts)
    tb.write("# Bảng kết quả chương thực nghiệm\n\nSinh tự động bởi `scripts/evaluation/make_thesis_figures.py`; "
             f"mô hình nhúng {test3['model']} (revision {test3['revision'][:10]}…).")
    print(f"Đã ghi bảng và hình vào {args.output}")


if __name__ == "__main__":
    main()
