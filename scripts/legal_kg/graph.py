"""Build a Vietnamese legal containment/citation graph from extractor output.

Only resolved, undisputed in-document references become citation edges.  Sentence
offsets always refer to the original paragraph text, not synthetic headings.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from ..legal_extractor.docx_reader import displayed_text, iter_paragraphs


STRUCTURAL = {"document", "part", "chapter", "section", "subsection", "article", "clause", "point"}
LEGAL = {"article", "clause", "point"}
BAD_OUTCOMES = {"disputed", "disputed_unmapped", "disputed_not_reference", "llm_not_internal"}
BOUNDARY = re.compile(r"[.!?](?:[”’\"']*)\s+(?=[A-ZÀ-ỸĐ])")
ABBREVIATION = re.compile(r"(?:\b(?:TP|TS|ThS|GS|PGS|v\.v|v\.d|NĐ|TT|QH|Mr|Ms)|\b\d+)\.$", re.I)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _eligible(ref: dict) -> bool:
    verification = ref.get("verification") or {}
    return (ref.get("status") == "resolved"
            and ref.get("scope") in {"internal_explicit", "internal_inferred"}
            and not verification.get("review_required", False)
            and verification.get("outcome") not in BAD_OUTCOMES)


def sentence_spans(text: str, protected: list[tuple[int, int]] | None = None) -> list[tuple[int, int]]:
    """Conservatively split sentences without splitting labels or reference spans."""
    protected = protected or []
    starts = [0]
    for match in BOUNDARY.finditer(text):
        end = match.start() + 1
        before = text[starts[-1]:end].strip()
        if ABBREVIATION.search(before) or any(a < end < b for a, b in protected):
            continue
        starts.append(match.end())
    ends = [*starts[1:], len(text)]
    result = []
    for start, end in zip(starts, ends):
        while start < end and text[start].isspace():
            start += 1
        while end > start and text[end - 1].isspace():
            end -= 1
        if start < end:
            result.append((start, end))
    return result


def input_documents(path: Path) -> list[Path]:
    path = Path(path)
    files = [path] if path.is_file() else sorted(path.glob("*/document.json"))
    if not files:
        raise ValueError(f"Không tìm thấy document.json trong {path}")
    return files


def build_graph(path: Path) -> dict:
    """Create directed has_* and cites_* edges without reading StrucChunk output."""
    root_id = "legal_kg_root"
    nodes: dict[str, dict] = {root_id: {"id": root_id, "kind": "root", "parent": None,
                                      "document": None, "number": None}}
    edges: list[dict] = []
    documents: dict[str, dict] = {}
    skipped: list[str] = []
    counters: Counter = Counter()
    sequence = 0
    for file in input_documents(path):
        doc = json.loads(file.read_text(encoding="utf-8"))
        source = doc["source"]
        name = source["filename"]
        if source.get("role") == "annex":
            skipped.append(name)
            continue
        if name in documents:
            raise ValueError(f"Tên văn bản không duy nhất: {name}")
        documents[name] = {"source": source, "metadata": doc.get("metadata", {}),
                           "extracted_path": str(file.resolve()), "extracted_sha256": _sha256(file)}
        original_nodes = doc["structure"]["nodes"]
        originals = {node["id"]: node for node in original_nodes}
        if len(originals) != len(original_nodes):
            raise ValueError(f"ID nút cấu trúc bị trùng: {name}")
        uid = lambda local_id: f"{name}::{local_id}"
        for local_id, obj in originals.items():
            kind = obj["kind"]
            if kind not in STRUCTURAL:
                continue
            parent = obj.get("parent_id")
            node = {"id": uid(local_id), "local_id": local_id, "document": name,
                    "kind": kind, "number": obj.get("number"), "title": obj.get("title", ""),
                    "parent": (uid(parent) if parent in originals and originals[parent]["kind"] in STRUCTURAL
                               else root_id if kind == "document" else None),
                    "heading_block_id": obj.get("heading_block_id"), "order": None}
            nodes[node["id"]] = node
            if node["parent"]:
                edges.append({"source": node["parent"], "target": node["id"], "relation": f"has_{kind}"})

        paragraphs = [para for block in doc["blocks"] for para in iter_paragraphs(block)]
        by_block = {para["id"]: para for para in paragraphs}
        owners = doc["structure"]["block_owners"]
        refs_by_block: dict[str, list[dict]] = defaultdict(list)
        reference_ids = set()
        for ref in doc.get("references", []):
            if ref["id"] in reference_ids:
                raise ValueError(f"ID dẫn chiếu bị trùng: {name} / {ref['id']}")
            reference_ids.add(ref["id"])
            para = by_block.get(ref["source_block_id"])
            span = ref["span"]
            if (para is None or not 0 <= span["start"] <= span["end"] <= len(para["text"])
                    or para["text"][span["start"]:span["end"]] != ref["text"]):
                raise ValueError(f"Dẫn chiếu sai vị trí nguồn: {name} / {ref.get('id')}")
            if ref.get("source_node_id") and ref["source_node_id"] != owners.get(ref["source_block_id"]):
                raise ValueError(f"Chủ sở hữu dẫn chiếu không khớp: {name} / {ref['id']}")
            if _eligible(ref) and (not ref.get("target_ids")
                                   or any(target not in originals for target in ref["target_ids"])):
                raise ValueError(f"Đích dẫn chiếu nội bộ không hợp lệ: {name} / {ref['id']}")
            refs_by_block[ref["source_block_id"]].append(ref)

        sentences_by_block: dict[str, list[dict]] = defaultdict(list)
        sentence_numbers: Counter = Counter()
        for para in paragraphs:
            local_owner = owners.get(para["id"])
            owner = originals.get(local_owner)
            if not owner or owner["kind"] not in LEGAL:
                continue
            raw = para["text"]
            # The article heading is included as context rather than a provision sentence.
            if owner["kind"] == "article" and owner.get("heading_block_id") == para["id"]:
                nodes[uid(local_owner)]["heading"] = displayed_text(para).strip()
                nodes[uid(local_owner)]["heading_segment"] = {
                    "block_id": para["id"], "start": 0, "end": len(raw), "source_node_id": local_owner}
                continue
            refs = refs_by_block.get(para["id"], [])
            protected = [(r["span"]["start"], r["span"]["end"]) for r in refs]
            shown = displayed_text(para)
            prefix = shown[:-len(raw)] if raw and shown.endswith(raw) else ""
            for index, (start, end) in enumerate(sentence_spans(raw, protected)):
                sentence_numbers[local_owner] += 1
                sid = uid(f"{local_owner}/sentence:{sentence_numbers[local_owner]}")
                segment = {"block_id": para["id"], "start": start, "end": end,
                           "source_node_id": local_owner}
                node = {"id": sid, "local_id": sid.split("::", 1)[1], "document": name,
                        "kind": "sentence", "number": str(sentence_numbers[local_owner]),
                        "parent": uid(local_owner), "text": (prefix if index == 0 else "") + raw[start:end],
                        "segment": segment, "order": sequence}
                sequence += 1
                nodes[sid] = node
                sentences_by_block[para["id"]].append(node)
                edges.append({"source": uid(local_owner), "target": sid, "relation": "has_sentence"})
        for block_id, refs in refs_by_block.items():
            for ref in refs:
                if not _eligible(ref):
                    counters["excluded_references"] += 1
                    continue
                start, end = ref["span"]["start"], ref["span"]["end"]
                matches = [n for n in sentences_by_block.get(block_id, [])
                           if n["segment"]["start"] <= start and end <= n["segment"]["end"]]
                for target in ref.get("target_ids", []):
                    if len(matches) != 1 or uid(target) not in nodes:
                        counters["unrepresented_references"] += 1
                        continue
                    edges.append({"source": matches[0]["id"], "target": uid(target),
                                  "relation": f"cites_{nodes[uid(target)]['kind']}",
                                  "reference_id": ref["id"], "reference_text": ref["text"],
                                  "source_block_id": block_id, "span": ref["span"]})
                    counters["citation_edges"] += 1
    if not documents:
        raise ValueError("Không có văn bản chính để xây dựng đồ thị.")
    return {"version": 1, "documents": documents, "nodes": nodes, "edges": edges,
            "skipped_annexes": skipped, "stats": dict(counters)}


class Graph:
    def __init__(self, data: dict):
        self.data = data
        self.nodes = data["nodes"]
        self.children = defaultdict(list)
        self.citations = defaultdict(list)
        for edge in data["edges"]:
            if edge["relation"].startswith("has_"):
                self.children[edge["source"]].append(edge["target"])
            elif edge["relation"].startswith("cites_"):
                self.citations[edge["source"]].append(edge)
        self._sentences: dict[str, list[str]] = {}

    def sentences(self, node_id: str) -> list[str]:
        if node_id not in self._sentences:
            node = self.nodes[node_id]
            found = [node_id] if node["kind"] == "sentence" else [
                s for child in self.children[node_id] for s in self.sentences(child)]
            self._sentences[node_id] = sorted(found, key=lambda s: self.nodes[s]["order"])
        return self._sentences[node_id]

    def ancestors(self, node_id: str):
        while node_id:
            yield node_id
            node_id = self.nodes[node_id].get("parent")

    def article(self, node_id: str) -> str | None:
        return next((n for n in self.ancestors(node_id) if self.nodes[n]["kind"] == "article"), None)

    def citation(self, node_id: str) -> dict:
        node = self.nodes[node_id]
        citation = {"document": node["document"], "article": None, "clause": None,
                    "point": None, "sentence": None}
        for ancestor in self.ancestors(node_id):
            item = self.nodes[ancestor]
            if item["kind"] in LEGAL | {"sentence"}:
                citation[item["kind"]] = item.get("number")
        return citation

    def covering_citations(self, node_ids: list[str]) -> list[dict]:
        seen = set()
        result = []
        for node_id in node_ids:
            for anc in self.ancestors(node_id):
                if self.nodes[anc]["kind"] not in LEGAL | {"sentence"} or anc in seen:
                    continue
                seen.add(anc)
                result.append(self.citation(anc))
        return result

    def render(self, node_id: str, sentence_ids: list[str] | None = None) -> dict:
        ids = self.sentences(node_id) if sentence_ids is None else sentence_ids
        ids = sorted(dict.fromkeys(ids), key=lambda s: self.nodes[s]["order"])
        parts, segments = [], []
        previous_article = None
        for sid in ids:
            article_id = self.article(sid)
            if article_id and article_id != previous_article:
                article = self.nodes[article_id]
                header = article.get("heading") or f"Điều {article.get('number')}. {article.get('title', '')}".strip()
                parts.append(header)
                if article.get("heading_segment"):
                    segments.append(article["heading_segment"])
                previous_article = article_id
            parts.append(self.nodes[sid]["text"])
            segments.append(self.nodes[sid]["segment"])
        return {"text": "\n".join(parts),
                "source_segments": segments, "sentence_ids": ids,
                "citations": self.covering_citations(ids)}

    def context_sentences(self, node_id: str, member_ids: list[str]) -> list[str]:
        """Include the preceding clause lead-in when rendering a point or its sentence."""
        if not member_ids:
            return []
        chain = list(self.ancestors(node_id))
        point = next((x for x in chain if self.nodes[x]["kind"] == "point"), None)
        if not point:
            return []
        clause = self.nodes[point].get("parent")
        if not clause or self.nodes[clause]["kind"] != "clause":
            return []
        first = min(self.nodes[s]["order"] for s in member_ids)
        return [s for s in self.children[clause] if self.nodes[s]["kind"] == "sentence"
                and self.nodes[s]["order"] < first]


def build_corpus(graph: Graph, level: str) -> list[dict]:
    """Partition source sentences at article/clause/point/sentence, with fallback."""
    if level == "naive100w":
        return _naive_corpus(graph)
    if level not in {"article", "clause", "point", "sentence"}:
        raise ValueError(f"Cấp chunk không hợp lệ: {level}")
    records: list[dict] = []

    def emit(node_id: str, members: list[str]):
        if not members:
            return
        context = graph.context_sentences(node_id, members) if level in {"point", "sentence"} else []
        rendered = graph.render(node_id, context + members)
        records.append({"node_id": node_id, "document": graph.nodes[node_id]["document"],
                        "granularity": level, "member_sentence_ids": members, **rendered})

    ranks = {"article": 0, "clause": 1, "point": 2, "sentence": 3}
    target_rank = ranks[level]

    def partition(node_id: str):
        if ranks[graph.nodes[node_id]["kind"]] == target_rank:
            emit(node_id, graph.sentences(node_id))
            return
        fallback, branches = [], []
        for child in graph.children[node_id]:
            child_rank = ranks.get(graph.nodes[child]["kind"])
            if child_rank is None:
                continue
            if child_rank <= target_rank:
                branches.append(child)
            else:
                fallback.extend(graph.sentences(child))
        # Text owned by a shallower unit remains searchable even when that
        # unit also contains finer subdivisions. Never claim sibling text.
        emit(node_id, fallback)
        for child in branches:
            partition(child)

    for article in (n for n in graph.nodes.values() if n["kind"] == "article"):
        aid = article["id"]
        partition(aid)
    records.sort(key=lambda r: min(graph.nodes[s]["order"] for s in r["member_sentence_ids"]))
    for index, record in enumerate(records):
        record["chunk_id"] = index
    return records


def _naive_corpus(graph: Graph) -> list[dict]:
    """Reference control: consecutive ~100-word windows, cut between sentences."""
    out: list[dict] = []
    document = None
    parts: list[str] = []
    segments: list[dict] = []
    members: list[str] = []
    words = 0

    def flush():
        nonlocal parts, segments, members, words
        if members:
            out.append({"chunk_id": len(out), "node_id": members[0], "document": document,
                        "granularity": "naive100w", "text": "\n".join(parts),
                        "source_segments": segments, "member_sentence_ids": members,
                        "sentence_ids": members, "citations": graph.covering_citations(members)})
        parts, segments, members, words = [], [], [], 0

    for article in (n for n in graph.nodes.values() if n["kind"] == "article"):
        sentences = graph.sentences(article["id"])
        if not sentences:
            continue
        if document != article["document"]:
            flush()
            document = article["document"]
        heading = article.get("heading") or f"Điều {article.get('number')}. {article.get('title', '')}".strip()
        parts.append(heading)
        words += len(heading.split())
        if article.get("heading_segment"):
            segments.append(article["heading_segment"])
        for sentence in sentences:
            item = graph.nodes[sentence]
            parts.append(item["text"])
            words += len(item["text"].split())
            segments.append(item["segment"])
            members.append(sentence)
            if words >= 100:
                flush()
    flush()
    return out


def expand(graph: Graph, chunk: dict, mode: str) -> list[dict]:
    """One hop from the original chunk only: immediate legal parent and/or citations."""
    if mode not in {"base", "parent", "cited", "combined"}:
        raise ValueError(f"Kiểu mở rộng không hợp lệ: {mode}")
    if chunk.get("granularity") == "naive100w":
        return []
    result = []
    node_id = chunk["node_id"]
    parent = graph.nodes[node_id].get("parent")
    if mode in {"parent", "combined"} and parent and graph.nodes[parent]["kind"] in LEGAL:
        members = graph.sentences(parent)
        context = graph.context_sentences(parent, members)
        result.append({"relation": "parent", "node_id": parent, **graph.render(parent, context + members)})
    if mode in {"cited", "combined"}:
        grouped: dict[str, list[dict]] = defaultdict(list)
        for sid in chunk["sentence_ids"]:
            for edge in graph.citations[sid]:
                grouped[edge["target"]].append(edge)
        for target, links in grouped.items():
            members = graph.sentences(target)
            context = graph.context_sentences(target, members)
            result.append({"relation": "cited", "node_id": target, "edges": links,
                           **graph.render(target, context + members)})
    return result
