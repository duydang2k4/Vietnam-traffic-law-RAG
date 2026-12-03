from __future__ import annotations

import unittest

from scripts.legal_extractor.evaluate import score_question
from scripts.legal_extractor.retrieval import HybridIndex

SOURCE = {"filename": "vb.docx"}


def record(chunk_id, article, segments, references=(), variant=0):
    return {"source": SOURCE, "input_document_sha256": "x", "chunks_file": "x",
            "chunk": {"id": chunk_id, "source_chunk_id": chunk_id.split("::context")[0], "article_node_id": article,
                      "context_variant_index": variant, "text": chunk_id, "breadcrumb": "",
                      "source_segments": [{"block_id": b, "start": 0, "end": 1, "source_node_id": n}
                                          for b, n in segments],
                      "references": list(references), "cross_reference_context": []}}


def ref(ref_id, targets, status="resolved", scope="internal_explicit", verification=None):
    return {"id": ref_id, "text": "khoản 1 Điều 2", "status": status, "scope": scope,
            "target_ids": targets, "verification": verification or {}}


class ReferenceExpansionTests(unittest.TestCase):
    def setUp(self):
        self.index = HybridIndex([
            record("vb::a1::0", "article:1", [("b1", "article:1/clause:1"), ("b2", "article:1/clause:2")],
                   [ref("r1", ["article:2/clause:1"]), ref("r2", ["article:1/clause:2"]),
                    ref("r3", ["article:3"], status="ambiguous"),
                    ref("r4", ["article:3"], verification={"review_required": True})]),
            record("vb::a2::0", "article:2", [("b3", "article:2"), ("b4", "article:2/clause:1")]),
            record("vb::a2::0::context:0001", "article:2", [("b3", "article:2"), ("b4", "article:2/clause:1")],
                   variant=1),
            record("vb::a3::0", "article:3", [("b5", "article:3/clause:1")]),
        ], None, None, {})

    def test_expands_eligible_targets_in_other_chunks_only(self):
        expansions = self.index.reference_expansions(0, 5)
        self.assertEqual([e["target_node_id"] for e in expansions], ["article:2/clause:1"])
        # Context variants are not returned twice; same-chunk and unreviewed targets are skipped.
        self.assertEqual(expansions[0]["chunk_ids"], ["vb::a2::0"])

    def test_parent_node_target_finds_chunks_of_children(self):
        self.index.records[0]["chunk"]["references"] = [ref("r5", ["article:3"])]
        self.assertEqual(self.index.reference_expansions(0, 5)[0]["chunk_ids"], ["vb::a3::0"])

    def test_limit_zero_disables_expansion(self):
        self.assertEqual(self.index.reference_expansions(0, 0), [])


class ScoringTests(unittest.TestCase):
    def test_block_and_article_labels_score_with_and_without_expansions(self):
        question = {"document": {"id": "vb"}, "gold_source_block_ids": ["b1"],
                    "gold_evidence": [{"block_ids": ["b4"]}],
                    "gold_target_articles": [["vb", "article:2"]]}
        source = record("vb::a1::0", "article:1", [("b1", "article:1/clause:1")])
        target = record("vb::a2::0", "article:2", [("b4", "article:2/clause:1")])
        results = [{"matches": [{"source": SOURCE, "chunk": source["chunk"]}],
                    "reference_expansions": [{"chunks": [target["chunk"]]}]}]
        plain = score_question(question, results, False)
        expanded = score_question(question, results, True)
        self.assertTrue(plain["source@1"])
        self.assertFalse(plain["targets_all@1"])
        self.assertFalse(plain["articles_all@1"])
        self.assertTrue(expanded["targets_all@1"])
        self.assertTrue(expanded["articles_all@1"])
        self.assertEqual(expanded["target_recall@10"], 1.0)


if __name__ == "__main__":
    unittest.main()
