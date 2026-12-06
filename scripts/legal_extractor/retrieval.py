"""BM25 + BGE-M3 dense search with reciprocal rank fusion.

The index consumes the existing StrucChunk output. It preserves the source
metadata, skips appendices, and groups optional context variants by their
source_chunk_id before combining rankings.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import re
import sys
import unicodedata
import uuid
from datetime import datetime, timezone
from pathlib import Path

from ..strucchunk import is_context_eligible


DEFAULT_MODEL = "BAAI/bge-m3"
DEFAULT_REVISION = "5617a9f61b028005a4858fdac845db406aefb181"
INDEX_VERSION = 1
TOKEN_PATTERN = re.compile(r"[^\W_]+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    """Keep Vietnamese diacritics, one-letter point labels and article numbers."""
    return TOKEN_PATTERN.findall(unicodedata.normalize("NFC", text).casefold())


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def _libraries():
    try:
        import bm25s
        import faiss
        import numpy as np
    except ImportError as exc:
        raise RuntimeError("Thiếu thư viện tìm kiếm; cài bằng: pip install -r requirements-retrieval.txt") from exc
    return bm25s, faiss, np


def _device_and_precision(device: str, precision: str) -> tuple[str, str]:
    try:
        import torch
    except ImportError as exc:
        raise RuntimeError("Thiếu PyTorch; cài bằng: pip install -r requirements-retrieval.txt") from exc
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("PyTorch không nhận được GPU CUDA; kiểm tra bản PyTorch và driver.")
    if precision == "auto":
        precision = "float16" if device == "cuda" else "float32"
    return device, precision


def _load_encoder(model: str, revision: str | None, device: str, allow_download: bool,
                  precision: str = "float32"):
    if not allow_download:
        # local_files_only alone still lets the Hub client make requests; the
        # offline flag is read when huggingface_hub is imported, so set it first.
        # An explicit HF_HUB_OFFLINE from the user is left unchanged.
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
    try:
        import torch
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise RuntimeError("Thiếu sentence-transformers; cài bằng: pip install -r requirements-retrieval.txt") from exc
    try:
        kwargs = {"torch_dtype": torch.float16} if precision == "float16" else {}
        return SentenceTransformer(model, revision=revision, device=device, model_kwargs=kwargs,
                                   local_files_only=not allow_download, trust_remote_code=False)
    except (OSError, ValueError, RuntimeError, AssertionError) as exc:
        raise RuntimeError(f"Không tải được model trên {device}: {exc}") from exc


def _encode(encoder, texts: list[str], batch_size: int, *, show_progress: bool = False):
    """Check model token limits and return normalized float32 vectors."""
    _, _, np = _libraries()
    if not texts or batch_size < 1:
        raise ValueError("Cần ít nhất một văn bản và batch-size >= 1.")
    max_length = getattr(encoder, "max_seq_length", None)
    tokenizer = getattr(encoder, "tokenizer", None)
    if max_length and tokenizer:
        for index, text in enumerate(texts):
            length = len(tokenizer.encode(text, add_special_tokens=True, truncation=False))
            if length > max_length:
                raise ValueError(f"Văn bản thứ {index + 1} có {length} token, vượt giới hạn model {max_length}.")
    vectors = np.asarray(encoder.encode(texts, batch_size=batch_size, normalize_embeddings=True,
                                        convert_to_numpy=True, show_progress_bar=show_progress), dtype=np.float32)
    if vectors.ndim != 2 or vectors.shape[0] != len(texts) or not np.isfinite(vectors).all():
        raise ValueError("Embedding trả về sai kích thước hoặc có giá trị không hữu hạn.")
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    if np.any(norms == 0):
        raise ValueError("Embedding chứa vector rỗng.")
    return np.ascontiguousarray(vectors / norms, dtype=np.float32)


def load_chunk_records(input_path: Path) -> tuple[list[dict], list[dict], list[str]]:
    """Read a single chunks.json or all document outputs under a directory."""
    input_path = Path(input_path)
    if input_path.is_file():
        files = [input_path]
    elif input_path.is_dir():
        files = sorted(input_path.glob("*/chunks.json"))
    else:
        raise ValueError(f"Không tìm thấy dữ liệu chunk: {input_path}")
    if not files:
        raise ValueError(f"Không tìm thấy chunks.json trong {input_path}")
    records, sources, skipped = [], [], []
    ids, groups = set(), {}
    for path in files:
        raw = path.read_bytes()
        result = json.loads(raw.decode("utf-8"))
        source = result["source"]
        filename = source["filename"]
        if source.get("role") == "annex" or Path(filename).stem.casefold().endswith("_phu_luc"):
            skipped.append(filename)
            continue
        source_info = {"path": str(path.resolve()), "sha256": hashlib.sha256(raw).hexdigest(),
                       "filename": filename, "docx_sha256": source.get("sha256"),
                       "input_document_sha256": result.get("input_document_sha256")}
        sources.append(source_info)
        for chunk in result["chunks"]:
            chunk_id = chunk["id"]
            group_id = chunk.get("source_chunk_id", chunk_id)
            article_id = chunk["article_node_id"]
            if not article_id.startswith("article:"):
                continue
            if chunk_id in ids or not chunk.get("text", "").strip():
                raise ValueError(f"Chunk trùng ID hoặc không có nội dung: {chunk_id}")
            identity = (filename, source.get("sha256"), article_id, chunk.get("source_segments"))
            if group_id in groups and groups[group_id] != identity:
                raise ValueError(f"Các bản ngữ cảnh không cùng nguồn: {group_id}")
            ids.add(chunk_id)
            groups[group_id] = identity
            records.append({"source": source, "input_document_sha256": result.get("input_document_sha256"),
                            "chunks_file": str(path.resolve()), "chunk": chunk})
    if not records:
        raise ValueError("Không có chunk của điều để lập chỉ mục; phụ lục được bỏ qua.")
    return records, sources, skipped


def build_index(input_path: Path, index_dir: Path, *, model: str = DEFAULT_MODEL,
                revision: str | None = DEFAULT_REVISION, device: str = "auto", batch_size: int = 1,
                precision: str = "auto", allow_download: bool = False,
                reuse_index: Path | None = None, encoder=None) -> dict:
    """Build a new generation and atomically switch the index pointer on success."""
    if batch_size < 1:
        raise ValueError("batch-size phải >= 1.")
    records, sources, skipped = load_chunk_records(input_path)
    bm25s, faiss, np = _libraries()
    if encoder is None:
        device, precision = _device_and_precision(device, precision)
        encoder = _load_encoder(model, revision, device, allow_download, precision)
    else:
        device = "injected" if device == "auto" else device
        precision = "float32" if precision == "auto" else precision
    texts = [r["chunk"]["text"] for r in records]
    reused = 0
    if reuse_index is not None:
        old = load_index(reuse_index, allow_stale=True)  # vectors are matched by text
        settings = old.metadata["embedding"]
        if (settings["model"] != model or settings["revision"] != revision or settings["precision"] != precision
                or settings["max_seq_length"] != getattr(encoder, "max_seq_length", None)):
            raise ValueError("Index dùng lại không cùng model, revision, độ chính xác hoặc giới hạn token.")
        cache = {}
        for i, record in enumerate(old.records):
            text = record["chunk"]["text"]
            cache.setdefault(text, old.dense.reconstruct(i))
        reused = sum(text in cache for text in texts)
        missing = list(dict.fromkeys(text for text in texts if text not in cache))
        if missing:
            new_vectors = _encode(encoder, missing, batch_size, show_progress=True)
            if new_vectors.shape[1] != old.dense.d:
                raise ValueError("Embedding mới không cùng số chiều với index dùng lại.")
            cache.update(zip(missing, new_vectors))
        vectors = np.ascontiguousarray([cache[text] for text in texts], dtype=np.float32)
    else:
        vectors = _encode(encoder, texts, batch_size, show_progress=True)
    sparse = bm25s.BM25()
    sparse.index([tokenize(text) for text in texts], show_progress=False)
    dense = faiss.IndexFlatIP(vectors.shape[1])
    dense.add(vectors)

    index_dir = Path(index_dir).resolve()
    index_dir.mkdir(parents=True, exist_ok=True)
    generation_id = uuid.uuid4().hex
    staging = index_dir / f".building-{generation_id}"
    generation = index_dir / f"generation-{generation_id}"
    if staging.parent != index_dir or generation.parent != index_dir:
        raise ValueError("Đường dẫn generation không hợp lệ.")
    staging.mkdir()
    _write_json(staging / "records.json", records)
    sparse.save(str(staging / "bm25"))
    # FAISS native fopen may not support non-ASCII Windows paths. Serialize
    # in memory and let Python handle the filesystem path as Unicode.
    (staging / "dense.faiss").write_bytes(faiss.serialize_index(dense).tobytes())
    files = {p.relative_to(staging).as_posix(): _sha256(p)
             for p in sorted(staging.rglob("*")) if p.is_file()}
    versions = {}
    for package in ("bm25s", "faiss-cpu", "numpy", "sentence-transformers", "torch"):
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None
    metadata = {"index_version": INDEX_VERSION, "created_utc": datetime.now(timezone.utc).isoformat(),
                "documents": len(sources), "chunks": len(records),
                "source_chunks": len({r["chunk"].get("source_chunk_id", r["chunk"]["id"]) for r in records}),
                "reused_embeddings": reused,
                "skipped_annexes": skipped, "sources": sources, "files": files,
                "embedding": {"model": model, "revision": revision, "dimension": int(vectors.shape[1]),
                              "max_seq_length": getattr(encoder, "max_seq_length", None),
                              "normalization": "l2", "precision": precision, "build_device": device,
                              "index": "faiss.IndexFlatIP"},
                "bm25": {"library": "bm25s", "tokenizer": "unicode-nfc-casefold-words", "stopwords": None},
                "versions": versions}
    _write_json(staging / "metadata.json", metadata)
    metadata_hash = _sha256(staging / "metadata.json")
    staging.rename(generation)
    pointer = index_dir / f".current-{generation_id}.tmp"
    _write_json(pointer, {"generation": generation.name, "metadata_sha256": metadata_hash})
    pointer.replace(index_dir / "current.json")
    return {"index": str(index_dir), "generation": generation.name, **metadata}


def load_index(index_dir: Path, *, allow_stale: bool = False):
    bm25s, faiss, np = _libraries()
    index_dir = Path(index_dir).resolve()
    pointer = json.loads((index_dir / "current.json").read_text(encoding="utf-8"))
    name = pointer["generation"]
    if not isinstance(name, str) or not re.fullmatch(r"generation-[0-9a-f]{32}", name):
        raise ValueError("Tên generation của index không hợp lệ.")
    generation = index_dir / name
    metadata_path = generation / "metadata.json"
    if _sha256(metadata_path) != pointer["metadata_sha256"]:
        raise ValueError("Metadata của index không khớp hash.")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata["index_version"] != INDEX_VERSION:
        raise ValueError("Phiên bản index không được hỗ trợ.")
    for name, digest in metadata["files"].items():
        path = (generation / name).resolve()
        if not path.is_relative_to(generation.resolve()) or _sha256(path) != digest:
            raise ValueError(f"Tệp index không khớp hash: {name}")
    if not allow_stale:
        for source in metadata["sources"]:
            path = Path(source["path"])
            if not path.is_file() or _sha256(path) != source["sha256"]:
                raise ValueError(f"Chunk đầu vào đã thay đổi hoặc không còn tồn tại: {path}. Hãy lập lại index.")
    records = json.loads((generation / "records.json").read_text(encoding="utf-8"))
    sparse = bm25s.BM25.load(str(generation / "bm25"), load_corpus=False)
    dense = faiss.deserialize_index(np.frombuffer((generation / "dense.faiss").read_bytes(), dtype=np.uint8))
    if len(records) != metadata["chunks"] or dense.ntotal != len(records) or dense.d != metadata["embedding"]["dimension"]:
        raise ValueError("Số lượng hoặc kích thước vector không khớp metadata.")
    return HybridIndex(records, sparse, dense, metadata)


def _group_ranking(pairs: list[tuple[int, float]], records: list[dict], limit: int) -> list[dict]:
    seen, result = set(), []
    for index, score in pairs:
        group = records[index]["chunk"].get("source_chunk_id", records[index]["chunk"]["id"])
        if group in seen:
            continue
        seen.add(group)
        result.append({"group": group, "record_index": index, "score": float(score), "rank": len(result) + 1})
        if len(result) == limit:
            break
    return result


def reciprocal_rank_fusion(bm25: list[dict], dense: list[dict], k: int = 60) -> list[dict]:
    if k < 1:
        raise ValueError("rrf-k phải >= 1.")
    fused = {}
    for method, ranked in (("bm25", bm25), ("dense", dense)):
        for item in ranked:
            result = fused.setdefault(item["group"], {"group": item["group"], "score": 0.0})
            result["score"] += 1.0 / (k + item["rank"])
            result[method] = item
    # Equal RRF scores are common (e.g. 1/(k+1) when the branches disagree on
    # rank 1). Break ties by the dense rank, then the BM25 rank, and only then
    # by ID, so the order does not depend on file names.
    missing = float("inf")
    return sorted(fused.values(), key=lambda item: (
        -item["score"], item["dense"]["rank"] if "dense" in item else missing,
        item["bm25"]["rank"] if "bm25" in item else missing, item["group"]))


class HybridIndex:
    def __init__(self, records: list[dict], sparse, dense, metadata: dict):
        self.records, self.sparse, self.dense, self.metadata = records, sparse, dense, metadata
        self._node_records = None

    def _records_by_node(self) -> dict:
        """Map (source file, structure node) to the base chunks holding its paragraphs."""
        if self._node_records is None:
            mapping = {}
            for index, record in enumerate(self.records):
                if record["chunk"].get("context_variant_index", 0):
                    continue
                filename = record["source"]["filename"]
                for segment in record["chunk"].get("source_segments", []):
                    parts = (segment.get("source_node_id") or "").split("/")
                    for depth in range(1, len(parts) + 1):
                        if not parts[0]:
                            break
                        bucket = mapping.setdefault((filename, "/".join(parts[:depth])), [])
                        if not bucket or bucket[-1] != index:
                            bucket.append(index)
            self._node_records = mapping
        return self._node_records

    def reference_expansions(self, record_index: int, limit: int) -> list[dict]:
        """Full chunks of the provisions a retrieved chunk cites (one hop, same document).

        Uses the same citations that StrucChunk may summarise in 200-character
        excerpts, but returns the target chunks themselves. Targets already
        inside the retrieved chunk are skipped. Ranking is not changed.
        """
        if limit < 1:
            return []
        record = self.records[record_index]
        chunk = record["chunk"]
        own_group = chunk.get("source_chunk_id", chunk["id"])
        filename = record["source"]["filename"]
        mapping = self._records_by_node()
        result, seen = [], set()
        for ref in chunk.get("references", []):
            if not is_context_eligible(ref):
                continue
            for target in ref.get("target_ids", []):
                if target in seen:
                    continue
                seen.add(target)
                indices = mapping.get((filename, target), [])
                groups = [self.records[i]["chunk"].get("source_chunk_id", self.records[i]["chunk"]["id"])
                          for i in indices]
                if not indices or own_group in groups:
                    continue
                result.append({"target_node_id": target, "reference_id": ref["id"], "reference_text": ref["text"],
                               "chunk_ids": [self.records[i]["chunk"]["id"] for i in indices],
                               "chunks": [self.records[i]["chunk"] for i in indices]})
                if len(result) == limit:
                    return result
        return result

    def search(self, query: str, *, top_k: int = 5, candidate_k: int | None = None,
               rrf_k: int = 60, mode: str = "hybrid", encoder=None, expand_references: int = 0) -> dict:
        if not query.strip() or top_k < 1 or rrf_k < 1 or mode not in {"bm25", "dense", "hybrid"}:
            raise ValueError("Câu hỏi, top-k, rrf-k hoặc chế độ tìm kiếm không hợp lệ.")
        if expand_references < 0:
            raise ValueError("expand-references phải >= 0.")
        if candidate_k is None:
            candidate_k = top_k * 2
        if candidate_k < top_k:
            raise ValueError("candidate-k phải >= top-k.")
        _, _, np = _libraries()
        sparse_ranking, dense_ranking = [], []
        if mode in {"bm25", "hybrid"}:
            query_tokens = [token for token in tokenize(query) if token in self.sparse.vocab_dict]
            if query_tokens:
                scores = self.sparse.get_scores(query_tokens)
                pairs = sorted(((i, float(score)) for i, score in enumerate(scores) if score > 0),
                               key=lambda pair: (-pair[1], pair[0]))
                sparse_ranking = _group_ranking(pairs, self.records, candidate_k)
        if mode in {"dense", "hybrid"}:
            if encoder is None:
                raise ValueError("Cần model BGE-M3 cho tìm kiếm dense hoặc hybrid.")
            vector = _encode(encoder, [query], batch_size=1)
            if vector.shape[1] != self.dense.d:
                raise ValueError("Số chiều embedding câu hỏi không khớp index.")
            scores, indices = self.dense.search(vector, len(self.records))
            pairs = sorted(((int(i), float(score)) for i, score in zip(indices[0], scores[0]) if i >= 0),
                           key=lambda pair: (-pair[1], pair[0]))
            dense_ranking = _group_ranking(pairs, self.records, candidate_k)
        if mode == "hybrid":
            ranked = reciprocal_rank_fusion(sparse_ranking, dense_ranking, rrf_k)
        else:
            source = sparse_ranking if mode == "bm25" else dense_ranking
            ranked = [{"group": item["group"], "score": item["score"], mode: item} for item in source]
        results = []
        for position, item in enumerate(ranked[:top_k], 1):
            matches = {}
            scores = {}
            for method in ("bm25", "dense"):
                if method not in item:
                    continue
                rank = item[method]
                record = self.records[rank["record_index"]]
                chunk_id = record["chunk"]["id"]
                match = matches.setdefault(chunk_id, {"source": record["source"],
                                                       "input_document_sha256": record["input_document_sha256"],
                                                       "chunks_file": record["chunks_file"],
                                                       "chunk": record["chunk"], "retrievers": []})
                match["retrievers"].append(method)
                scores[method] = {"rank": rank["rank"], "score": rank["score"], "chunk_id": chunk_id}
            expansions = []
            if expand_references:
                seen_targets = set()
                for method in ("bm25", "dense"):
                    if method in item:
                        for expansion in self.reference_expansions(item[method]["record_index"], expand_references):
                            if expansion["target_node_id"] not in seen_targets and len(expansions) < expand_references:
                                seen_targets.add(expansion["target_node_id"])
                                expansions.append(expansion)
            results.append({"rank": position, "source_chunk_id": item["group"], "score": item["score"],
                            "scores": scores, "matches": list(matches.values()),
                            "reference_expansions": expansions})
        return {"query": query, "method": mode, "top_k": top_k, "candidate_k": candidate_k,
                "rrf_k": rrf_k if mode == "hybrid" else None, "expand_references": expand_references,
                "results": results}


def load_encoder_for_index(index: HybridIndex, *, device: str = "auto", allow_download: bool = False):
    """Load the same model revision and precision used to build an index."""
    info = index.metadata["embedding"]
    device, precision = _device_and_precision(device, info["precision"])
    return _load_encoder(info["model"], info["revision"], device, allow_download, precision)


def main(argv=None) -> int:
    from .__main__ import configure_console

    configure_console()
    parser = argparse.ArgumentParser(description="Lập chỉ mục và tìm kiếm hybrid BM25 + BGE-M3 + RRF.")
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="Tạo chỉ mục từ một chunks.json hoặc thư mục chunk.")
    build.add_argument("--input", type=Path, default=Path("data/strucchunks"))
    build.add_argument("--index", type=Path, default=Path("data/retrieval_index"))
    build.add_argument("--model", default=DEFAULT_MODEL)
    build.add_argument("--revision", default=DEFAULT_REVISION)
    build.add_argument("--batch-size", type=int, default=1)
    build.add_argument("--device", choices=("cpu", "cuda", "auto"), default="auto")
    build.add_argument("--precision", choices=("float32", "float16", "auto"), default="auto")
    build.add_argument("--reuse-index", type=Path, help="Dùng lại vector từ index còn khớp model và nguồn.")
    build.add_argument("--download-model", action="store_true", help="Cho phép tải model nếu chưa có trong cache.")
    search = commands.add_parser("search", help="Tìm kiếm một câu hỏi trong index đã tạo.")
    search.add_argument("--index", type=Path, default=Path("data/retrieval_index"))
    search.add_argument("--query", required=True)
    search.add_argument("--top-k", type=int, default=5)
    search.add_argument("--candidate-k", type=int)
    search.add_argument("--rrf-k", type=int, default=60)
    search.add_argument("--mode", choices=("hybrid", "bm25", "dense"), default="hybrid")
    search.add_argument("--device", choices=("cpu", "cuda", "auto"), default="auto")
    search.add_argument("--download-model", action="store_true")
    search.add_argument("--allow-stale", action="store_true")
    search.add_argument("--expand-references", type=int, default=0,
                        help="Gắn thêm tối đa N chunk đích của dẫn chiếu nội bộ cho mỗi kết quả (0 = tắt).")
    search.add_argument("--json", action="store_true", help="Trả toàn bộ metadata và nguồn dưới dạng JSON.")
    args = parser.parse_args(argv)
    try:
        if args.command == "build":
            summary = build_index(args.input, args.index, model=args.model, revision=args.revision,
                                  device=args.device, batch_size=args.batch_size, precision=args.precision,
                                  allow_download=args.download_model, reuse_index=args.reuse_index)
            print(json.dumps({k: summary[k] for k in ("index", "generation", "documents", "chunks", "source_chunks",
                                                     "reused_embeddings", "skipped_annexes", "embedding")},
                             ensure_ascii=True, indent=2))
        else:
            # Validate cheap arguments before loading the model.
            if (not args.query.strip() or args.top_k < 1 or args.rrf_k < 1 or args.expand_references < 0
                    or (args.candidate_k is not None and args.candidate_k < args.top_k)):
                raise ValueError("Câu hỏi, top-k, candidate-k, rrf-k hoặc expand-references không hợp lệ.")
            index = load_index(args.index, allow_stale=args.allow_stale)
            encoder = None
            if args.mode in {"hybrid", "dense"}:
                encoder = load_encoder_for_index(index, device=args.device, allow_download=args.download_model)
            result = index.search(args.query, top_k=args.top_k, candidate_k=args.candidate_k,
                                  rrf_k=args.rrf_k, mode=args.mode, encoder=encoder,
                                  expand_references=args.expand_references)
            if args.json:
                # Escaped JSON stays valid when Windows redirects stdout using
                # a legacy code page; JSON readers recover the Unicode text.
                print(json.dumps(result, ensure_ascii=True, indent=2))
            else:
                for hit in result["results"]:
                    print(f"{hit['rank']}. {hit['source_chunk_id']} (score={hit['score']:.6f})")
                    for match in hit["matches"]:
                        print(f"   [{', '.join(match['retrievers'])}] {match['chunk']['breadcrumb']}")
                        print(match["chunk"]["text"])
                        print()
                    for expansion in hit["reference_expansions"]:
                        print(f"   [dẫn chiếu “{expansion['reference_text']}” → {expansion['target_node_id']}]")
                        for chunk in expansion["chunks"]:
                            print(chunk["text"])
                            print()
        return 0
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
