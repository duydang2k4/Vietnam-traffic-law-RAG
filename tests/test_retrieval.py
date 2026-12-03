from __future__ import annotations

import json
import contextlib
import io
import tempfile
import unittest
import sys
from pathlib import Path
from unittest.mock import patch

try:
    import bm25s  # noqa: F401
    import faiss  # noqa: F401
    import numpy as np
    RETRIEVAL_AVAILABLE = True
except ImportError:
    RETRIEVAL_AVAILABLE = False

from scripts.legal_extractor.retrieval import (HybridIndex, _encode, build_index, load_chunk_records,
                                       load_encoder_for_index, load_index, main, reciprocal_rank_fusion, tokenize)


def chunk(chunk_id: str, group: str, text: str, article: str = "article:1") -> dict:
    return {"id": chunk_id, "source_chunk_id": group, "article_node_id": article,
            "text": text, "breadcrumb": "Luật thử nghiệm > Điều 1",
            "source_segments": [{"block_id": "b000001", "start": 0, "end": 2}],
            "references": [], "cross_reference_context": []}


def write_document(path: Path, chunks: list[dict], *, filename: str = "vb.docx", role: str = "document"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"source": {"filename": filename, "sha256": "source-sha", "role": role},
                                "input_document_sha256": "document-sha", "chunks": chunks},
                               ensure_ascii=False), encoding="utf-8")


class FakeTokenizer:
    def encode(self, text, **kwargs):
        return list(text)


class FakeEncoder:
    tokenizer = FakeTokenizer()
    max_seq_length = 500

    def encode(self, texts, **kwargs):
        vectors = []
        for text in texts:
            if text == "vượt đèn đỏ" or "DENSEVARIANT" in text:
                vectors.append([1.0, 0.0, 0.0])
            elif "LEXICALVARIANT" in text:
                vectors.append([0.0, 1.0, 0.0])
            else:
                vectors.append([0.0, 0.0, 1.0])
        return np.asarray(vectors, dtype=np.float32)


class RankingTests(unittest.TestCase):
    def test_tokenizer_preserves_vietnamese_and_short_legal_labels(self):
        self.assertEqual(tokenize("ĐIỀU 14, điểm A1 và điểm đ"), ["điều", "14", "điểm", "a1", "và", "điểm", "đ"])
        self.assertEqual(tokenize("Điều 14"), tokenize("Điều 14"))

    def test_rrf_uses_rank_not_raw_score(self):
        bm25 = [{"group": "a", "rank": 1, "score": 100, "record_index": 0},
                {"group": "b", "rank": 2, "score": 99, "record_index": 1}]
        dense = [{"group": "b", "rank": 1, "score": 0.9, "record_index": 2},
                 {"group": "a", "rank": 2, "score": 0.1, "record_index": 0}]
        result = reciprocal_rank_fusion(bm25, dense, 60)
        # Equal fused scores: the better dense rank wins, not the ID order.
        self.assertEqual([r["group"] for r in result], ["b", "a"])
        self.assertAlmostEqual(result[0]["score"], 1 / 61 + 1 / 62)
        self.assertAlmostEqual(result[1]["score"], 1 / 61 + 1 / 62)

    def test_rrf_tie_between_single_branch_hits_prefers_dense(self):
        bm25 = [{"group": "a-lexical", "rank": 1, "score": 5.0, "record_index": 0}]
        dense = [{"group": "z-semantic", "rank": 1, "score": 0.8, "record_index": 1}]
        result = reciprocal_rank_fusion(bm25, dense, 60)
        self.assertEqual(result[0]["score"], result[1]["score"])
        self.assertEqual([r["group"] for r in result], ["z-semantic", "a-lexical"])

    def test_filters_appendices_and_rejects_conflicting_variants(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_document(root / "doc/chunks.json", [chunk("a", "same", "Nội dung")])
            write_document(root / "annex/chunks.json", [chunk("b", "b", "Phụ lục")],
                           filename="vb_phu_luc.docx", role="annex")
            records, sources, skipped = load_chunk_records(root)
            self.assertEqual(len(records), 1)
            self.assertEqual(len(sources), 1)
            self.assertEqual(skipped, ["vb_phu_luc.docx"])
            other = chunk("b", "same", "Khác", "article:2")
            write_document(root / "doc/chunks.json", [chunk("a", "same", "Nội dung"), other])
            with self.assertRaisesRegex(ValueError, "không cùng nguồn"):
                load_chunk_records(root)


@unittest.skipUnless(RETRIEVAL_AVAILABLE, "Cần requirements-retrieval.txt")
class IndexIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.input = self.root / "đầu vào" / "chunks.json"
        self.output = self.root / "chỉ mục" / "index"
        write_document(self.input, [
            chunk("source-a", "source", "LEXICALVARIANT người điều khiển vượt đèn đỏ"),
            chunk("source-b", "source", "DENSEVARIANT hành vi liên quan tín hiệu"),
            chunk("other", "other", "Quy định tốc độ xe máy"),
        ])
        self.encoder = FakeEncoder()

    def build(self):
        return build_index(self.input, self.output, model="fake-model", revision="fake-revision", encoder=self.encoder)

    def test_build_load_and_hybrid_groups_variants_with_both_sources(self):
        meta = self.build()
        self.assertEqual((meta["chunks"], meta["source_chunks"]), (3, 2))
        index = load_index(self.output)
        result = index.search("vượt đèn đỏ", top_k=2, encoder=self.encoder)
        first = result["results"][0]
        self.assertEqual(first["source_chunk_id"], "source")
        self.assertEqual(first["scores"]["bm25"]["chunk_id"], "source-a")
        self.assertEqual(first["scores"]["dense"]["chunk_id"], "source-b")
        self.assertEqual({m["chunk"]["id"] for m in first["matches"]}, {"source-a", "source-b"})
        self.assertAlmostEqual(first["score"], 2 / 61)
        self.assertEqual(len({r["source_chunk_id"] for r in result["results"]}), len(result["results"]))

    def test_sparse_empty_query_and_dense_limit_validation(self):
        self.build()
        index = load_index(self.output)
        self.assertEqual(index.search("zqxnonexistent", mode="bm25")["results"], [])
        with self.assertRaisesRegex(ValueError, "candidate-k"):
            index.search("vượt đèn đỏ", top_k=3, candidate_k=2, encoder=self.encoder)
        self.encoder.max_seq_length = 2
        with self.assertRaisesRegex(ValueError, "vượt giới hạn"):
            _encode(self.encoder, ["more than two"], 1)

    def test_changed_chunk_file_is_detected_and_can_be_explicitly_allowed(self):
        self.build()
        self.input.write_text(self.input.read_text(encoding="utf-8") + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "đã thay đổi"):
            load_index(self.output)
        self.assertEqual(len(load_index(self.output, allow_stale=True).records), 3)

    def test_query_encoder_uses_index_revision_and_precision(self):
        self.build()
        index = load_index(self.output)
        with patch("scripts.legal_extractor.retrieval._device_and_precision", return_value=("cpu", "float32")), \
             patch("scripts.legal_extractor.retrieval._load_encoder", return_value=self.encoder) as load:
            self.assertIs(load_encoder_for_index(index), self.encoder)
        load.assert_called_once_with("fake-model", "fake-revision", "cpu", False, "float32")

    def test_cli_json_returns_source_and_reference_metadata(self):
        self.build()
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            status = main(["search", "--index", str(self.output), "--query", "vượt đèn đỏ",
                           "--mode", "bm25", "--top-k", "1", "--json"])
        self.assertEqual(status, 0)
        result = json.loads(stdout.getvalue())
        match = result["results"][0]["matches"][0]
        self.assertEqual(match["source"]["filename"], "vb.docx")
        self.assertEqual(match["chunk"]["source_segments"][0]["block_id"], "b000001")
        self.assertIn("references", match["chunk"])

    def test_cli_json_is_valid_with_a_limited_windows_encoding(self):
        self.build()
        data = io.BytesIO()
        output = io.TextIOWrapper(data, encoding="cp1252")
        with patch.object(sys, "stdout", output):
            status = main(["search", "--index", str(self.output), "--query", "vượt đèn đỏ",
                           "--mode", "bm25", "--top-k", "1", "--json"])
            output.flush()
        self.assertEqual(status, 0)
        result = json.loads(data.getvalue().decode("ascii"))
        self.assertEqual(result["query"], "vượt đèn đỏ")
        output.close()

    def test_corrupted_index_is_rejected_before_loading(self):
        meta = self.build()
        file = self.output / meta["generation"] / "records.json"
        file.write_bytes(file.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "không khớp hash"):
            load_index(self.output)

    def test_failed_rebuild_does_not_replace_previous_index(self):
        self.build()
        pointer = (self.output / "current.json").read_bytes()
        with patch("bm25s.BM25.save", side_effect=OSError("simulated failure")):
            with self.assertRaisesRegex(OSError, "simulated failure"):
                self.build()
        self.assertEqual((self.output / "current.json").read_bytes(), pointer)
        self.assertEqual(len(load_index(self.output).records), 3)

    def test_reuses_only_exact_text_with_matching_model_configuration(self):
        self.build()
        new_input = self.root / "new" / "chunks.json"
        previous = json.loads(self.input.read_text(encoding="utf-8"))["chunks"]
        write_document(new_input, previous + [chunk("new", "new", "Nội dung mới")])
        with patch.object(self.encoder, "encode", wraps=self.encoder.encode) as encode:
            meta = build_index(new_input, self.root / "new_index", model="fake-model", revision="fake-revision",
                               reuse_index=self.output, encoder=self.encoder)
        self.assertEqual(meta["reused_embeddings"], 3)
        self.assertEqual(encode.call_args.args[0], ["Nội dung mới"])
        with self.assertRaisesRegex(ValueError, "không cùng model"):
            build_index(new_input, self.root / "bad_index", model="different-model", revision="fake-revision",
                        reuse_index=self.output, encoder=self.encoder)

    def test_bm25_on_real_law36_chunks(self):
        source = Path("data/strucchunks/luat_36_2024_qh15_v1/chunks.json")
        if not source.exists():
            self.skipTest("Không có chunk Luật 36")
        records, _, _ = load_chunk_records(source)
        sparse = bm25s.BM25()
        sparse.index([tokenize(record["chunk"]["text"]) for record in records], show_progress=False)
        index = HybridIndex(records, sparse, None, {})
        result = index.search("Nhường đường tại nơi đường giao nhau", mode="bm25", top_k=1)
        self.assertEqual(result["results"][0]["matches"][0]["chunk"]["article_node_id"], "article:22")


if __name__ == "__main__":
    unittest.main()
