"""Fixed-size character chunks: the naive baseline of the StrucChunk paper.

Uses exactly the article paragraphs that StrucChunk indexes (same order, same
source text), joins them with newlines and cuts every N characters without
overlap, breadcrumb or cross-reference context. Each chunk keeps
source_segments so paragraph- and article-level labels still apply.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from ..strucchunk import StructureChunker


def fixed_chunks(document: dict, size: int = 500) -> dict:
    if size < 1:
        raise ValueError("size >= 1 required")
    helper = StructureChunker(document, max_cross_refs=0)
    articles = [n for n in document["structure"]["nodes"] if n["kind"] == "article"]
    spans, pieces, cursor = [], [], 0
    for article in articles:
        for para in helper.node_paragraphs[article["id"]]:
            if pieces:
                pieces.append("\n")
                cursor += 1
            spans.append((cursor, cursor + len(para["text"]), para))
            pieces.append(para["text"])
            cursor += len(para["text"])
    stream = "".join(pieces)
    filename = document["source"]["filename"]
    chunks = []
    for index, start in enumerate(range(0, len(stream), size)):
        end = min(start + size, len(stream))
        segments = [{"block_id": p["id"], "start": max(start, a) - a, "end": min(end, b) - a,
                     "source_node_id": helper.owners.get(p["id"])}
                    for a, b, p in spans if a < end and b > start and min(end, b) > max(start, a)]
        text = stream[start:end]
        if not segments or not text.strip():
            continue
        first = (segments[0]["source_node_id"] or "").split("/")[0]
        chunk_id = f"{filename}::fixed{size}::{index:05d}"
        chunks.append({"id": chunk_id, "source_chunk_id": chunk_id, "context_variant_index": 0,
                       "chunk_index": index, "article_node_id": first, "breadcrumb": "", "text": text,
                       "source_segments": segments, "references": [], "cross_reference_context": [],
                       "estimated_tokens": -(-len(text) // 4)})
    return {"schema_version": "1.0", "method": f"fixed-{size}-chars", "source": document["source"],
            "config": {"size": size, "overlap": 0}, "summary": {"chunks": len(chunks)}, "chunks": chunks}


def main(argv=None) -> int:
    from .__main__ import configure_console, write_json

    configure_console()
    parser = argparse.ArgumentParser(description="Tạo chunk cố định theo số ký tự (baseline).")
    parser.add_argument("--input", type=Path, default=Path("data/ban_goc_20261210/extracted"))
    parser.add_argument("--output", type=Path, default=Path("data/ban_goc_20261210/baselines/fixed500"))
    parser.add_argument("--size", type=int, default=500)
    args = parser.parse_args(argv)
    if args.input.resolve() == args.output.resolve():
        print("Thư mục đầu ra phải khác thư mục đầu vào.", file=sys.stderr)
        return 2
    try:
        for path in sorted(args.input.glob("*/document.json")):
            raw = path.read_bytes()
            result = fixed_chunks(json.loads(raw.decode("utf-8")), args.size)
            result["input_document_sha256"] = hashlib.sha256(raw).hexdigest()
            write_json(args.output / path.parent.name / "chunks.json", result)
            print(f"{path.parent.name}: {result['summary']['chunks']} chunk")
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
