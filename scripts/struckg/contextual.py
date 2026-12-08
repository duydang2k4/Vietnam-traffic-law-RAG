"""Biến thể nhúng có ngữ cảnh cấu trúc kiểu StrucChunk cho corpus cấp point của Legal KG.

Văn bản nhúng = breadcrumb StrucChunk (văn bản > chương > mục > Điều N: tiêu đề ≤80 ký tự >
khoản > điểm) + văn bản đơn vị của Legal KG bỏ dòng tiêu đề điều đầy đủ (breadcrumb đã thay nó);
câu dẫn của khoản và nội dung giữ nguyên. Chỉ văn bản *để nhúng* thay đổi: văn bản đưa vào ngữ
cảnh, BM25 và chấm điểm vẫn dùng ``chunk["text"]``. Chỉ mục ghi riêng ``dense-point-struc*``,
không đụng tới chỉ mục của baseline.

    python -m scripts.struckg index-contextual
"""
from __future__ import annotations

import hashlib
import json
import sys
import uuid
from pathlib import Path

from ..legal_kg.graph import Graph

RECIPE = "strucchunk-breadcrumb-v1"
NAME = "point-struc"
LABELS = {"part": "Phần", "chapter": "Chương", "section": "Mục", "subsection": "Tiểu mục",
          "article": "Điều", "clause": "khoản", "point": "điểm"}
TITLED = {"part", "chapter", "section", "subsection", "article"}
TITLE_CHARS = 80  # như BREADCRUMB_TITLE_CHARS của StrucChunk
MAX_LENGTH = 512  # breadcrumb dài (tên chương): 256 token cắt mất nội dung của 224 đơn vị; StrucChunk không cắt


def _digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def breadcrumb(graph: Graph, node_id: str) -> str:
    node = graph.nodes[node_id]
    meta = graph.data["documents"][node["document"]]["metadata"]
    parts = [" ".join(str(meta.get(k) or "") for k in ("type", "number")).strip() or node["document"]]
    for ancestor in reversed(list(graph.ancestors(node_id))):
        item = graph.nodes[ancestor]
        if item["kind"] not in LABELS:
            continue
        part = f"{LABELS[item['kind']]} {item.get('number') or ''}".strip()
        title = item.get("title") or ""
        if item["kind"] in TITLED and title:
            part += ": " + (title[:TITLE_CHARS].rstrip() + "…" if len(title) > TITLE_CHARS else title)
        parts.append(part)
    return " > ".join(parts)


def contextual_text(graph: Graph, chunk: dict) -> str:
    lines = chunk["text"].split("\n")
    article = graph.article(chunk["node_id"])
    if article:
        node = graph.nodes[article]
        heading = node.get("heading") or f"Điều {node.get('number')}. {node.get('title', '')}".strip()
        if lines and lines[0].strip() == heading.strip():
            lines = lines[1:]
    return "\n".join([breadcrumb(graph, chunk["node_id"]), *lines])


def build_contextual_dense(kg_dir: Path, encoder, *, batch_size: int = 8) -> dict:
    from ..legal_kg.retrieval import _libraries, load_artifacts
    graph, corpus = load_artifacts(kg_dir, "point")
    texts = [contextual_text(graph, c) for c in corpus]
    np, faiss = _libraries()
    index = None
    for start in range(0, len(texts), batch_size):
        vectors = encoder.encode(texts[start:start + batch_size], is_query=False, max_length=MAX_LENGTH,
                                 batch_size=batch_size)
        vectors = np.ascontiguousarray(vectors, dtype="float32")
        if index is None:
            index = faiss.IndexFlatIP(vectors.shape[1])
        index.add(vectors)
        if (start // batch_size) % 50 == 0:
            print(f"Embedding {min(start + batch_size, len(texts))}/{len(texts)}", file=sys.stderr, flush=True)
    target = kg_dir / f"dense-{NAME}-{uuid.uuid4().hex}.faiss"
    target.write_bytes(faiss.serialize_index(index).tobytes())  # Unicode-safe on Windows
    point_meta = json.loads((kg_dir / "dense-point.json").read_text(encoding="utf-8"))
    metadata = {"version": 1, "level": "point", "recipe": RECIPE, "backend": point_meta["backend"],
                "model": point_meta["model"], "revision": point_meta["revision"],
                "trust_remote_code": point_meta.get("trust_remote_code", False),
                "index_precision": getattr(encoder, "precision", "external"),
                "document_max_length": MAX_LENGTH, "query_max_length": point_meta.get("query_max_length", 2048),
                "chunks": len(corpus), "dimensions": index.d, "index_file": target.name,
                "graph_sha256": _digest(kg_dir / "graph.json"),
                "corpus_sha256": _digest(kg_dir / "corpus-point.json"), "index_sha256": _digest(target)}
    (kg_dir / f"dense-{NAME}.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                                               encoding="utf-8")
    return metadata


def load_contextual_dense(kg_dir: Path):
    """(faiss index, metadata) or None when the variant index has not been built."""
    meta_path = kg_dir / f"dense-{NAME}.json"
    if not meta_path.is_file():
        return None
    from ..legal_kg.retrieval import _libraries
    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    if metadata.get("recipe") != RECIPE or Path(metadata["index_file"]).name != metadata["index_file"]:
        raise ValueError("Chỉ mục nhúng breadcrumb không đúng công thức hiện tại; hãy index lại.")
    target = kg_dir / metadata["index_file"]
    for key, path in (("graph_sha256", kg_dir / "graph.json"), ("corpus_sha256", kg_dir / "corpus-point.json"),
                      ("index_sha256", target)):
        if _digest(path) != metadata[key]:
            raise ValueError(f"Chỉ mục nhúng breadcrumb không khớp {path.name}; hãy index lại.")
    np, faiss = _libraries()
    index = faiss.deserialize_index(np.frombuffer(target.read_bytes(), dtype=np.uint8))
    if index.ntotal != metadata["chunks"]:
        raise ValueError("Kích thước chỉ mục nhúng breadcrumb không khớp metadata.")
    return index, metadata
