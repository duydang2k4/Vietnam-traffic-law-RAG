"""Ghi tệp do người dùng điền hoặc duyệt (review.md, phiếu gán nhãn) mà không xóa phần đã điền.

Các script dựng bộ câu hỏi/mẫu cạnh sinh phiếu trống để người dùng tick nhãn và ghi nhận xét. Các
phiếu đã điền là bằng chứng của quá trình gán nhãn, nên khi chạy lại script (ví dụ để tái lập
``reference_questions_*.json``), phiếu đã có nội dung khác sẽ được giữ nguyên trừ khi yêu cầu ghi đè.
"""
from __future__ import annotations

import sys
from pathlib import Path

HINT = "tệp đã có nội dung khác (có thể chứa nhãn/nhận xét đã duyệt)"


def write_human_file(path: Path, text: str, *, overwrite: bool = False) -> bool:
    """Ghi ``text`` vào ``path`` trừ khi tệp đã tồn tại với nội dung khác và không có ``overwrite``.

    Trả về True nếu đã ghi (hoặc nội dung đã giống), False nếu giữ nguyên tệp cũ.
    """
    path = Path(path)
    if path.is_file() and not overwrite and path.read_text(encoding="utf-8") != text:
        print(f"GIỮ NGUYÊN {path}: {HINT}. Chỉ định đường dẫn khác, hoặc thêm cờ ghi đè.", file=sys.stderr)
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True
