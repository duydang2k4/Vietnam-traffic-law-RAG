from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from . import __version__
from .docx_reader import iter_paragraphs, read_docx
from .gemini import GeminiResolver
from .references import extract_references
from .structure import build_structure

ANNEX_FILE_SUFFIX = "_phu_luc"


def source_relationships(sources: list[Path]) -> tuple[dict[Path, Path | None], dict[Path, list[Path]]]:
    """Find companion files by their complete filename, without opening them."""
    by_name = {path.name.casefold(): path for path in sources}
    parents: dict[Path, Path | None] = {}
    annexes: dict[Path, list[Path]] = {}
    for path in sources:
        if not path.stem.casefold().endswith(ANNEX_FILE_SUFFIX):
            continue
        parent_stem = path.stem[:-len(ANNEX_FILE_SUFFIX)]
        parent = by_name.get((parent_stem + path.suffix).casefold()) if parent_stem else None
        parents[path] = parent
        if parent:
            annexes.setdefault(parent, []).append(path)
    return parents, annexes


def configure_console() -> None:
    # Redirected output on Windows may use an encoding without Vietnamese.
    # Keep extraction and --help usable even when that encoding is limited.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            try:
                reconfigure(errors="backslashreplace")
            except (OSError, ValueError):
                pass


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Trích xuất DOCX pháp luật và dẫn chiếu nội bộ; không chunking.")
    parser.add_argument("--input", type=Path, default=Path("data/raw"))
    parser.add_argument("--output", type=Path, default=Path("data/extracted"))
    parser.add_argument("--gemini", action="store_true", help="Chỉ gửi các dẫn chiếu mơ hồ có tập ứng viên giới hạn.")
    parser.add_argument("--gemini-model", default="gemini-3.5-flash-lite")
    parser.add_argument("--gemini-rpm", type=float, default=2.0, help="Tốc độ tối đa của tiến trình, không phải quota của project.")
    parser.add_argument("--gemini-max-requests", type=int, default=20, help="Ngân sách request mỗi lần chạy, kể cả retry.")
    return parser.parse_args(argv)


def metadata(doc: dict) -> dict:
    preamble = []
    for block in doc["blocks"][:25]:
        for para in iter_paragraphs(block):
            preamble.append({"block_id": para["id"], "text": para["text"]})
    result = {"number": None, "number_evidence": None, "type": None}
    for para in preamble:
        text = para["text"]
        if not result["number"]:
            match = re.search(r"(?:Luật\s+)?Số\s*:\s*([\d]+\s*/\s*\d{4}\s*/\s*[\wĐ-]+)", text, re.I)
            if match:
                result["number"] = re.sub(r"\s+", "", match.group(1))
                result["number_evidence"] = para["block_id"]
        if not result["type"]:
            match = re.match(r"\s*(LUẬT|NGHỊ\s+ĐỊNH|THÔNG\s+TƯ|NGHỊ\s+QUYẾT)\b", text, re.I)
            if match:
                result["type"] = match.group(1)
    # Some consolidated texts carry the number only in the closing certification.
    if not result["number"]:
        for block in doc["blocks"]:
            for para in iter_paragraphs(block):
                match = re.match(
                    r"\s*(?:Số\s*:\s*(\d+\s*/\s*VBHN-[\wĐ-]+)|"
                    r"NGHỊ\s+ĐỊNH\s+SỐ\s+(\d+/\d{4}/NĐ-CP))\s*$", para["text"], re.I)
                if match:
                    result["number"] = re.sub(r"\s+", "", match.group(1) or match.group(2))
                    result["number_evidence"] = para["id"]
                    return result
    return result


def write_json(path: Path, value: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    temp.replace(path)


def gemini_api_key(env_file: Path = Path(".env")) -> str:
    """Read the key without modifying the process environment or printing it."""
    value = os.environ.get("GEMINI_API_KEY", "").strip()
    if value:
        return value
    if not env_file.exists():
        return ""
    for line in env_file.read_text(encoding="utf-8-sig").splitlines():
        match = re.match(r"^\s*(?:export\s+)?GEMINI_API_KEY\s*=\s*(.*?)\s*$", line)
        if match:
            value = match.group(1)
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            return value.strip()
    return ""


def main(argv=None) -> int:
    configure_console()
    args = parse_args(argv)
    if not args.input.is_dir():
        print(f"Không tìm thấy thư mục nguồn: {args.input}", file=sys.stderr)
        return 2
    sources = sorted(args.input.glob("*.docx"))
    sources = [p for p in sources if not p.name.startswith("~$")]
    if not sources:
        print(f"Không tìm thấy DOCX trong {args.input}", file=sys.stderr)
        return 2
    parents, annexes = source_relationships(sources)
    resolver = None
    if args.gemini:
        try:
            api_key = gemini_api_key()
        except (OSError, UnicodeError):
            print("Không đọc được tệp .env; hãy kiểm tra quyền và mã hóa UTF-8.", file=sys.stderr)
            return 2
        if not api_key:
            print("Thiếu GEMINI_API_KEY trong biến môi trường hoặc .env; bỏ --gemini để chạy cục bộ.", file=sys.stderr)
            return 2
        try:
            resolver = GeminiResolver(api_key, args.gemini_model, args.gemini_rpm,
                                      args.gemini_max_requests, args.output / ".gemini-cache.json")
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
    summary = {"extractor_version": __version__, "documents": [], "errors": []}
    # Pass 1 builds every structure, so a document's citations can resolve into
    # its separately filed appendices in pass 2.
    prepared: dict[Path, tuple[dict, dict]] = {}
    for path in sources:
        try:
            doc = read_docx(path, args.output / path.stem / "assets")
            source_info = doc["source"]
            source_info["role"] = "annex" if path in parents else "document"
            if path in parents:
                parent = parents[path]
                source_info.update({"recognized_by": "filename_suffix",
                                    "parent_filename": parent.name if parent else None})
                if parent is None:
                    expected = path.stem[:-len(ANNEX_FILE_SUFFIX)] + path.suffix
                    doc["warnings"].append({"code": "annex_parent_file_missing", "expected_filename": expected})
            if path in annexes:
                source_info["annex_filenames"] = [annex.name for annex in annexes[path]]
            prepared[path] = (doc, build_structure(doc))
        except (OSError, ValueError, KeyError, TypeError, BadZipFile, ParseError) as exc:
            summary["errors"].append({"source": path.name, "error": f"{type(exc).__name__}: {exc}"})
            print(f"LỖI {path.name}: {exc}", file=sys.stderr)
    for path in sources:
        if path not in prepared:
            continue
        try:
            out = args.output / path.stem
            doc, structure = prepared[path]
            source_info = doc["source"]
            companions = []
            for annex_path in annexes.get(path, []):
                if annex_path in prepared:
                    companions.append({"filename": annex_path.name, "structure": prepared[annex_path][1]})
                else:
                    doc["warnings"].append({"code": "annex_file_not_extracted", "filename": annex_path.name})
            references = extract_references(doc, structure, companions)
            if resolver:
                resolver.resolve(doc, structure, references)
            counts = {"blocks": len(doc["blocks"]), "articles": sum(x["kind"] == "article" for x in structure["nodes"]),
                      "annexes": sum(x["kind"] == "annex" for x in structure["nodes"]),
                      "related_annex_files": len(annexes.get(path, [])),
                      "references": len(references), "reference_status": dict(Counter(x["status"] for x in references))}
            result = {"schema_version": "0.1", "extractor_version": __version__, "metadata": metadata(doc),
                      **doc, "structure": structure, "references": references, "summary": counts}
            write_json(out / "document.json", result)
            entry = {"source": path.name, "output": f"{path.stem}/document.json",
                     "source_role": source_info["role"], **counts}
            if path in parents:
                entry["parent_source"] = source_info["parent_filename"]
            if path in annexes:
                entry["annex_sources"] = source_info["annex_filenames"]
            summary["documents"].append(entry)
            extra = f", {counts['related_annex_files']} tệp phụ lục riêng" if counts["related_annex_files"] else ""
            print(f"{path.name}: {counts['articles']} điều, {counts['annexes']} phụ lục{extra}, {counts['references']} dẫn chiếu")
        except (OSError, ValueError, KeyError, TypeError, BadZipFile, ParseError) as exc:
            summary["errors"].append({"source": path.name, "error": f"{type(exc).__name__}: {exc}"})
            print(f"LỖI {path.name}: {exc}", file=sys.stderr)
    if resolver:
        summary["gemini"] = {"model": resolver.model, "requests": resolver.requests, "cache_hits": resolver.cache_hits,
                             "invalid_responses": resolver.invalid_responses, "stop_reason": resolver.stopped_reason}
    write_json(args.output / "manifest.json", summary)
    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
