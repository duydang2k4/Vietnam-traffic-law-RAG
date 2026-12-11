"""Sơ đồ kiến trúc của bốn hệ thống truy hồi trong đồ án (Naive 100 từ, StrucChunk, Legal KG, StrucKG).

Sơ đồ khối vẽ bằng matplotlib theo đúng cấu hình đã chạy đánh giá:

* Naive 100 từ   ``legal_kg|naive100w|dense|base``
* StrucChunk     ``strucchunk|article|hybrid|plain``
* Legal KG       ``legal_kg|point|dense|combined``
* StrucKG        ``struckg|point|full`` (``scripts/struckg/method.py``, ``MAIN``)

    python -m scripts.evaluation.make_architecture_diagrams [--output docs/so_do_kien_truc]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

from .make_thesis_figures import COLORS, GRID, TEXT, TEXT2, plt, save

NEUTRAL = "#f4f4f4"
TITLE_SIZE, BODY_SIZE = 9.2, 8.0


def tint(hex_color: str, alpha: float) -> tuple:
    """Màu nhạt trên nền trắng (đặc, để mũi tên không xuyên qua)."""
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(1 - alpha * (1 - c) for c in rgb)


def canvas(width: float, height: float):
    fig, ax = plt.subplots(figsize=(width * 0.62, height * 0.62))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title, body="", color=None, dashed=False):
    """Khối có tiêu đề đậm và nội dung; ``color`` = màu hệ thống cho bước đặc trưng, None = bước chung."""
    edge = color or TEXT2
    face = tint(color, 0.13) if color else NEUTRAL
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", linewidth=1.6 if color else 1,
                                edgecolor=edge, facecolor=face, linestyle=(0, (4, 3)) if dashed else "-", zorder=2))
    if body:
        ax.text(x + w / 2, y + h - 0.2, title, ha="center", va="top", fontsize=TITLE_SIZE, fontweight="bold",
                color=TEXT, zorder=3)
        ax.text(x + w / 2, y + h - 0.62, body, ha="center", va="top", fontsize=BODY_SIZE, color=TEXT,
                linespacing=1.35, zorder=3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=TITLE_SIZE, fontweight="bold",
                color=TEXT, zorder=3)
    return (x, y, w, h)


def arrow(ax, start, end, color=TEXT2, style="-", label=None, rad=0.0, width=1.2, label_offset=(0, 0.14)):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=11, color=color, linewidth=width,
                                 linestyle=style, connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0, zorder=1))
    if label:
        ax.text((start[0] + end[0]) / 2 + label_offset[0], (start[1] + end[1]) / 2 + label_offset[1], label,
                ha="center", va="bottom", fontsize=7.6, color=TEXT2, zorder=3)


def right(b):
    return (b[0] + b[2], b[1] + b[3] / 2)


def left(b):
    return (b[0], b[1] + b[3] / 2)


def top(b, dx=0.0):
    return (b[0] + b[2] / 2 + dx, b[1] + b[3])


def bottom(b, dx=0.0):
    return (b[0] + b[2] / 2 + dx, b[1])


def lane(ax, x, y, w, h, label):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="none", edgecolor=GRID, linewidth=1, linestyle=(0, (2, 2)),
                           zorder=0))
    ax.text(x + 0.12, y + h - 0.1, label, ha="left", va="top", fontsize=8, color=TEXT2, style="italic")


def title(ax, x, y, text, sub=None):
    ax.text(x, y, text, ha="left", va="bottom", fontsize=11, fontweight="bold", color=TEXT)
    if sub:
        ax.text(x, y - 0.12, sub, ha="left", va="top", fontsize=8.3, color=TEXT2)


# --- Sơ đồ 0: tiền xử lý chung -----------------------------------------------------------------
def shared_preprocessing(out: Path) -> None:
    fig, ax = canvas(17.6, 10.2)
    ax.set_ylim(0.7, 10.2)
    title(ax, 0.2, 9.75, "Tiền xử lý ngoại tuyến dùng chung cho bốn hệ thống",
          "Một lần trích xuất cấu trúc; mỗi hệ thống dựng chỉ mục riêng từ cùng document.json")
    src = box(ax, 0.3, 6.0, 4.0, 2.4, "Văn bản luật (.docx)",
              "Luật 35, 36/2024\nNĐ 151, 168/2024; NĐ 94/2026\nTT 38/2024, TT 65/2024\n(+ phụ lục)")
    ext = box(ax, 5.0, 6.0, 4.0, 2.4, "legal_extractor",
              "Đọc cây Phần/Chương/Mục/\nĐiều/Khoản/Điểm\nPhân giải dẫn chiếu: luật,\nGemini cho ca mơ hồ")
    doc = box(ax, 9.7, 6.0, 3.8, 2.4, "document.json",
              "Khối văn bản (block)\n+ cây cấu trúc\n+ dẫn chiếu nguồn → đích\n(data/extracted)")
    arrow(ax, right(src), left(ext))
    arrow(ax, right(ext), left(doc))
    enc = box(ax, 14.2, 6.0, 3.1, 2.4, "Bộ mã hóa chung",
              "Dense: BGE-M3\n(rev 5617a9f6), FAISS\nBM25: bm25s; dùng cho\nchỉ mục mọi hệ thống")

    w, y, h, gap = 3.95, 1.6, 2.6, 0.35
    xs = [0.3 + i * (w + gap) for i in range(4)]
    units = [
        ("Chunk 100 từ", "Cửa sổ ~100 từ liên tiếp\ncắt giữa các câu,\nkhông theo Điều/Khoản\n(legal_kg naive100w)",
         "naive100w"),
        ("StructureChunker", "Chunk theo Điều; Điều dài\ntách theo độ dài (512 token)\n+ breadcrumb\n+ ≤ 3 trích đoạn dẫn chiếu",
         "strucchunk"),
        ("Đồ thị Legal KG", "Nút điều/khoản/điểm/câu\ncạnh has_* (cấu trúc)\ncạnh cites_* (dẫn chiếu)\nđơn vị truy hồi: điểm",
         "legal_kg"),
        ("Chỉ mục dẫn chiếu ngược", "Đọc ngược references\ngán 1 trong 8 nhãn cạnh\nbằng luật (edges.py)\n(dùng kèm đồ thị Legal KG)",
         "struckg"),
    ]
    used_by = ["→ Naive 100 từ", "→ StrucChunk", "→ Legal KG, StrucKG", "→ StrucKG"]
    boxes = []
    for x, (t, body, key), who in zip(xs, units, used_by):
        b = box(ax, x, y, w, h, t, body, color=COLORS[key])
        ax.text(x + w / 2, y - 0.15, who, ha="center", va="top", fontsize=8.3, color=TEXT, fontweight="bold")
        boxes.append(b)
    hub = (doc[0] + doc[2] / 2, doc[1])
    for b in boxes:
        arrow(ax, hub, top(b), rad=0.0)
    save(fig, out, "so_do_0_tien_xu_ly_chung")


# --- Sơ đồ 1-4: từng hệ thống ------------------------------------------------------------------
W, H = 17.6, 8.2


def pipeline(out: Path, slug: str, key: str, heading: str, sub: str, offline: list, online: list,
             link_from: int = -1, extra=None) -> None:
    """offline: khối hàng trên (dựng chỉ mục); online: khối hàng dưới (khi có câu hỏi).
    Mỗi khối: (tiêu đề, nội dung, đặc trưng?, nét đứt?)."""
    fig, ax = canvas(W, H)
    title(ax, 0.2, 7.85, heading, sub)
    lane(ax, 0.15, 4.15, W - 0.3, 3.0, "Ngoại tuyến: dựng chỉ mục")
    lane(ax, 0.15, 0.3, W - 0.3, 3.6, "Trực tuyến: mỗi câu hỏi")
    color = COLORS[key]

    def row(items, y, h, x0=0.4, gap=0.45, width=None):
        n = len(items)
        w = width or (W - 2 * x0 - (n - 1) * gap) / n
        bs = []
        for i, (t, body, special, dashed) in enumerate(items):
            bs.append(box(ax, x0 + i * (w + gap), y, w, h, t, body, color=color if special else None, dashed=dashed))
        for a, b in zip(bs, bs[1:]):
            arrow(ax, right(a), left(b))
        return bs

    top_row = row(offline, 4.45, 2.2, x0=0.4, gap=0.6, width=5.0)
    bottom_row = row(online, 0.75, 2.45)
    # chỉ mục -> truy hồi
    arrow(ax, bottom(top_row[link_from]), top(bottom_row[1], dx=0.5), rad=0.0)
    if extra:
        extra(ax, top_row, bottom_row)
    save(fig, out, slug)


ASSEMBLE = ("Ghép ngữ cảnh", "Theo thứ hạng tới hết\nngân sách 1000 từ;\nđơn vị không vừa thì\nbỏ qua, xét đơn vị sau", False, False)
LLM = ("Ngữ cảnh → LLM", "Đánh giá truy hồi đo\ncoverage@1000w trên\nđoạn ngữ cảnh này", False, False)
QUESTION = ("Câu hỏi", "Câu hỏi tình huống\ntiếng Việt", False, False)


def naive(out: Path) -> None:
    pipeline(out, "so_do_1_naive_100_tu", "naive100w", "Naive 100 từ: baseline tham chiếu",
             "legal_kg|naive100w|dense|base. Bỏ qua cấu trúc văn bản; không mở rộng.",
             [("document.json", "Khối văn bản theo\nthứ tự trong văn bản", False, False),
              ("Chunk 100 từ", "Cửa sổ ~100 từ liên tiếp,\ncắt giữa các câu;\nmột chunk có thể nối\nhai Điều", True, False),
              ("Chỉ mục dense", "BGE-M3 nhúng văn bản\nchunk → FAISS", False, False)],
             [QUESTION,
              ("Truy hồi dense", "Cosine câu hỏi ↔ chunk\nlấy 30 chunk đầu", False, False),
              ("Không mở rộng", "Chỉ dùng chunk\nđược truy hồi", False, True),
              ASSEMBLE, LLM])


def strucchunk(out: Path) -> None:
    pipeline(out, "so_do_2_strucchunk", "strucchunk", "StrucChunk: chunk theo cấu trúc + truy hồi hybrid",
             "strucchunk|article|hybrid|plain. Dẫn chiếu được đưa sẵn vào chunk dưới dạng trích đoạn.",
             [("document.json", "Cây Điều/Khoản/Điểm\n+ dẫn chiếu đã phân giải", False, False),
              ("Chunk theo Điều", "[breadcrumb: văn bản > chương\n> Điều N: tiêu đề]\n+ nội dung Điều\n"
               "+ ≤ 3 trích đoạn đích, 200 ký tự", True, False),
              ("Chỉ mục kép", "BM25 (bm25s)\n+ dense BGE-M3 → FAISS\ntrên toàn văn chunk", False, False)],
             [QUESTION,
              ("Truy hồi hybrid", "BM25 và dense mỗi bên\n2 × top-k ứng viên,\nhợp nhất RRF (k = 60)\nlấy 30 chunk", True,
               False),
              ("Không mở rộng", "Trích đoạn dẫn chiếu\nđã nằm trong chunk;\nkhông nạp đích đầy đủ", False, True),
              ASSEMBLE, LLM])


def legal_kg(out: Path) -> None:
    pipeline(out, "so_do_3_legal_kg", "legal_kg", "Legal KG: đồ thị tri thức pháp lý + mở rộng một bước",
             "legal_kg|point|dense|combined. Truy hồi đơn vị nhỏ, rồi nạp cha và đích được dẫn chiếu.",
             [("document.json", "Cây Điều/Khoản/Điểm\n+ dẫn chiếu đã phân giải", False, False),
              ("Đồ thị Legal KG", "Nút: điều/khoản/điểm/câu\nCạnh has_* và cites_*\nĐơn vị: điểm (khoản\n"
               "không có điểm) + câu dẫn", True, False),
              ("Chỉ mục dense", "BGE-M3 nhúng văn bản\nđơn vị → FAISS", False, False)],
             [QUESTION,
              ("Truy hồi dense", "Cosine câu hỏi ↔ đơn vị\nlấy 30 đơn vị", False, False),
              ("Mở rộng 1 bước", "combined = cha (khoản/\nđiều chứa đơn vị)\n+ đích của cạnh cites_*\n(chiều xuôi)",
               True, False),
              ASSEMBLE, LLM])


def struckg(out: Path) -> None:
    def extra(ax, top_row, bottom_row):
        # chỉ mục dẫn chiếu ngược cấp cho bước mở rộng
        rev = top_row[3]
        arrow(ax, bottom(rev, dx=0.3), top(bottom_row[2], dx=0.2), color=COLORS["struckg"])

    fig_offline = [
        ("Đồ thị Legal KG", "Dùng lại corpus điểm\ncủa Legal KG (cùng\nvăn bản đơn vị)", False, False),
        ("Nhúng có breadcrumb", "[văn bản > chương > Điều N\n> khoản > điểm] + văn bản\nđơn vị → BGE-M3 → FAISS",
         True, False),
        ("BM25", "bm25s trên văn bản đơn vị\n(không breadcrumb)", False, False),
        ("Chỉ mục ngược", "đích → nguồn dẫn chiếu,\nmỗi cạnh 1 trong 8 nhãn\n(luật, edges.py)", True, False),
    ]
    # Hàng trên có 4 khối: vẽ riêng để rộng đều
    fig, ax = canvas(W, H)
    title(ax, 0.2, 7.85, "StrucKG (đề xuất): truy hồi điểm + mở rộng dẫn chiếu hai chiều có lọc nhãn",
          "struckg|point|full. Khác Legal KG ở ba chỗ: nhúng có breadcrumb, truy hồi hybrid, và mở rộng ngược.")
    lane(ax, 0.15, 4.15, W - 0.3, 3.0, "Ngoại tuyến: dựng chỉ mục")
    lane(ax, 0.15, 0.3, W - 0.3, 3.6, "Trực tuyến: mỗi câu hỏi")
    color = COLORS["struckg"]
    w4, g4 = 3.95, 0.4
    tops = [box(ax, 0.4 + i * (w4 + g4), 4.45, w4, 2.2, t, b, color=color if s else None)
            for i, (t, b, s, _) in enumerate(fig_offline)]
    arrow(ax, right(tops[0]), left(tops[1]))
    arrow(ax, (tops[0][0] + tops[0][2] * 0.5 + 1.1, tops[0][1] + tops[0][3]),
          (tops[2][0] + tops[2][2] * 0.5, tops[2][1] + tops[2][3]), rad=-0.07)
    online = [QUESTION,
              ("Truy hồi hybrid", "BM25 + dense\n(nhúng breadcrumb),\nmỗi bên 2 × top-k,\nRRF (k = 60), lấy 30", True,
               False),
              ("Mở rộng hai chiều", "1. Ngược, lọc nhãn\n2. Từ aggravation đi\nthêm 1 bước\n"
               "3. Xuôi: đích cites_*\n(cha: tắt)", True, False),
              ASSEMBLE, LLM]
    n, x0, gap = len(online), 0.4, 0.45
    w = (W - 2 * x0 - (n - 1) * gap) / n
    bots = [box(ax, x0 + i * (w + gap), 0.75, w, 2.6, t, b, color=color if s else None, dashed=d)
            for i, (t, b, s, d) in enumerate(online)]
    for a, b in zip(bots, bots[1:]):
        arrow(ax, right(a), left(b))
    arrow(ax, bottom(tops[1]), top(bots[1], dx=-0.35))
    arrow(ax, bottom(tops[2]), top(bots[1], dx=0.55))
    arrow(ax, bottom(tops[3]), top(bots[2], dx=0.5), color=color)
    save(fig, out, "so_do_4_struckg")


# --- Sơ đồ 5: chi tiết mở rộng ngược của StrucKG ------------------------------------------------
def reverse_detail(out: Path) -> None:
    fig, ax = canvas(17.6, 9.6)
    color = COLORS["struckg"]
    title(ax, 0.2, 9.2, "StrucKG: mở rộng ngược theo nhãn cạnh (sơ đồ minh họa)",
          "Từ đơn vị được truy hồi, đi ngược các dẫn chiếu trỏ tới nó (hoặc tới khoản chứa nó); nhãn cạnh quyết "
          "định có nạp nguồn hay không.")
    hit = box(ax, 6.6, 4.0, 4.4, 1.7, "Đơn vị được truy hồi",
              "Điểm mô tả hành vi vi phạm\n(vd. NĐ 168, Điều X khoản k điểm a)", color=color)
    cx, cy = hit[0] + hit[2] / 2, hit[1] + hit[3] / 2

    follow = [  # (x, y, nhãn, mô tả)
        (0.3, 6.6, "consequence", "Khoản \"Ngoài việc bị phạt tiền…\ncòn bị tước GPLX / buộc…\""),
        (4.6, 6.6, "preventive", "Điều \"Tạm giữ phương tiện…\"\n/ \"Để ngăn chặn ngay…\""),
        (8.9, 6.6, "other", "Dẫn chiếu còn lại\n(không khớp luật nào)"),
        (13.2, 6.6, "aggravation", "Khoản phạt tiền có\n\"gây tai nạn\" / \"tái phạm\""),
    ]
    cond = [(0.3, 1.0, "competence", "Thẩm quyền xử phạt\nchỉ khi câu hỏi hỏi thẩm quyền"),
            (4.6, 1.0, "owner", "\"Giao phương tiện hoặc để cho…\"\nchỉ khi câu hỏi nói về chủ xe")]
    never = [(8.9, 1.0, "procedure", "Thủ tục / nguyên tắc\nxử phạt"),
             (13.2, 1.0, "exception", "\"trừ…\" / \"không áp dụng\nđối với…\" (loại trừ)")]
    bw, bh = 4.0, 1.75
    nodes = {}
    for x, y, label, body in follow:
        b = box(ax, x, y, bw, bh, label, body, color=color)
        nodes[label] = b
        arrow(ax, top(hit, dx=(x + bw / 2 - cx) * 0.18), bottom(b), color=color, width=1.6)
    for x, y, label, body in cond:
        b = box(ax, x, y, bw, bh, label, body, color=color, dashed=True)
        arrow(ax, bottom(hit, dx=(x + bw / 2 - cx) * 0.18), top(b), color=color, style=(0, (4, 3)), width=1.4)
    for x, y, label, body in never:
        b = box(ax, x, y, bw, bh, label, body, dashed=True)
        end = top(b)
        start = bottom(hit, dx=(x + bw / 2 - cx) * 0.18)
        ax.plot([start[0], end[0]], [start[1], end[1]], color=GRID, linewidth=1.4, linestyle=":", zorder=1)
        mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
        ax.text(mx, my, "✕", ha="center", va="center", fontsize=11, color=TEXT2, zorder=3,
                bbox=dict(boxstyle="circle,pad=0.12", facecolor="white", edgecolor="none"))
    # bước 2 từ aggravation
    agg = nodes["aggravation"]
    hop = box(ax, 13.2, 4.0, 4.0, 1.7, "Bước 2", "consequence / preventive\ncủa khoản tăng nặng", color=color)
    arrow(ax, (agg[0] + agg[2] * 0.8, agg[1]), top(hop, dx=agg[2] * 0.3), color=color, width=1.6)
    # chú giải
    lx, ly = 0.4, 4.85
    ax.plot([lx, lx + 0.8], [ly + 0.55, ly + 0.55], color=color, linewidth=1.6)
    ax.text(lx + 1.0, ly + 0.55, "luôn đi theo", va="center", fontsize=8, color=TEXT)
    ax.plot([lx, lx + 0.8], [ly, ly], color=color, linewidth=1.4, linestyle=(0, (4, 3)))
    ax.text(lx + 1.0, ly, "theo điều kiện câu hỏi", va="center", fontsize=8, color=TEXT)
    ax.plot([lx, lx + 0.8], [ly - 0.55, ly - 0.55], color=TEXT2, linewidth=1.4, linestyle=":")
    ax.text(lx + 1.0, ly - 0.55, "không đi theo", va="center", fontsize=8, color=TEXT)
    ax.text(0.2, 0.45, "Mũi tên vẽ theo chiều mở rộng (từ đích tới nguồn dẫn chiếu). Sau mở rộng ngược là mở rộng "
            "xuôi (đích của cites_*), như Legal KG.", fontsize=7.8, color=TEXT2)
    save(fig, out, "so_do_5_struckg_mo_rong_nguoc")


# --- Sơ đồ 6: so sánh bốn hệ thống ---------------------------------------------------------------
def comparison(out: Path) -> None:
    cols = ["Đơn vị truy hồi", "Văn bản nhúng", "Truy hồi", "Mở rộng sau truy hồi", "Ghép ngữ cảnh"]
    rows = [
        ("Naive 100 từ", "naive100w",
         ["Cửa sổ ~100 từ", "Văn bản chunk", "Dense", "Không", "Ngân sách\n1000 từ"]),
        ("StrucChunk", "strucchunk",
         ["Điều (+ trích đoạn\ndẫn chiếu)", "Breadcrumb\n+ văn bản Điều", "Hybrid\nBM25 + dense, RRF", "Không",
          "Ngân sách\n1000 từ"]),
        ("Legal KG", "legal_kg",
         ["Điểm / khoản", "Văn bản đơn vị", "Dense", "Xuôi (cites)\n+ cha", "Ngân sách\n1000 từ"]),
        ("StrucKG", "struckg",
         ["Điểm / khoản", "Breadcrumb\n+ văn bản đơn vị", "Hybrid\nBM25 + dense, RRF",
          "Ngược (lọc nhãn)\n+ bước 2 + xuôi", "Ngân sách\n1000 từ"]),
    ]
    width, height = 17.6, 7.6
    fig, ax = canvas(width, height)
    title(ax, 0.2, 7.2, "So sánh bốn kiến trúc theo từng bước của pipeline",
          "Ô có màu: khác Naive 100 từ ở bước đó; ô xám: giống Naive 100 từ.")
    label_w, cw, ch, g = 2.9, 2.75, 1.15, 0.12
    y0 = 5.6
    for j, c in enumerate(cols):
        ax.text(label_w + 0.3 + j * (cw + g) + cw / 2, y0 + 0.2, c, ha="center", va="bottom", fontsize=8.8,
                fontweight="bold", color=TEXT)
    base = rows[0][2]
    for i, (name, key, cells) in enumerate(rows):
        y = y0 - (i + 1) * (ch + g)
        ax.add_patch(Rectangle((0.2, y), 0.14, ch, facecolor=COLORS[key], edgecolor="none"))
        ax.text(0.45, y + ch / 2, name, ha="left", va="center", fontsize=9.2, fontweight="bold", color=TEXT)
        for j, cell in enumerate(cells):
            differs = i > 0 and cell != base[j]
            x = label_w + 0.3 + j * (cw + g)
            ax.add_patch(FancyBboxPatch((x, y), cw, ch, boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor=tint(COLORS[key], 0.16) if differs else NEUTRAL,
                                        edgecolor=COLORS[key] if differs else GRID, linewidth=1.2 if differs else 0.8))
            ax.text(x + cw / 2, y + ch / 2, cell, ha="center", va="center", fontsize=8.2, color=TEXT, linespacing=1.3)
    save(fig, out, "so_do_6_so_sanh_bon_kien_truc")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=Path("docs/so_do_kien_truc"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for draw in (shared_preprocessing, naive, strucchunk, legal_kg, struckg, reverse_detail, comparison):
        draw(args.output)
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Đã ghi sơ đồ vào {args.output}")


if __name__ == "__main__":
    main()
