"""Tìm kiếm bằng StrucKG và in ngữ cảnh đã ghép, hoặc thống kê nhãn cạnh.

    python -m scripts.struckg search --query "..." [--budget 1000] [--variant full]
    python -m scripts.struckg edges
    python -m scripts.struckg index-contextual
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from ..legal_extractor.__main__ import configure_console
from .edges import LABELS, load_edges
from .method import ABLATIONS, StrucKG


def main(argv=None) -> int:
    configure_console()
    parser = argparse.ArgumentParser(description="StrucKG: StrucChunk + Legal KG + dẫn chiếu hai chiều.")
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("search", help="Truy hồi và ghép ngữ cảnh theo ngân sách từ.")
    search.add_argument("--query", required=True)
    search.add_argument("--variant", choices=tuple(ABLATIONS), default="full")
    search.add_argument("--top-k", type=int, default=30)
    search.add_argument("--budget", type=int, default=1000)
    search.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    search.add_argument("--json", action="store_true", help="In cả kết quả truy hồi dạng JSON.")
    edges = sub.add_parser("edges", help="Thống kê nhãn cạnh theo văn bản.")
    contextual = sub.add_parser("index-contextual", help="Tạo chỉ mục nhúng kèm breadcrumb (biến thể).")
    contextual.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    contextual.add_argument("--batch-size", type=int, default=8)
    for p in (search, edges, contextual):
        p.add_argument("--kg-dir", type=Path, default=Path("data/legal_kg"))
        p.add_argument("--extracted", type=Path, default=Path("data/extracted"))
    args = parser.parse_args(argv)
    try:
        if args.command == "edges":
            for name, doc in load_edges(args.extracted).items():
                counts = Counter(e["label"] for e in doc.edges)
                print(name, {k: counts[k] for k in LABELS if counts[k]})
            return 0
        from ..legal_kg.retrieval import Encoder, load_dense
        _, metadata = load_dense(args.kg_dir, "point")
        encoder = Encoder(metadata["backend"], metadata["model"], metadata["revision"], args.device, False,
                          metadata["trust_remote_code"])
        if args.command == "index-contextual":
            from .contextual import build_contextual_dense
            result = build_contextual_dense(args.kg_dir, encoder, batch_size=args.batch_size)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        method = StrucKG.load(args.kg_dir, args.extracted, encoder=encoder)
        result = method.search(args.query, top_k=args.top_k, config=ABLATIONS[args.variant])
        context = method.assemble(result, args.budget)
        if args.json:
            print(json.dumps({"search": [{"rank": h["rank"], "node_id": h["chunk"]["node_id"],
                                          "expansions": [(x["relation"], x["label"], x["node_id"])
                                                         for x in h["expansions"]]}
                                         for h in result["results"]]}, ensure_ascii=False, indent=1))
        print(f"# Ngữ cảnh ({context['words']} từ)\n\n{context['text']}")
        return 0
    except (OSError, ValueError, KeyError, RuntimeError, ImportError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
