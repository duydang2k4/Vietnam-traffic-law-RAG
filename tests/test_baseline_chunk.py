from __future__ import annotations

import unittest

from scripts.legal_extractor.baseline_chunk import fixed_chunks
from tests.test_strucchunk import document


class FixedChunkTests(unittest.TestCase):
    def test_covers_each_article_character_once_with_source_offsets(self):
        doc = document(["Chương I", "QUY ĐỊNH CHUNG", "Điều 1. Nguồn", "1. " + "Nội dung một. " * 10,
                        "Điều 2. Đích", "1. " + "Nội dung hai. " * 10])
        result = fixed_chunks(doc, 50)
        blocks = {b["id"]: b["text"] for b in doc["blocks"]}
        covered = {}
        for chunk in result["chunks"]:
            self.assertLessEqual(len(chunk["text"]), 50)
            self.assertEqual(chunk["references"], [])
            for s in chunk["source_segments"]:
                self.assertIn(blocks[s["block_id"]][s["start"]:s["end"]], chunk["text"])
                for i in range(s["start"], s["end"]):
                    covered[(s["block_id"], i)] = covered.get((s["block_id"], i), 0) + 1
        article_blocks = ["b000002", "b000003", "b000004", "b000005"]
        expected = {(b, i) for b in article_blocks for i in range(len(blocks[b]))}
        self.assertEqual(set(covered), expected)
        self.assertTrue(all(v == 1 for v in covered.values()))
        # Chapter headings are outside articles and are not indexed, as in StrucChunk.
        self.assertNotIn("b000000", {b for b, _ in covered})
        spans = [c for c in result["chunks"] if {s["source_node_id"].split("/")[0] for s in c["source_segments"]}
                 == {"article:1", "article:2"}]
        self.assertTrue(spans)


if __name__ == "__main__":
    unittest.main()
