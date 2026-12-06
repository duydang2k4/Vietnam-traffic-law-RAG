from __future__ import annotations

import json
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.legal_kg.evaluate import evaluate, matches_at_depth
from scripts.legal_kg.__main__ import main
from scripts.legal_kg.graph import Graph, build_corpus, build_graph, expand, sentence_spans
from scripts.legal_kg.retrieval import BGE_MODEL, KGIndex, build_artifacts, build_dense, load_artifacts, load_dense


def fixture(path: Path) -> Path:
    texts = ["Điều 1. Quy tắc", "1. Nguyên tắc áp dụng:", "a) Tuân thủ Điều 2.",
             "b) Đội mũ bảo hiểm.", "2. Áp dụng điểm a khoản 1 Điều này. Nội dung khác.",
             "Điều 2. Quy định khác", "Nội dung Điều 2. Một nội dung khác."]
    blocks = [{"id": f"b{i}", "type": "paragraph", "text": text, "numbering": None}
              for i, text in enumerate(texts)]
    raw = [("document", "document", None, None, None), ("article:1", "article", "1", "document", "b0"),
           ("article:1/clause:1", "clause", "1", "article:1", "b1"),
           ("article:1/clause:1/point:a", "point", "a", "article:1/clause:1", "b2"),
           ("article:1/clause:1/point:b", "point", "b", "article:1/clause:1", "b3"),
           ("article:1/clause:2", "clause", "2", "article:1", "b4"),
           ("article:2", "article", "2", "document", "b5")]
    nodes = [{"id": i, "kind": kind, "number": number, "parent_id": parent,
              "heading_block_id": heading, "title": "", "block_ids": []}
             for i, kind, number, parent, heading in raw]
    owners = dict(zip([f"b{i}" for i in range(7)],
                      ["article:1", "article:1/clause:1", "article:1/clause:1/point:a",
                       "article:1/clause:1/point:b", "article:1/clause:2", "article:2", "article:2"]))

    def ref(number, block, value, target, status="resolved"):
        start = texts[block].index(value)
        return {"id": f"ref:{number}", "source_block_id": f"b{block}",
                "span": {"start": start, "end": start + len(value)}, "text": value,
                "scope": "internal_explicit", "status": status, "target_ids": [target]}

    document = {"source": {"filename": "law.docx", "sha256": "abc", "role": "document"},
                "metadata": {"type": "Luật", "number": "1/2024/QH15"}, "blocks": blocks,
                "structure": {"nodes": nodes, "block_owners": owners},
                "references": [ref(1, 2, "Điều 2", "article:2"),
                               ref(2, 4, "điểm a khoản 1 Điều này", "article:1/clause:1/point:a"),
                               ref(3, 3, "Đội mũ", "article:2", status="ambiguous")]}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(document, ensure_ascii=False), encoding="utf-8")
    return path


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = fixture(self.root / "extracted" / "doc" / "document.json")
        self.graph = Graph(build_graph(self.source))

    def test_every_level_covers_each_source_sentence_once_with_fallback(self):
        self.assertEqual(self.graph.nodes["legal_kg_root"]["kind"], "root")
        self.assertIn("law.docx::document", self.graph.children["legal_kg_root"])
        expected = {n for n, item in self.graph.nodes.items() if item["kind"] == "sentence"}
        self.assertGreater(len(expected), 4)
        for level in ("article", "clause", "point", "sentence", "naive100w"):
            corpus = build_corpus(self.graph, level)
            members = [s for chunk in corpus for s in chunk["member_sentence_ids"]]
            self.assertEqual(set(members), expected, level)
            self.assertEqual(len(members), len(set(members)), level)
        clause_corpus = build_corpus(self.graph, "clause")
        self.assertTrue(any(c["node_id"] == "law.docx::article:2" for c in clause_corpus))
        self.assertEqual(expand(self.graph, build_corpus(self.graph, "naive100w")[0], "combined"), [])

    def test_sentence_offsets_references_and_one_hop_are_precise(self):
        corpus = build_corpus(self.graph, "sentence")
        base = next(c for c in corpus if "Áp dụng điểm a" in c["text"])
        cited = expand(self.graph, base, "cited")
        self.assertEqual([e["node_id"] for e in cited], ["law.docx::article:1/clause:1/point:a"])
        self.assertNotIn("law.docx::article:2", [e["node_id"] for e in cited])
        parent = expand(self.graph, base, "parent")
        self.assertEqual(parent[0]["node_id"], "law.docx::article:1/clause:2")
        self.assertIn("Nội dung khác", parent[0]["text"])
        later = next(c for c in corpus if c["node_id"].endswith("clause:2/sentence:2"))
        self.assertEqual(expand(self.graph, later, "cited"), [])
        self.assertEqual(self.graph.data["stats"]["excluded_references"], 1)
        original = json.loads(self.source.read_text(encoding="utf-8"))
        paragraphs = {b["id"]: b["text"] for b in original["blocks"]}
        for chunk in corpus:
            for segment in chunk["source_segments"]:
                text = paragraphs[segment["block_id"]][segment["start"]:segment["end"]]
                self.assertIn(text, chunk["text"])

    def test_only_rule_resolution_decides_citation_edges(self):
        # Leftover LLM review metadata must not drop a link the rules resolved.
        doc = json.loads(self.source.read_text(encoding="utf-8"))
        doc["references"][1]["verification"] = {"outcome": "disputed", "review_required": True}
        self.source.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        graph = Graph(build_graph(self.source))
        chunk = next(c for c in build_corpus(graph, "sentence") if "Áp dụng điểm a" in c["text"])
        self.assertNotEqual(expand(graph, chunk, "cited"), [])
        doc["references"][1]["status"] = "ambiguous"
        self.source.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        graph = Graph(build_graph(self.source))
        chunk = next(c for c in build_corpus(graph, "sentence") if "Áp dụng điểm a" in c["text"])
        self.assertEqual(expand(graph, chunk, "cited"), [])

    def test_inconsistent_resolved_reference_is_rejected(self):
        doc = json.loads(self.source.read_text(encoding="utf-8"))
        doc["references"][1]["target_ids"] = ["article:999"]
        self.source.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Đích dẫn chiếu nội bộ không hợp lệ"):
            build_graph(self.source)

    def test_word_numbering_does_not_shift_original_offsets(self):
        doc = json.loads(self.source.read_text(encoding="utf-8"))
        doc["blocks"][3]["text"] = "Đội mũ bảo hiểm."
        doc["blocks"][3]["numbering"] = {"label": "b)"}
        ref = doc["references"][2]
        ref["span"] = {"start": 0, "end": len(ref["text"])}
        self.source.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        graph = Graph(build_graph(self.source))
        chunk = next(c for c in build_corpus(graph, "point") if c["node_id"].endswith("point:b"))
        self.assertIn("b) Đội mũ bảo hiểm.", chunk["text"])
        segment = next(s for s in chunk["source_segments"] if s["block_id"] == "b3")
        self.assertEqual(doc["blocks"][3]["text"][segment["start"]:segment["end"]], "Đội mũ bảo hiểm.")

    def test_point_chunks_keep_clause_lead_in_without_claiming_siblings(self):
        corpus = build_corpus(self.graph, "point")
        chunk = next(c for c in corpus if c["node_id"].endswith("point:a"))
        self.assertIn("Nguyên tắc áp dụng", chunk["text"])
        self.assertIn("Tuân thủ", chunk["text"])
        self.assertNotIn("Đội mũ", chunk["text"])
        self.assertFalse(any(c["point"] == "b" for c in chunk["citations"]))

    def test_split_keeps_numbering_and_protected_reference(self):
        text = "1. Điểm a. Nội dung tiếp. Câu cuối."
        protected = [(text.index("Điểm"), text.index("Nội"))]
        spans = sentence_spans(text, protected)
        self.assertTrue(text[spans[0][0]:spans[0][1]].startswith("1. Điểm a."))
        self.assertEqual(len(spans), 2)

    def test_mixed_missing_hierarchy_never_drops_direct_points(self):
        graph = Graph({"documents": {}, "edges": [
            {"source": "a", "target": "p", "relation": "has_point"},
            {"source": "a", "target": "c", "relation": "has_clause"},
            {"source": "p", "target": "s1", "relation": "has_sentence"},
            {"source": "c", "target": "s2", "relation": "has_sentence"}],
            "nodes": {
                "a": {"id": "a", "document": "d", "kind": "article", "number": "1", "parent": None},
                "p": {"id": "p", "document": "d", "kind": "point", "number": "a", "parent": "a"},
                "c": {"id": "c", "document": "d", "kind": "clause", "number": "1", "parent": "a"},
                "s1": {"id": "s1", "document": "d", "kind": "sentence", "number": "1", "parent": "p",
                       "text": "Điểm trực tiếp.", "segment": {"block_id": "b1", "start": 0, "end": 14}, "order": 0},
                "s2": {"id": "s2", "document": "d", "kind": "sentence", "number": "1", "parent": "c",
                       "text": "Khoản một.", "segment": {"block_id": "b2", "start": 0, "end": 10}, "order": 1}}})
        for level in ("clause", "point", "sentence"):
            chunks = build_corpus(graph, level)
            self.assertEqual({s for c in chunks for s in c["member_sentence_ids"]}, {"s1", "s2"})


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = fixture(self.root / "extracted" / "doc" / "document.json")
        self.output = self.root / "kg"
        build_artifacts(self.source, self.output, ["sentence", "point"])

    def test_bm25_and_evaluation(self):
        graph, corpus = load_artifacts(self.output, "sentence")
        index = KGIndex(graph, corpus)
        hit = index.search("đội mũ bảo hiểm", mode="bm25", top_k=1, expansion="parent")
        self.assertEqual(hit["results"][0]["citation"]["point"], "b")
        self.assertTrue(hit["results"][0]["chunk"]["source_segments"])
        question = {"question": "đội mũ bảo hiểm", "gold_citations": [
            {"document": "law.docx", "article": "1", "clause": "1", "point": "b", "sentence": None}] * 2}
        report = evaluate(index, [question], retrieval_mode="bm25", top_k=1)
        self.assertEqual(report["metrics"]["base"]["point"]["recall"], 1.0)
        self.assertEqual(report["metrics"]["base"]["point"]["gold"], 1)
        self.assertAlmostEqual(report["metrics"]["base"]["point"]["toer"],
                               1000.0 / report["mean_chunk_words"])
        self.assertIsNone(report["metrics"]["base"]["sentence"]["recall"])
        self.assertGreaterEqual(report["charged_mean_words"]["parent"], report["mean_chunk_words"])

    def test_stale_graph_corpus_and_source_are_rejected(self):
        self.source.write_text(self.source.read_text(encoding="utf-8") + " ", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "đã thay đổi"):
            load_artifacts(self.output, "sentence")
        load_artifacts(self.output, "sentence", allow_stale=True)
        corpus = self.output / "corpus-point.json"
        corpus.write_text(corpus.read_text(encoding="utf-8") + " ", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "không khớp"):
            load_artifacts(self.output, "point", allow_stale=True)

    def test_graph_only_change_reuses_unchanged_dense_corpus(self):
        try:
            import numpy as np
            import faiss  # noqa: F401
        except ImportError:
            self.skipTest("Cần numpy và faiss")

        class FakeEncoder:
            def encode(self, texts, **kwargs):
                return np.asarray([[1.0, 0.0] for _ in texts], dtype="float32")

        build_dense(self.output, "sentence", model="fake", encoder=FakeEncoder())
        doc = json.loads(self.source.read_text(encoding="utf-8"))
        doc["references"][0]["status"] = "ambiguous"
        self.source.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        result = build_artifacts(self.source, self.output, ["sentence"])
        self.assertEqual(result["reused_dense_levels"], ["sentence"])
        load_artifacts(self.output, "sentence")
        load_dense(self.output, "sentence")
        doc["blocks"][6]["text"] += " Bổ sung."
        self.source.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        result = build_artifacts(self.source, self.output, ["sentence"])
        self.assertEqual(result["reused_dense_levels"], [])
        with self.assertRaisesRegex(ValueError, "không khớp"):
            load_dense(self.output, "sentence")

    def test_dense_index_and_query_with_fake_encoder(self):
        try:
            import numpy as np
            import faiss  # noqa: F401
        except ImportError:
            self.skipTest("Cần numpy và faiss")

        class FakeEncoder:
            def encode(self, texts, **kwargs):
                return np.asarray([[1.0, 0.0] if "mũ bảo hiểm" in text else [0.0, 1.0]
                                   for text in texts], dtype="float32")

        encoder = FakeEncoder()
        meta = build_dense(self.output, "sentence", backend="sentence-transformers", model="fake",
                           revision="test", batch_size=2, encoder=encoder)
        graph, corpus = load_artifacts(self.output, "sentence")
        dense, loaded = load_dense(self.output, "sentence")
        self.assertEqual(meta["chunks"], len(corpus))
        result = KGIndex(graph, corpus, dense=dense, encoder=encoder, metadata=loaded).search("mũ bảo hiểm")
        self.assertEqual(result["results"][0]["citation"]["point"], "b")
        pointer = (self.output / "dense-sentence.json").read_bytes()
        with patch("scripts.legal_kg.retrieval._write_json", side_effect=OSError("simulated failure")):
            with self.assertRaisesRegex(OSError, "simulated failure"):
                build_dense(self.output, "sentence", backend="sentence-transformers", model="fake",
                            revision="test", batch_size=2, encoder=encoder)
        self.assertEqual((self.output / "dense-sentence.json").read_bytes(), pointer)
        load_dense(self.output, "sentence")
        with (self.output / meta["index_file"]).open("ab") as stream:
            stream.write(b"corrupt")
        with self.assertRaisesRegex(ValueError, "không khớp"):
            load_dense(self.output, "sentence")

    def test_depth_matching_is_strict_and_document_aware(self):
        gold = {"document": "a", "article": "1", "clause": "2", "point": "a"}
        broad = {"document": "a", "article": "1", "clause": None, "point": None}
        self.assertTrue(matches_at_depth(gold, broad, "article"))
        self.assertFalse(matches_at_depth(gold, broad, "clause"))
        self.assertTrue(matches_at_depth(gold, broad, "clause", matching="prefix"))
        self.assertFalse(matches_at_depth(gold, {**gold, "document": "b"}, "article"))
        self.assertFalse(matches_at_depth(gold, {**gold, "point": "b"}, "point"))

    def test_cli_defaults_to_offline_bge_not_kalm(self):
        with patch("scripts.legal_kg.__main__.build_dense", return_value={}) as build, \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(["index", "--dir", str(self.output)]), 0)
        self.assertEqual(build.call_args.kwargs["backend"], "sentence-transformers")
        self.assertEqual(build.call_args.kwargs["model"], BGE_MODEL)
        self.assertFalse(build.call_args.kwargs["download"])


if __name__ == "__main__":
    unittest.main()
