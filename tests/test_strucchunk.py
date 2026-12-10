from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.legal_extractor.references import extract_references
from scripts.legal_extractor.structure import build_structure
from scripts.strucchunk import StructureChunker
from scripts.strucchunk.__main__ import main


def document(lines: list[str]) -> dict:
    blocks = [{"id": f"b{i:06d}", "type": "paragraph", "text": text,
               "numbering": None, "images": []} for i, text in enumerate(lines)]
    doc = {"source": {"filename": "sample.docx", "sha256": "example", "format": "docx"},
           "metadata": {"type": "LUẬT", "number": "1/2024/QH15"}, "blocks": blocks}
    doc["structure"] = build_structure(doc)
    doc["references"] = extract_references(doc, doc["structure"])
    return doc


class StructureChunkerTests(unittest.TestCase):
    def setUp(self):
        self.doc = document([
            "Chương I", "QUY ĐỊNH CHUNG", "Điều 1. Nguồn",
            "1. Theo khoản 1 Điều 2 và khoản 1 Điều 3.",
            "2. Cũng áp dụng khoản 1 Điều 2.",
            "Điều 2. Đích hai", "1. Nội dung nguyên văn của điều hai.",
            "Điều 3. Đích ba", "1. Nội dung nguyên văn của điều ba.",
        ])

    def test_breadcrumb_and_deduplicated_target_excerpt_with_provenance(self):
        result = StructureChunker(self.doc, max_cross_refs=1, excerpt_chars=15, context_variants=True).chunk()
        source = next(c for c in result["chunks"] if c["article_node_id"] == "article:1")
        self.assertIn("LUẬT 1/2024/QH15 > Chương I: QUY ĐỊNH CHUNG > Điều 1: Nguồn", source["breadcrumb"])
        self.assertEqual(len(source["references"]), 3)
        self.assertEqual(len(source["cross_reference_context"]), 1)
        context = source["cross_reference_context"][0]
        self.assertEqual(context["target_node_id"], "article:2/clause:1")
        self.assertTrue(context["truncated"])
        self.assertEqual(context["excerpt"], "1. Nội dung ngu")
        views = [c for c in result["chunks"] if c["source_chunk_id"] == source["source_chunk_id"]]
        self.assertEqual([c["context_variant_index"] for c in views], [0, 1])
        self.assertEqual([c["cross_reference_context"][0]["target_node_id"] for c in views],
                         ["article:2/clause:1", "article:3/clause:1"])
        self.assertEqual(views[0]["source_segments"], views[1]["source_segments"])
        self.assertNotEqual(views[0]["id"], views[1]["id"])
        self.assertEqual(result["summary"]["target_occurrences"], {"excerpt_added": 3})
        segment = context["source_segments"][0]
        block = next(b for b in self.doc["blocks"] if b["id"] == segment["block_id"])
        self.assertEqual(block["text"][segment["start"]:segment["end"]], context["excerpt"])

    def test_default_truncates_to_max_cross_refs_without_extra_views(self):
        result = StructureChunker(self.doc, max_cross_refs=1).chunk()
        views = [c for c in result["chunks"] if c["article_node_id"] == "article:1"]
        self.assertEqual(len(views), 1)
        self.assertEqual([c["target_node_id"] for c in views[0]["cross_reference_context"]], ["article:2/clause:1"])
        self.assertEqual(result["summary"]["extra_context_views"], 0)
        self.assertEqual(result["summary"]["target_occurrences"], {"excerpt_added": 2, "not_in_context": 1})
        self.assertFalse(result["config"]["context_variants"])

    def test_excerpt_uses_short_label_and_keeps_breadcrumb_as_metadata(self):
        chunk = next(c for c in StructureChunker(self.doc).chunk()["chunks"] if c["article_node_id"] == "article:1")
        context = chunk["cross_reference_context"][0]
        self.assertEqual(context["target_label"], "Điều 2 khoản 1")
        self.assertIn("\n- Điều 2 khoản 1: 1. Nội dung nguyên văn của điều hai.", chunk["text"])
        self.assertNotIn(context["target_breadcrumb"], chunk["text"])
        self.assertIn("Điều 2: Đích hai", context["target_breadcrumb"])

    def test_only_rule_resolved_internal_links_expand(self):
        refs = self.doc["references"]
        refs[0]["scope"] = "external_context"
        refs[1]["status"] = "unresolved"
        refs[2]["status"] = "resolved_by_llm"
        chunk = next(c for c in StructureChunker(self.doc).chunk()["chunks"] if c["article_node_id"] == "article:1")
        self.assertEqual(len(chunk["references"]), 3)
        self.assertEqual(chunk["cross_reference_context"], [])

    def test_zero_context_limit_retains_references_for_comparison(self):
        result = StructureChunker(self.doc, max_cross_refs=0).chunk()
        chunk = next(c for c in result["chunks"] if c["article_node_id"] == "article:1")
        self.assertEqual(len(chunk["references"]), 3)
        self.assertEqual(chunk["cross_reference_context"], [])
        self.assertEqual(result["summary"]["target_occurrences"], {"not_in_context": 3})

    def test_context_views_cover_long_lists_without_bloating_each_view(self):
        source = "1. Theo " + "; ".join(f"khoản 1 Điều {n}" for n in range(2, 7)) + "."
        lines = ["Điều 1. Nguồn", source]
        for number in range(2, 7):
            lines.extend([f"Điều {number}. " + "Tiêu đề dài " * 12, "1. " + "Nội dung đích. " * 12])
        result = StructureChunker(document(lines), chunk_size=128, context_variants=True).chunk()
        views = [c for c in result["chunks"] if c["article_node_id"] == "article:1"
                 and c["cross_reference_context"]]
        found = {context["target_node_id"] for view in views for context in view["cross_reference_context"]}
        self.assertEqual(found, {f"article:{number}/clause:1" for number in range(2, 7)})
        self.assertGreater(len(views), 1)
        self.assertTrue(all(len(view["cross_reference_context"]) <= 3 for view in views))
        self.assertTrue(all(len(view["text"]) <= 128 * 4 * 1.5 for view in views))
        self.assertNotIn("not_in_context", result["summary"]["target_occurrences"])

    def test_external_links_and_annex_targets_are_not_expanded(self):
        self.doc["references"][0]["scope"] = "external"
        self.doc["references"][0]["status"] = "external"
        self.doc["references"][1]["target_ids"] = ["annex:I"]
        self.doc["structure"]["nodes"].append({"id": "annex:I", "kind": "annex", "number": "I",
                                                  "parent_id": "document", "title": "", "block_ids": []})
        self.doc["references"][2]["status"] = "ambiguous"
        chunk = next(c for c in StructureChunker(self.doc).chunk()["chunks"] if c["article_node_id"] == "article:1")
        self.assertEqual(chunk["cross_reference_context"], [])

    def test_splitting_preserves_citation_spans_and_all_source_characters(self):
        long_text = "1. " + "Quy định rất dài về việc chấp hành. " * 40 + "Theo khoản 1 Điều 2. " + "Nội dung khác. " * 40
        doc = document(["Điều 1. Nguồn", long_text, "Điều 2. Đích", "1. Nội dung đích."])
        chunks = [c for c in StructureChunker(doc, chunk_size=64).chunk()["chunks"]
                  if c["article_node_id"] == "article:1"]
        self.assertGreater(len(chunks), 1)
        covered = set()
        for chunk in chunks:
            for segment in chunk["source_segments"]:
                if segment["block_id"] == "b000001":
                    covered.update(range(segment["start"], segment["end"]))
            for ref in chunk["references"]:
                source = next(b["text"] for b in doc["blocks"] if b["id"] == ref["source_block_id"])
                self.assertEqual(source[ref["span"]["start"]:ref["span"]["end"]], ref["text"])
        self.assertEqual(covered, set(range(len(long_text))))
        continuations = [c for c in chunks if c["source_segments"][0]["block_id"] == "b000001"
                         and c["source_segments"][0]["start"] > 0]
        self.assertTrue(continuations)
        self.assertTrue(all(c["start_location"] == "khoản 1" for c in continuations))
        self.assertTrue(all("[Bắt đầu tại khoản 1]" in c["text"] for c in continuations))
        containing = [c for c in chunks if any(r["text"] == "khoản 1 Điều 2" for r in c["references"])]
        self.assertTrue(containing)
        self.assertTrue(all(c["cross_reference_context"][0]["target_node_id"] == "article:2/clause:1" for c in containing))

    def test_same_article_target_is_only_added_when_not_in_chunk(self):
        short = document(["Điều 1. Quy định", "1. Văn bản đích.", "2. Theo khoản 1 Điều này."])
        result = StructureChunker(short).chunk()["chunks"]
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["cross_reference_context"], [])
        long = document(["Điều 1. Quy định", "1. Văn bản đích.",
                         "2. " + "Nội dung dài. " * 100 + "Theo khoản 1 Điều này."])
        chunks = StructureChunker(long, chunk_size=64).chunk()["chunks"]
        cited = next(c for c in chunks if any(r["text"] == "khoản 1 Điều này" for r in c["references"]))
        self.assertEqual(cited["cross_reference_context"][0]["target_node_id"], "article:1/clause:1")

    def test_shared_article_context_survives_splitting(self):
        source = "1. Theo " + "; ".join(["khoản 1"] * 50) + " Điều 2."
        doc = document(["Điều 1. Nguồn", source, "Điều 2. Đích", "1. Nội dung đích."])
        chunks = [c for c in StructureChunker(doc, chunk_size=64).chunk()["chunks"]
                  if c["article_node_id"] == "article:1"]
        copied = [context for chunk in chunks for context in chunk["article_context"]]
        self.assertTrue(copied)
        for context in copied:
            span = context["span"]
            self.assertEqual(source[span["start"]:span["end"]], context["text"])
            self.assertEqual(context["text"], "Điều 2")
            self.assertTrue(context["reference_ids"])

    def test_long_citation_is_not_cut_even_if_it_exceeds_the_limit(self):
        citation = "các khoản " + ", ".join(str(i) for i in range(1, 120)) + " Điều 2"
        doc = document(["Điều 1. Nguồn", "1. Theo " + citation + ".", "Điều 2. Đích", "1. Nội dung."])
        refs = [r for r in doc["references"] if r["text"] == citation]
        self.assertEqual(len(refs), 1)
        chunks = StructureChunker(doc, chunk_size=64).chunk()["chunks"]
        self.assertTrue(any(any(r["id"] == refs[0]["id"] for r in c["references"]) for c in chunks))
        self.assertTrue(any(c["estimated_tokens"] > 64 * 1.5 for c in chunks))

    def test_overlapping_protected_spans_are_not_split(self):
        source = "1. " + "x" * 180
        doc = document(["Điều 1. Nguồn", source])
        doc["references"] = [
            {"id": f"ref:{i}", "source_node_id": "article:1/clause:1", "source_block_id": "b000001",
             "span": {"start": start, "end": end}, "text": source[start:end], "scope": "unknown",
             "status": "unresolved", "target_ids": [], "reason": "test"}
            for i, (start, end) in enumerate(((5, 90), (80, 130)), 1)
        ]
        chunks = StructureChunker(doc, chunk_size=32).chunk()["chunks"]
        found = {r["id"] for chunk in chunks for r in chunk["references"]}
        self.assertEqual(found, {"ref:1", "ref:2"})
        for chunk in chunks:
            for segment in chunk["source_segments"]:
                if segment["block_id"] == "b000001":
                    self.assertFalse(any(start < segment["end"] < end for start, end in ((5, 90), (80, 130))))

    def test_auto_number_label_is_displayed_without_modifying_source(self):
        doc = document(["Điều 1. Quy định", "1. Nội dung."])
        para = doc["blocks"][1]
        para["text"] = "Nội dung."
        para["numbering"] = {"label": "1."}
        chunk = StructureChunker(doc).chunk()["chunks"][0]
        self.assertIn("1. Nội dung.", chunk["text"])
        self.assertEqual(para["text"], "Nội dung.")
        self.assertEqual(chunk["source_segments"][-1]["end"], len(para["text"]))

    def test_excerpt_shows_auto_number_label_with_source_offsets(self):
        para = self.doc["blocks"][6]
        para["text"] = "Nội dung nguyên văn của điều hai."
        para["numbering"] = {"label": "1."}
        chunk = next(c for c in StructureChunker(self.doc, excerpt_chars=12).chunk()["chunks"]
                     if c["article_node_id"] == "article:1")
        context = chunk["cross_reference_context"][0]
        self.assertEqual(context["target_node_id"], "article:2/clause:1")
        self.assertEqual(context["excerpt"], "1. Nội dung ")
        self.assertTrue(context["truncated"])
        self.assertEqual(context["source_segments"], [{"block_id": para["id"], "start": 0, "end": 9}])
        self.assertEqual(para["text"], "Nội dung nguyên văn của điều hai.")

    def test_rejects_reference_span_or_target_that_no_longer_matches_input(self):
        self.doc["references"][0]["span"]["start"] += 1
        with self.assertRaisesRegex(ValueError, "không khớp"):
            StructureChunker(self.doc)
        self.doc["references"][0]["span"]["start"] -= 1
        self.doc["references"][0]["target_ids"] = ["article:999"]
        with self.assertRaisesRegex(ValueError, "không tồn tại"):
            StructureChunker(self.doc)

    def test_structural_split_keeps_clauses_whole_and_repeats_lead_in(self):
        points = [f"{c}) Hành vi vi phạm thứ {c} " + "rất dài dòng " * 8 + "." for c in "abcdefgh"]
        doc = document(["Điều 1. Xử phạt",
                        "1. Phạt tiền từ 100.000 đồng đến 200.000 đồng đối với hành vi sau đây:", *points,
                        "2. Phạt cảnh cáo đối với người vi phạm lần đầu.",
                        "3. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với hành vi tái phạm."])
        chunks = StructureChunker(doc, chunk_size=128).chunk()["chunks"]
        self.assertGreater(len(chunks), 2)
        clause1 = [c for c in chunks if c["start_location"].startswith("khoản 1")]
        self.assertGreater(len(clause1), 1)
        for chunk in clause1:
            self.assertIn("100.000 đồng đến 200.000 đồng", chunk["text"])
        later = clause1[1:]
        self.assertTrue(all(c["repeated_lead_in"] and "điểm" in c["start_location"] for c in later))
        self.assertTrue(all(len(c["text"]) <= 128 * 4 for c in chunks))
        # points are never cut, and no point is duplicated across chunks
        seen = [s["block_id"] for c in chunks for s in c["source_segments"] if not s.get("repeated_lead_in")]
        self.assertEqual(len(seen), len(set(seen)))
        self.assertEqual(set(seen), {b["id"] for b in doc["blocks"]})
        # short clauses 2 and 3 are packed together, whole
        tail = chunks[-1]
        self.assertIn("Phạt cảnh cáo", tail["text"])
        self.assertIn("tái phạm", tail["text"])
        self.assertNotIn("100.000", tail["text"])
        length = StructureChunker(doc, chunk_size=128, split_strategy="length").chunk()
        self.assertEqual(length["config"]["split_strategy"], "length")
        self.assertFalse(any(c["repeated_lead_in"] for c in length["chunks"]))

    def test_rejects_unknown_split_strategy(self):
        with self.assertRaises(ValueError):
            StructureChunker(self.doc, split_strategy="khoan")

    def test_separate_cli_output_and_input_overwrite_guard(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "extracted" / "sample"
            source.mkdir(parents=True)
            (source / "document.json").write_text(json.dumps(self.doc, ensure_ascii=False), encoding="utf-8")
            output = root / "chunks"
            self.assertEqual(main(["--input", str(source.parent), "--output", str(output)]), 0)
            result = json.loads((output / "sample" / "chunks.json").read_text(encoding="utf-8"))
            self.assertEqual(result["source"]["sha256"], "example")
            self.assertEqual(main(["--input", str(source.parent), "--output", str(source.parent)]), 2)
            self.assertTrue((source / "document.json").exists())


if __name__ == "__main__":
    unittest.main()
