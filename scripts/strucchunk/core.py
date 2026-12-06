"""Build source-traceable, structure-aware chunks from extracted documents.

This is a separate, offline stage. It uses the extractor's existing citation
decisions; it does not infer legal validity or create cross-document links.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from ..legal_extractor.docx_reader import displayed_text, iter_paragraphs


LABELS = {"part": "Phần", "chapter": "Chương", "section": "Mục",
          "subsection": "Tiểu mục", "article": "Điều", "clause": "khoản",
          "point": "điểm"}
INTERNAL_SCOPES = {"internal_explicit", "internal_inferred"}
BREADCRUMB_TITLE_CHARS = 80
SPLIT_STRATEGIES = ("structural", "length")
# A clause lead-in longer than this share of the limit is not repeated.
MAX_LEAD_IN_SHARE = 0.5


def is_context_eligible(ref: dict) -> bool:
    """A citation the rules resolved to units of the same document."""
    return ref["status"] == "resolved" and ref["scope"] in INTERNAL_SCOPES


class StructureChunker:
    """Create article-based chunks with one-hop, source-linked context."""

    def __init__(self, document: dict, chunk_size: int = 512, overlap: float = 0.15,
                 max_cross_refs: int = 3, excerpt_chars: int = 200, context_variants: bool = False,
                 split_strategy: str = "structural"):
        if chunk_size < 32 or not 0 <= overlap < 1 or max_cross_refs < 0 or excerpt_chars < 1:
            raise ValueError("chunk_size >= 32, 0 <= overlap < 1, max_cross_refs >= 0 and excerpt_chars >= 1 required")
        if split_strategy not in SPLIT_STRATEGIES:
            raise ValueError(f"split_strategy phải là một trong {SPLIT_STRATEGIES}")
        self.split_strategy = split_strategy
        self.document = document
        self.nodes = {n["id"]: n for n in document["structure"]["nodes"]}
        self.owners = document["structure"]["block_owners"]
        self.paragraphs = {p["id"]: p for b in document["blocks"] for p in iter_paragraphs(b)}
        self.references = defaultdict(list)
        seen_ids = set()
        for ref in document["references"]:
            para = self.paragraphs.get(ref["source_block_id"])
            span = ref["span"]
            if (ref["id"] in seen_ids or not para or not 0 <= span["start"] <= span["end"] <= len(para["text"])
                    or para["text"][span["start"]:span["end"]] != ref["text"]):
                raise ValueError(f"Dẫn chiếu không khớp đoạn nguồn hoặc trùng ID: {ref['id']}")
            context = ref.get("article_context")
            if context:
                bounds = context["span"]
                if (not 0 <= bounds["start"] <= bounds["end"] <= len(para["text"])
                        or para["text"][bounds["start"]:bounds["end"]] != context["text"]):
                    raise ValueError(f"Ngữ cảnh điều không khớp đoạn nguồn: {ref['id']}")
            if ref["status"] == "resolved" and (not ref["target_ids"] or
                                                any(target not in self.nodes for target in ref["target_ids"])):
                raise ValueError(f"Đích dẫn chiếu resolved không tồn tại: {ref['id']}")
            seen_ids.add(ref["id"])
            self.references[ref["source_block_id"]].append(ref)
        for refs in self.references.values():
            refs.sort(key=lambda r: (r["span"]["start"], r["span"]["end"], r["id"]))
        self.node_paragraphs = defaultdict(list)
        for para in self.paragraphs.values():
            if not para["text"].strip():
                continue
            for node in self._ancestors(self.owners.get(para["id"])):
                self.node_paragraphs[node["id"]].append(para)
        self.chunk_size = chunk_size
        self.max_chars = chunk_size * 4  # paper's approximation, not a model tokenizer
        self.overlap = overlap
        self.max_cross_refs = max_cross_refs
        self.excerpt_chars = excerpt_chars
        # Off by default, as in the paper: references beyond max_cross_refs are
        # dropped instead of duplicating the chunk body into extra views.
        self.context_variants = context_variants

    def _ancestors(self, node_id: str | None):
        seen = set()
        while node_id in self.nodes and node_id not in seen:
            seen.add(node_id)
            node = self.nodes[node_id]
            yield node
            node_id = node.get("parent_id")

    def _breadcrumb(self, node_id: str) -> str:
        source = self.document.get("source", {})
        meta = self.document.get("metadata", {})
        doc_name = " ".join(str(meta.get(k) or "") for k in ("type", "number")).strip()
        parts = [doc_name or source.get("filename", "Văn bản")]
        for node in reversed(list(self._ancestors(node_id))):
            kind = node["kind"]
            if kind not in LABELS:
                continue
            part = f"{LABELS[kind]} {node.get('number') or ''}".strip()
            if kind in {"part", "chapter", "section", "subsection", "article"} and node.get("title"):
                title = node["title"]
                if len(title) > BREADCRUMB_TITLE_CHARS:
                    title = title[:BREADCRUMB_TITLE_CHARS].rstrip() + "…"
                part += f": {title}"
            parts.append(part)
        return " > ".join(parts)

    def _short_label(self, node_id: str) -> str:
        """Compact in-document label such as 'Điều 6 khoản 3 điểm d'."""
        units = [f"{LABELS[n['kind']]} {n.get('number') or ''}".strip()
                 for n in reversed(list(self._ancestors(node_id))) if n["kind"] in {"article", "clause", "point"}]
        if units:
            return " ".join(units)
        node = self.nodes[node_id]
        return f"{LABELS.get(node['kind'], node['kind'])} {node.get('number') or ''}".strip()

    def _split_paragraph(self, para: dict, limit: int) -> list[dict]:
        """Split long paragraphs while never cutting through a detected citation."""
        text = para["text"]
        spans = [(r["span"]["start"], r["span"]["end"]) for r in self.references[para["id"]]]
        spans.extend((r["article_context"]["span"]["start"], r["article_context"]["span"]["end"])
                     for r in self.references[para["id"]] if r.get("article_context"))
        protected = []
        for a, b in sorted(spans):
            if protected and a < protected[-1][1]:
                protected[-1] = (protected[-1][0], max(protected[-1][1], b))
            else:
                protected.append((a, b))
        sentences = [m.end() for m in re.finditer(r"(?<=[.!?])\s+", text)]
        spaces = [m.end() for m in re.finditer(r"\s+", text)]
        result = []
        start = 0
        while start < len(text):
            ceiling = min(start + limit, len(text))
            if ceiling == len(text):
                end = ceiling
            else:
                def safe(position: int) -> bool:
                    return not any(a < position < b for a, b in protected)

                choices = [p for p in sentences if start < p <= ceiling and safe(p)]
                if not choices:
                    choices = [p for p in spaces if start < p <= ceiling and safe(p)]
                end = choices[-1] if choices else ceiling
                if not safe(end):
                    containing = [(a, b) for a, b in protected if a < end < b]
                    before = min(a for a, _ in containing)
                    end = before if before > start else max(b for _, b in containing)
            result.append({"block_id": para["id"], "start": start, "end": end})
            start = end
        return result

    def _body(self, segments: list[dict]) -> str:
        pieces = []
        previous = None
        for segment in segments:
            para = self.paragraphs[segment["block_id"]]
            text = para["text"][segment["start"]:segment["end"]]
            if segment["start"] == 0:
                displayed = displayed_text(para)
                if displayed != para["text"]:
                    text = displayed[:-len(para["text"])] + text
            if previous and previous["block_id"] == segment["block_id"] and previous["end"] == segment["start"]:
                pieces[-1] += text
            else:
                pieces.append(text)
            previous = segment
        return "\n".join(pieces)

    def _chunk_references(self, segments: list[dict]) -> list[dict]:
        result, seen = [], set()
        for segment in segments:
            for ref in self.references[segment["block_id"]]:
                span = ref["span"]
                if ref["id"] not in seen and segment["start"] <= span["start"] and span["end"] <= segment["end"]:
                    keys = ("id", "source_node_id", "source_block_id", "span", "text", "scope", "status",
                            "target_ids", "reason", "article_context")
                    result.append({k: ref[k] for k in keys if k in ref})
                    seen.add(ref["id"])
        return result

    def _is_eligible(self, ref: dict) -> bool:
        return is_context_eligible(ref)

    def _target_is_present(self, target_id: str, segments: list[dict]) -> bool:
        paragraphs = self.node_paragraphs[target_id]
        if not paragraphs:
            return False
        by_block = defaultdict(list)
        for segment in segments:
            by_block[segment["block_id"]].append((segment["start"], segment["end"]))
        for para in paragraphs:
            cursor = 0
            for start, end in sorted(by_block[para["id"]]):
                if start > cursor:
                    break
                cursor = max(cursor, end)
            if cursor < len(para["text"]):
                return False
        return True

    def _excerpt(self, target_id: str) -> dict | None:
        paragraphs = self.node_paragraphs[target_id]
        if not paragraphs:
            return None
        fragments, source_segments, used = [], [], 0
        truncated = False
        for para in paragraphs:
            separator = " " if fragments else ""
            available = self.excerpt_chars - used - len(separator)
            if available <= 0:
                truncated = True
                break
            text = para["text"]
            # Auto-numbering labels ("1.", "a)") are not in the source text;
            # show them as _body does, but keep offsets on the source text.
            displayed = displayed_text(para)
            label = displayed[:-len(text)] if displayed != text else ""
            if available - len(label) <= 0:
                truncated = True
                break
            take = min(len(text), available - len(label))
            fragments.append(separator + label + text[:take])
            source_segments.append({"block_id": para["id"], "start": 0, "end": take})
            used += len(separator) + len(label) + take
            if take < len(text):
                truncated = True
                break
        return {"target_node_id": target_id, "target_label": self._short_label(target_id),
                "target_breadcrumb": self._breadcrumb(target_id),
                "excerpt": "".join(fragments), "source_segments": source_segments, "truncated": truncated}

    def _make_chunk(self, article: dict, segments: list[dict], context_offset: int = 0,
                    context_limit: int | None = None) -> dict:
        references = self._chunk_references(segments)
        article_contexts = {}
        for ref in references:
            context = ref.get("article_context")
            if not context or not self._is_eligible(ref):
                continue
            span = context["span"]
            block_id = ref["source_block_id"]
            present = any(s["block_id"] == block_id and s["start"] <= span["start"]
                          and span["end"] <= s["end"] for s in segments)
            if not present:
                key = (block_id, span["start"], span["end"])
                item = article_contexts.setdefault(key, {"source_block_id": block_id, "span": span,
                                                          "text": context["text"], "reference_ids": []})
                item["reference_ids"].append(ref["id"])
        candidates, seen = [], set()
        for ref in references:
            if not self._is_eligible(ref):
                continue
            for target in ref.get("target_ids", []):
                node = self.nodes.get(target)
                if (not node or node["kind"] not in LABELS or target in seen
                        or self._target_is_present(target, segments)):
                    continue
                seen.add(target)
                excerpt = self._excerpt(target)
                if excerpt:
                    excerpt["reference_id"] = ref["id"]
                    candidates.append(excerpt)
        if context_limit is None:
            context_limit = self.max_cross_refs
        contexts = candidates[context_offset:context_offset + context_limit]
        breadcrumb = self._breadcrumb(article["id"])
        body = self._body(segments)
        first_own = next((s for s in segments if not s.get("repeated_lead_in")), segments[0])
        start_node_id = self.owners.get(first_own["block_id"])
        start_units = [f"{LABELS[n['kind']]} {n['number']}" for n in reversed(list(self._ancestors(start_node_id)))
                       if n["kind"] in {"clause", "point"} and n.get("number")]
        start_location = " > ".join(start_units)
        text = f"[{breadcrumb}]"
        if start_location:
            text += f"\n[Bắt đầu tại {start_location}]"
        text += f"\n{body}"
        if article_contexts:
            text += "\n\n[Ngữ cảnh số điều chung trong đoạn gốc]"
            for item in article_contexts.values():
                text += f"\n- {item['text']}"
        if contexts:
            text += "\n\n[Trích đoạn điều khoản được dẫn chiếu; nội dung có thể chưa đầy đủ]"
            for item in contexts:
                text += f"\n- {item['target_label']}: {item['excerpt']}"
                if item["truncated"]:
                    text += "…"
        return {"article_node_id": article["id"], "article_number": article["number"],
                "breadcrumb": breadcrumb, "start_node_id": start_node_id,
                "start_location": start_location, "text": text,
                "source_segments": [{**s, "source_node_id": self.owners.get(s["block_id"])} for s in segments],
                "references": references, "article_context": list(article_contexts.values()),
                "cross_reference_context": contexts, "eligible_context_candidates": len(candidates),
                "repeated_lead_in": any(s.get("repeated_lead_in") for s in segments),
                "estimated_tokens": math.ceil(len(text) / 4)}

    # ---- splitting strategies for articles that do not fit in one chunk ----

    def _clause_and_point(self, block_id: str) -> tuple[str | None, str | None]:
        clause = point = None
        for node in self._ancestors(self.owners.get(block_id)):
            if node["kind"] == "point" and point is None:
                point = node["id"]
            elif node["kind"] == "clause" and clause is None:
                clause = node["id"]
        return clause, point

    @staticmethod
    def _whole(paragraphs: list[dict]) -> list[dict]:
        return [{"block_id": p["id"], "start": 0, "end": len(p["text"])} for p in paragraphs]

    @staticmethod
    def _runs(items: list, key) -> list[tuple]:
        """Group consecutive items that share key(item)."""
        runs = []
        for item in items:
            value = key(item)
            if runs and runs[-1][0] == value:
                runs[-1][1].append(item)
            else:
                runs.append((value, [item]))
        return runs

    def _fits(self, article: dict, segments: list[dict]) -> bool:
        return len(self._make_chunk(article, segments)["text"]) <= self.max_chars

    def _length_split(self, article: dict, units: list[dict], prefix: list[dict] = ()) -> list[list[dict]]:
        """Greedy split by size with character overlap (the original method)."""
        prefix = list(prefix)
        groups, current = [], []
        for unit in units:
            if current and not self._fits(article, prefix + current + [unit]):
                groups.append(current)
                overlap_units, overlap_size = [], 0
                for previous in reversed(current):
                    size = previous["end"] - previous["start"]
                    if overlap_size + size > self.max_chars * self.overlap:
                        break
                    overlap_units.insert(0, previous)
                    overlap_size += size
                if overlap_units and not self._fits(article, prefix + overlap_units + [unit]):
                    overlap_units = []
                current = overlap_units
            current.append(unit)
        if current:
            groups.append(current)
        return groups

    def _split_clause(self, article: dict, paragraphs: list[dict], unit_limit: int) -> list[list[dict]]:
        """Split one oversized clause at point boundaries, repeating its lead-in."""
        runs = self._runs(paragraphs, lambda p: self._clause_and_point(p["id"])[1])
        lead = []
        if len(runs) > 1 and runs[0][0] is None:
            lead = self._whole(runs.pop(0)[1])
            if not self._fits(article, lead) or \
                    sum(s["end"] - s["start"] for s in lead) > self.max_chars * MAX_LEAD_IN_SHARE:
                runs.insert(0, (None, [self.paragraphs[s["block_id"]] for s in lead]))
                lead = []
        repeated = [{**s, "repeated_lead_in": True} for s in lead]
        groups, current = [], list(lead)  # the first piece shows the lead-in as its own text

        def has_body(segments):
            return len(segments) > len(lead)

        for _, paras in runs:
            item = self._whole(paras)
            if self._fits(article, current + item):
                current += item
                continue
            if has_body(current):
                groups.append(current)
                current = list(repeated) if groups else list(lead)
                if self._fits(article, current + item):
                    current += item
                    continue
            # A single point (or a clause without points) is too long: fall back
            # to size-based pieces, each still carrying the clause lead-in.
            prefix = current
            units = [u for p in paras for u in self._split_paragraph(p, unit_limit)]
            pieces = self._length_split(article, units, prefix=prefix)
            groups.append(prefix + pieces[0])
            groups.extend(list(repeated) + piece for piece in pieces[1:-1])
            current = list(repeated) + pieces[-1] if len(pieces) > 1 else list(repeated)
            if len(pieces) == 1:
                current = groups.pop()
        if has_body(current):
            groups.append(current)
        return groups

    def _structural_split(self, article: dict, paragraphs: list[dict], unit_limit: int) -> list[list[dict]]:
        """Pack whole clauses; split only oversized clauses, by point."""
        groups, current = [], []
        for _, paras in self._runs(paragraphs, lambda p: self._clause_and_point(p["id"])[0]):
            item = self._whole(paras)
            if self._fits(article, item):
                if current and not self._fits(article, current + item):
                    groups.append(current)
                    current = []
                current += item
                continue
            if current:
                groups.append(current)
                current = []
            groups.extend(self._split_clause(article, paras, unit_limit))
        if current:
            groups.append(current)
        return groups

    def chunk(self) -> dict:
        chunks = []
        articles = [node for node in self.document["structure"]["nodes"] if node["kind"] == "article"]
        for article in articles:
            paragraphs = self.node_paragraphs[article["id"]]
            if not paragraphs:
                continue
            # Reserve room for a breadcrumb and one excerpt when splitting a
            # very long paragraph. A single indivisible citation may exceed it.
            reserve = len(self._breadcrumb(article["id"])) + (self.excerpt_chars + 100 if self.max_cross_refs else 0)
            unit_limit = max(64, self.max_chars - reserve)
            units = [unit for para in paragraphs for unit in self._split_paragraph(para, unit_limit)]
            full = self._make_chunk(article, units)
            if len(full["text"]) <= self.max_chars * 1.5:
                article_chunks = [full]
            elif self.split_strategy == "structural":
                article_chunks = [self._make_chunk(article, group)
                                  for group in self._structural_split(article, paragraphs, unit_limit)]
            else:
                article_chunks = [self._make_chunk(article, group) for group in self._length_split(article, units)]
            for index, chunk in enumerate(article_chunks):
                segments = chunk["source_segments"]
                if self.max_cross_refs:
                    while len(chunk["text"]) > self.max_chars * 1.5 and len(chunk["cross_reference_context"]) > 1:
                        chunk = self._make_chunk(article, segments, context_limit=len(chunk["cross_reference_context"]) - 1)
                source_chunk_id = f"{self.document['source']['filename']}::{article['id']}::{index:04d}"
                chunk.update({"chunk_index": index, "id": source_chunk_id,
                              "source_chunk_id": source_chunk_id, "context_variant_index": 0})
                chunks.append(chunk)
                offset = len(chunk["cross_reference_context"])
                variant_index = 1
                while self.context_variants and self.max_cross_refs and offset < chunk["eligible_context_candidates"]:
                    variant = self._make_chunk(article, segments, context_offset=offset)
                    while len(variant["text"]) > self.max_chars * 1.5 and len(variant["cross_reference_context"]) > 1:
                        variant = self._make_chunk(article, segments, context_offset=offset,
                                                   context_limit=len(variant["cross_reference_context"]) - 1)
                    offset += len(variant["cross_reference_context"])
                    variant.update({"chunk_index": index, "id": f"{source_chunk_id}::context:{variant_index:04d}",
                                    "source_chunk_id": source_chunk_id, "context_variant_index": variant_index})
                    chunks.append(variant)
                    variant_index += 1
        target_coverage = Counter()
        grouped = defaultdict(list)
        for chunk in chunks:
            grouped[chunk["source_chunk_id"]].append(chunk)
        for variants in grouped.values():
            chunk = variants[0]
            augmented = {item["target_node_id"] for variant in variants for item in variant["cross_reference_context"]}
            for ref in chunk["references"]:
                if not self._is_eligible(ref):
                    continue
                for target in dict.fromkeys(ref["target_ids"]):
                    if target not in self.nodes or self.nodes[target]["kind"] not in LABELS:
                        continue
                    if self._target_is_present(target, chunk["source_segments"]):
                        target_coverage["already_in_source"] += 1
                    elif target in augmented:
                        target_coverage["excerpt_added"] += 1
                    else:
                        target_coverage["not_in_context"] += 1
        return {"schema_version": "1.0", "method": "strucchunk-inspired", "source": self.document["source"],
                "input_schema_version": self.document.get("schema_version"),
                "input_extractor_version": self.document.get("extractor_version"),
                "config": {"chunk_size": self.chunk_size, "token_estimate": "ceil(characters/4)",
                           "overlap": self.overlap, "max_cross_refs": self.max_cross_refs,
                           "excerpt_chars": self.excerpt_chars, "context_variants": self.context_variants,
                           "breadcrumb_title_chars": BREADCRUMB_TITLE_CHARS,
                           "split_strategy": self.split_strategy},
                "summary": {"articles": len(articles), "chunks": len(chunks),
                            "source_chunks": len(grouped), "extra_context_views": len(chunks) - len(grouped),
                            "chunks_with_repeated_lead_in": sum(c["repeated_lead_in"] for c in chunks),
                            "chunks_with_context": sum(bool(c["cross_reference_context"]) for c in chunks),
                            "context_excerpts": sum(len(c["cross_reference_context"]) for c in chunks),
                            "chunks_over_1_5_limit": sum(len(c["text"]) > self.max_chars * 1.5 for c in chunks),
                            "target_occurrences": dict(target_coverage),
                            "reference_occurrences": dict(Counter(r["status"] for c in chunks for r in c["references"]))},
                "chunks": chunks}


def main(argv=None) -> int:
    from ..legal_extractor.__main__ import configure_console, write_json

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
    if args.input.resolve() == args.output.resolve():
        print("Thư mục đầu ra phải khác thư mục đầu vào.", file=sys.stderr)
        return 2
    files = sorted(args.input.glob("*/document.json"))
    if not files:
        print(f"Không tìm thấy */document.json trong {args.input}", file=sys.stderr)
        return 2
    try:
        if args.chunk_size < 32 or not 0 <= args.overlap < 1 or args.max_cross_refs < 0 or args.excerpt_chars < 1:
            raise ValueError("Tham số chunk không hợp lệ.")
        manifest = {"method": "strucchunk-inspired", "split_strategy": args.split_strategy, "documents": [], "errors": []}
        for path in files:
            try:
                source_bytes = path.read_bytes()
                document = json.loads(source_bytes.decode("utf-8"))
                result = StructureChunker(document, args.chunk_size, args.overlap,
                                          args.max_cross_refs, args.excerpt_chars,
                                          args.context_variants, args.split_strategy).chunk()
                result["input_document_sha256"] = hashlib.sha256(source_bytes).hexdigest()
                write_json(args.output / path.parent.name / "chunks.json", result)
                manifest["documents"].append({"source": document["source"]["filename"],
                                              "output": f"{path.parent.name}/chunks.json",
                                              "input_document_sha256": result["input_document_sha256"],
                                              **result["summary"]})
                print(f"{path.parent.name}: {result['summary']['chunks']} chunk")
            except (OSError, ValueError, KeyError, TypeError) as exc:
                manifest["errors"].append({"source": str(path), "error": f"{type(exc).__name__}: {exc}"})
                print(f"LỖI {path}: {exc}", file=sys.stderr)
        write_json(args.output / "manifest.json", manifest)
        return 1 if manifest["errors"] else 0
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
