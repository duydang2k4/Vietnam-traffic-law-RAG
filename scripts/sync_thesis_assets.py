"""Đồng bộ sơ đồ, hình và bảng kết quả từ ``docs/`` sang thư mục luận văn ``thesis/``.

``thesis/`` phải tự chứa đủ mọi tệp (để biên dịch được cả trên Overleaf), nên các tệp được sao chép
chứ không ``\\input{../docs/...}``. Nguồn gốc duy nhất vẫn là ``docs/``; không sửa tay bản trong
``thesis/`` (sửa nguồn rồi chạy lại script này).

* ``docs/so_do_kien_truc/latex/*.tex``      -> ``thesis/Hinh_ve/kien_truc/`` (sơ đồ TikZ)
* ``docs/thesis_results/bo_test_200/hinh_*.pdf`` -> ``thesis/Hinh_ve/ket_qua/`` (hình vector)
* ``docs/thesis_results/bo_test_200/bang_*.csv`` và bảng kiểm chứng nhãn cạnh
  -> ``thesis/Bang/ket_qua/*.tex`` (chỉ môi trường ``tabular`` kiểu booktabs; caption/label viết
  trong chương)

Tệp đích đã bị sửa tay kể từ lần đồng bộ trước (so với mã băm lưu trong
``thesis/.dong_bo.json``) thì bị bỏ qua kèm cảnh báo, trừ khi có ``--force``.

    python -m scripts.sync_thesis_assets            # đồng bộ
    python -m scripts.sync_thesis_assets --check    # chỉ kiểm tra, mã thoát 1 nếu thesis/ lỗi thời
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
THESIS = ROOT / "thesis"
MANIFEST = THESIS / ".dong_bo.json"
# Kết quả chính của luận văn: bộ test 200 câu (78 câu mới là kết quả kiểm chứng, 122 câu là hậu kiểm;
# scenario_v5/preregistration.md). Bộ 122 câu vẫn có báo cáo riêng ở docs/thesis_results/bo_test_122.
RESULTS = DOCS / "thesis_results/bo_test_200"

GENERATED = "% Tệp sinh tự động từ {src} bởi `python -m scripts.sync_thesis_assets`. Không sửa tay.\n"

# Ký tự Unicode mà pdfLaTeX + gói vietnam không có sẵn trong chế độ văn bản.
UNICODE_TEX = {"Δ": r"$\Delta$", "≤": r"$\le$", "≥": r"$\ge$", "−": r"$-$", "×": r"$\times$",
               "→": r"$\rightarrow$", "…": r"\ldots{}", "–": "--", "—": "---", " ": "~"}
TEX_SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
               "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "|": r"\textbar{}"}
NUMERIC = re.compile(r"^[+\-−]?(\d|\[)|^$")
CODE = re.compile(r"^[a-z0-9_]+(\|[a-z0-9_]+)*$")


def tex_escape(text: str) -> str:
    return "".join(UNICODE_TEX.get(c) or TEX_SPECIAL.get(c) or c for c in text)


def tex_cell(text: str) -> str:
    text = text.strip()
    if CODE.match(text) and ("_" in text or "|" in text):
        return r"\texttt{" + tex_escape(text) + "}"
    if re.match(r"^-\d", text):  # dấu trừ đúng kiểu chữ
        return r"$-$" + text[1:]
    if text.startswith("["):  # tránh bị đọc thành \\[...] sau ngắt dòng
        return "{}" + tex_escape(text)
    return tex_escape(text)


def csv_to_tabular(src: Path) -> bytes:
    rows = list(csv.reader(io.StringIO(src.read_text(encoding="utf-8-sig"))))
    header, body = rows[0], rows[1:]
    spec = "".join("r" if body and all(NUMERIC.match(r[i].strip()) for r in body) else "l"
                   for i in range(len(header)))
    lines = [GENERATED.format(src=src.relative_to(ROOT).as_posix()),
             f"\\begin{{tabular}}{{@{{}}{spec}@{{}}}}", r"\toprule",
             " & ".join(tex_cell(h) for h in header) + r" \\", r"\midrule",
             *(" & ".join(tex_cell(c) for c in r) + r" \\" for r in body),
             r"\bottomrule", r"\end{tabular}", ""]
    return "\n".join(lines).encode("utf-8")


def plan() -> dict[Path, tuple[Path, bytes]]:
    """Đích -> (nguồn, nội dung)."""
    out: dict[Path, tuple[Path, bytes]] = {}
    for src in sorted((DOCS / "so_do_kien_truc/latex").glob("*.tex")):
        if src.name != "xem_truoc.tex":  # tài liệu xem trước, không dùng trong luận văn
            out[THESIS / "Hinh_ve/kien_truc" / src.name] = (src, src.read_bytes())
    for src in sorted(RESULTS.glob("hinh_*.pdf")):
        out[THESIS / "Hinh_ve/ket_qua" / src.name] = (src, src.read_bytes())
    tables = [*sorted(RESULTS.glob("bang_*.csv")),
              DOCS / "thesis_results/ban_goc_20261210/v3_test_62/bang_6_kiem_chung_nhan_canh.csv"]
    for src in tables:
        name = src.stem if src.parent == RESULTS else "bang_kiem_chung_nhan_canh"
        out[THESIS / "Bang/ket_qua" / f"{name}.tex"] = (src, csv_to_tabular(src))
    return out


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="Chỉ kiểm tra, không ghi.")
    parser.add_argument("--force", action="store_true", help="Ghi đè cả tệp đích đã bị sửa tay.")
    args = parser.parse_args(argv)
    if not THESIS.is_dir():
        print(f"LỖI: không thấy {THESIS}", file=sys.stderr)
        return 2
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.is_file() else {}
    stale, skipped, written = [], [], []
    for dst, (src, data) in plan().items():
        key = dst.relative_to(THESIS).as_posix()
        current = dst.read_bytes() if dst.is_file() else None
        if current == data:
            manifest[key] = sha(data)
            continue
        edited = current is not None and manifest.get(key) not in (None, sha(current))
        edited |= current is not None and key not in manifest  # có sẵn, khác nguồn, chưa từng đồng bộ
        if args.check:
            stale.append(f"{key}{' (đã sửa tay)' if edited else ''}")
            continue
        if edited and not args.force:
            skipped.append(key)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        manifest[key] = sha(data)
        written.append(key)
    if args.check:
        for key in stale:
            print(f"lỗi thời: {key}")
        print("thesis/ đã đồng bộ với docs/." if not stale else f"{len(stale)} tệp cần đồng bộ.")
        return 1 if stale else 0
    MANIFEST.write_text(json.dumps(dict(sorted(manifest.items())), ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    for key in written:
        print(f"đã ghi: {key}")
    for key in skipped:
        print(f"BỎ QUA (đã sửa tay trong thesis/, dùng --force để ghi đè): {key}", file=sys.stderr)
    print(f"{len(written)} tệp được cập nhật, {len(skipped)} tệp bỏ qua.")
    return 1 if skipped else 0


if __name__ == "__main__":
    raise SystemExit(main())
