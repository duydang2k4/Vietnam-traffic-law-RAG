"""Tạo chunk theo điều cho mọi văn bản đã trích xuất.

    python -m scripts.strucchunk [--input data/extracted] [--output data/strucchunks]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ..legal_extractor.__main__ import configure_console
from .chunker import SPLIT_STRATEGIES, build_chunks


def main(argv=None) -> int:
    configure_console()
    parser = argparse.ArgumentParser(description="Tạo chunk theo điều và bổ sung trích đoạn dẫn chiếu nội bộ.")
    parser.add_argument("--input", type=Path, default=Path("data/extracted"))
    parser.add_argument("--output", type=Path, default=Path("data/strucchunks"))
    parser.add_argument("--chunk-size", type=int, default=512, help="Giới hạn token ước lượng; 4 ký tự/token.")
    parser.add_argument("--overlap", type=float, default=0.15)
    parser.add_argument("--max-cross-refs", type=int, default=3)
    parser.add_argument("--excerpt-chars", type=int, default=200)
    parser.add_argument("--context-variants", action="store_true",
                        help="Tạo thêm bản ngữ cảnh cho các đích vượt --max-cross-refs (lặp lại nội dung chunk).")
    parser.add_argument("--split-strategy", choices=SPLIT_STRATEGIES, default="structural",
                        help="Cách chia điều dài: structural = theo khoản/điểm, lặp câu dẫn khoản; "
                             "length = theo độ dài với overlap (cách cũ, để so sánh).")
    args = parser.parse_args(argv)
    try:
        manifest = build_chunks(args.input, args.output, chunk_size=args.chunk_size, overlap=args.overlap,
                                max_cross_refs=args.max_cross_refs, excerpt_chars=args.excerpt_chars,
                                context_variants=args.context_variants, split_strategy=args.split_strategy)
        return 1 if manifest["errors"] else 0
    except (OSError, ValueError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
