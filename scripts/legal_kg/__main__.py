"""Build, index, search and evaluate the structure-driven legal KG."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from ..legal_extractor.__main__ import configure_console
from .evaluate import evaluate
from .retrieval import (BGE_MODEL, BGE_REVISION, PAPER_MODEL, Encoder, KGIndex, build_artifacts,
                        build_dense, load_artifacts, load_dense)


LEVELS = ("article", "clause", "point", "sentence", "naive100w")


def main(argv=None) -> int:
    configure_console()
    parser = argparse.ArgumentParser(description="Truy hồi độc lập dựa trên đồ thị cấu trúc pháp luật.")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="Dựng đồ thị và các corpus theo cấp cấu trúc.")
    build.add_argument("--input", type=Path, default=Path("data/extracted"))
    build.add_argument("--output", type=Path, default=Path("data/legal_kg"))
    build.add_argument("--level", choices=(*LEVELS, "all"), default="all")

    dense = sub.add_parser("index", help="Tạo chỉ mục vector riêng cho một cấp.")
    dense.add_argument("--dir", type=Path, default=Path("data/legal_kg"))
    dense.add_argument("--level", choices=LEVELS, default="sentence")
    dense.add_argument("--backend", choices=("kalm", "sentence-transformers"), default="sentence-transformers")
    dense.add_argument("--model", help="Mặc định BGE-M3; backend kalm dùng KaLM-12B nếu được chọn tường minh.")
    dense.add_argument("--revision")
    dense.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    dense.add_argument("--download-model", action="store_true")
    dense.add_argument("--trust-remote-code", action="store_true")
    dense.add_argument("--batch-size", type=int, default=8)
    dense.add_argument("--max-length", type=int)

    for command in ("search", "evaluate"):
        p = sub.add_parser(command)
        p.add_argument("--dir", type=Path, default=Path("data/legal_kg"))
        p.add_argument("--level", choices=LEVELS, default="sentence")
        p.add_argument("--mode", choices=("dense", "bm25"), default="dense")
        p.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
        p.add_argument("--download-model", action="store_true")
        p.add_argument("--top-k", type=int, default=5)
        if command == "search":
            p.add_argument("--query", required=True)
            p.add_argument("--expansion", choices=("base", "parent", "cited", "combined"), default="base")
        else:
            p.add_argument("--questions", type=Path, default=Path("data/ban_goc_20261210/evaluation/reference_questions_v2.json"))
            p.add_argument("--field", default="question")
            p.add_argument("--matching", choices=("strict", "prefix"), default="strict")
            p.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "build":
            result = build_artifacts(args.input, args.output, list(LEVELS) if args.level == "all" else [args.level])
        elif args.command == "index":
            model = args.model or (PAPER_MODEL if args.backend == "kalm" else BGE_MODEL)
            revision = args.revision or (BGE_REVISION if model == BGE_MODEL else None)
            result = build_dense(args.dir, args.level, backend=args.backend, model=model, revision=revision,
                                 device=args.device, download=args.download_model,
                                 trust_remote_code=args.trust_remote_code, batch_size=args.batch_size,
                                 max_length=args.max_length)
        else:
            graph, corpus = load_artifacts(args.dir, args.level)
            faiss_index = encoder = None
            metadata = None
            if args.mode == "dense":
                faiss_index, metadata = load_dense(args.dir, args.level)
                encoder = Encoder(metadata["backend"], metadata["model"], metadata["revision"],
                                  args.device, args.download_model, metadata["trust_remote_code"])
            index = KGIndex(graph, corpus, dense=faiss_index, encoder=encoder, metadata=metadata)
            if args.command == "search":
                result = index.search(args.query, top_k=args.top_k, mode=args.mode, expansion=args.expansion)
            else:
                data = json.loads(args.questions.read_text(encoding="utf-8"))
                questions = data if isinstance(data, list) else data["questions"]
                result = evaluate(index, questions, field=args.field, top_k=args.top_k,
                                  retrieval_mode=args.mode, matching=args.matching)
                result.update({"level": args.level, "questions_file": str(args.questions),
                               "label_note": "Kiểm tra nguồn nhãn; bộ reference_questions_v2 được tự động tạo từ resolver."})
                if args.output:
                    args.output.parent.mkdir(parents=True, exist_ok=True)
                    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, ImportError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
