from __future__ import annotations

import json
import hashlib
import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError
from xml.sax.saxutils import escape
from zipfile import ZipFile

from scripts.legal_extractor.docx_reader import read_docx
from scripts.legal_extractor.gemini import GeminiResolver, valid_response_shape
from scripts.legal_extractor.references import extract_references
from scripts.legal_extractor.structure import build_structure
from scripts.legal_extractor.verify import SCHEMA as verify_schema
from scripts.legal_extractor.verify import select_paragraphs, valid_verification, verify_references
from scripts.legal_extractor.__main__ import gemini_api_key, main


def synthetic(lines: list[str]) -> tuple[dict, dict, list[dict]]:
    blocks = [{"id": f"b{i:06}", "type": "paragraph", "text": text,
               "numbering": None, "images": []} for i, text in enumerate(lines)]
    document = {"blocks": blocks}
    structure = build_structure(document)
    return document, structure, extract_references(document, structure)


def write_docx(path: Path, blocks: list, media: bytes | None = None) -> None:
    def paragraph(text: str) -> str:
        return f"<w:p><w:r><w:t>{escape(text)}</w:t></w:r></w:p>"

    def block_xml(block) -> str:
        if isinstance(block, str):
            return paragraph(block)
        cells = "".join(f"<w:tc>{paragraph(text)}</w:tc>" for text in block)
        return f"<w:tbl><w:tr>{cells}</w:tr></w:tbl>"

    xml = ('<?xml version="1.0" encoding="UTF-8"?>'
           '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
           '<w:body>' + "".join(block_xml(block) for block in blocks) + '</w:body></w:document>')
    with ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", xml)
        if media is not None:
            archive.writestr("word/media/image1.png", media)


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.doc, self.structure, self.refs = synthetic([
            "Chương I", "QUY ĐỊNH CHUNG", "Điều 1. Thứ nhất", "1. Các trường hợp:",
            "a) Trường hợp A.", "b) Trường hợp B.", "2. Nội dung khoản hai.",
            "Điều 2. Thứ hai", "1. Nội dung.", "2. Các hành vi sau:",
            "a) Điểm a khoản 1; điểm b khoản 1 Điều 1.",
            "b) Theo Điều 1 (điểm a khoản 1; điểm b khoản 1).",
            "c) Theo các điểm a, b khoản 1 và khoản 2 Điều 1.",
            "d) Theo điểm a khoản 1 Điều 1 Luật Đường bộ.",
            "đ) Cơ quan tại khoản 1 Điều này quyết định áp dụng.",
            "e) Theo khoản 9 Điều 1.",
            "g) Theo các điểm a đến b khoản 1 Điều 1.",
        ])

    def references_at(self, index: int) -> list[dict]:
        return [r for r in self.refs if r["source_block_id"] == f"b{index:06}"]

    def test_semicolon_list_uses_article_at_end(self):
        refs = self.references_at(10)
        self.assertEqual([r["target_ids"] for r in refs], [
            ["article:1/clause:1/point:a"], ["article:1/clause:1/point:b"]])
        self.assertEqual(refs[0]["article_context"]["text"], "Điều 1")

    def test_parenthetical_subdivisions_use_previous_article(self):
        refs = self.references_at(11)
        self.assertEqual([r["target_ids"] for r in refs], [["article:1"],
            ["article:1/clause:1/point:a"], ["article:1/clause:1/point:b"]])

    def test_coordinated_points_and_clauses(self):
        refs = self.references_at(12)
        self.assertEqual(refs[0]["target_ids"], ["article:1/clause:1/point:a",
            "article:1/clause:1/point:b", "article:1/clause:2"])
        self.assertEqual(refs[0]["status"], "resolved")

    def test_other_document_and_verb_quyet_dinh(self):
        self.assertEqual(self.references_at(13)[0]["status"], "external")
        ref = self.references_at(14)[0]
        self.assertEqual(ref["target_ids"], ["article:2/clause:1"])
        self.assertEqual(ref["status"], "resolved")

    def test_missing_and_range_targets(self):
        self.assertEqual(self.references_at(15)[0]["status"], "unresolved")
        self.assertEqual(self.references_at(15)[0]["target_ids"], [])
        self.assertEqual(self.references_at(16)[0]["target_ids"], [
            "article:1/clause:1/point:a", "article:1/clause:1/point:b"])

    def test_quotes_and_target_ids_are_auditable(self):
        blocks = {b["id"]: b for b in self.doc["blocks"]}
        nodes = {n["id"] for n in self.structure["nodes"]}
        for ref in self.refs:
            text = blocks[ref["source_block_id"]]["text"]
            self.assertEqual(text[ref["span"]["start"]:ref["span"]["end"]], ref["text"])
            self.assertTrue(set(ref["target_ids"]).issubset(nodes))

    def test_multiple_article_targets_do_not_cross_product(self):
        _, _, refs = synthetic(["Điều 1. Một", "1. Phần đầu", "a) A", "b) B",
                                "Điều 2. Hai", "1. Hai", "Điều 3. Ba",
                                "1. Điểm a và điểm b khoản 1 Điều 1, Điều 2."])
        self.assertEqual(refs[-1]["target_ids"], ["article:1/clause:1/point:a",
            "article:1/clause:1/point:b", "article:2"])

    def test_comma_and_conjunction_lists_share_closing_article(self):
        # Nghị định 168: "điểm b khoản 5, điểm c khoản 9 Điều 7" refers to
        # Điều 7 for both items, not to the article containing the text.
        _, _, refs = synthetic(["Điều 1. Một", "1. Một", "a) A", "b) B", "2. Hai", "3. Ba", "a) A",
                                "Điều 2. Hai", "1. Một", "a) A", "b) B", "2. Hai", "3. Ba", "a) A",
                                "4. Trừ điểm b khoản 1, điểm a khoản 3 Điều 1.",
                                "5. Theo khoản 1, điểm a khoản 3, khoản 2 Điều 1.",
                                "6. Theo điểm a khoản 1 và điểm a khoản 3 Điều 1 của Nghị định này."])
        targets = {r["text"]: (r["status"], r["target_ids"]) for r in refs}
        self.assertEqual(targets["điểm b khoản 1"], ("resolved", ["article:1/clause:1/point:b"]))
        self.assertEqual(targets["khoản 1"], ("resolved", ["article:1/clause:1"]))
        self.assertEqual(targets["điểm a khoản 1"], ("resolved", ["article:1/clause:1/point:a"]))
        self.assertTrue(all(r["article_context"]["text"] == "Điều 1"
                            for r in refs if r["text"] in ("điểm b khoản 1", "khoản 1", "điểm a khoản 1")))

    def test_parenthetical_gloss_does_not_break_list(self):
        # Nghị định 168, Điều 48: glosses inside a list sharing "Điều 9"/"Điều 12".
        lines = ["Điều 1. Một"] + [f"{n}. K{n}" for n in range(1, 6)]
        lines[2:2] = ["a) A", "b) B"]
        lines += ["Điều 2. Hai", "1. K1", "a) A", "b) B", "c) C", "2. K2", "3. K3", "a) A", "b) B",
                  "4. Gồm:",
                  "a) Điểm b khoản 1; điểm a, điểm b (trong trường hợp dưới 16 tuổi) khoản 1; khoản 5 Điều 1;",
                  "b) Khoản 2 (trong trường hợp là người điều khiển); điểm a khoản 1 (khi có xe) Điều 1;"]
        _, _, refs = synthetic(lines)
        got = [(r["text"], r["status"], r["target_ids"]) for r in refs if r["source_block_id"] >= "b000018"]
        self.assertEqual(got, [
            ("Điểm b khoản 1", "resolved", ["article:1/clause:1/point:b"]),
            ("điểm a, điểm b (trong trường hợp dưới 16 tuổi) khoản 1", "resolved",
             ["article:1/clause:1/point:a", "article:1/clause:1/point:b"]),
            ("khoản 5 Điều 1", "resolved", ["article:1/clause:5"]),
            ("Khoản 2", "resolved", ["article:1/clause:2"]),
            ("điểm a khoản 1 (khi có xe) Điều 1", "resolved", ["article:1/clause:1/point:a"]),
        ])

    def test_gloss_naming_a_unit_still_ends_the_citation(self):
        _, _, refs = synthetic(["Điều 1. Một", "1. Một", "2. Hai", "Điều 2. Hai", "1. Một", "2. Hai",
                                "3. Theo khoản 1 (xem khoản 2) Điều 1."])
        self.assertEqual(refs[0]["text"], "khoản 1")
        self.assertEqual(refs[0]["target_ids"], ["article:2/clause:1"])

    def test_bare_article_after_conjunction_is_not_shared(self):
        # "khoản 1 và Điều 1" names clause 1 of this article and Điều 1 as a whole.
        _, _, refs = synthetic(["Điều 1. Một", "1. Một", "Điều 2. Hai", "1. Một",
                                "2. Theo khoản 1 và Điều 1."])
        self.assertEqual([r["target_ids"] for r in refs], [["article:2/clause:1"], ["article:1"]])

    def test_comma_list_ending_in_other_document_is_external(self):
        _, _, refs = synthetic(["Điều 1. Một", "1. Một", "Điều 2. Hai",
                                "1. Theo khoản 1, điểm a khoản 2 Điều 5 Luật Đường bộ."])
        self.assertEqual([r["status"] for r in refs], ["external", "external"])

    def test_procedure_titled_bo_sung_is_not_an_amendment(self):
        _, _, refs = synthetic(["Điều 1. Thủ tục bổ sung xe tập lái", "1. Hồ sơ.",
                                "2. Gửi hồ sơ theo khoản 1 Điều này."])
        self.assertEqual(refs[0]["status"], "resolved")
        self.assertEqual(refs[0]["target_ids"], ["article:1/clause:1"])

    def test_wrapped_upper_case_headings_keep_full_title(self):
        _, structure, _ = synthetic(["Chương IV", "NGƯỜI ĐIỀU KHIỂN PHƯƠNG TIỆN THAM GIA", "GIAO THÔNG ĐƯỜNG BỘ",
                                     "Mục 1. ĐẤT DÀNH CHO KẾT CẤU HẠ TẦNG ĐƯỜNG BỘ,", "BẢO VỆ KẾT CẤU HẠ TẦNG",
                                     "Điều 1. Quy định", "NỘI DUNG IN HOA KHÔNG PHẢI TIÊU ĐỀ"])
        nodes = {n["id"]: n for n in structure["nodes"]}
        self.assertEqual(nodes["document/chapter:IV"]["title"],
                         "NGƯỜI ĐIỀU KHIỂN PHƯƠNG TIỆN THAM GIA GIAO THÔNG ĐƯỜNG BỘ")
        self.assertEqual(nodes["document/chapter:IV/section:1"]["title"],
                         "ĐẤT DÀNH CHO KẾT CẤU HẠ TẦNG ĐƯỜNG BỘ, BẢO VỆ KẾT CẤU HẠ TẦNG")
        self.assertEqual(nodes["article:1"]["title"], "Quy định")
        self.assertEqual(structure["block_owners"]["b000006"], "article:1")

    def test_quoted_amendment_does_not_create_local_units(self):
        document, structure, refs = synthetic([
            "Điều 1. Quy định", "1. Nội dung gốc.",
            "Điều 2. Sửa đổi, bổ sung một số điều của Luật X",
            "1. Sửa đổi khoản 4 Điều 1 như sau:",
            "“4. Nội dung thay thế:", "a) Theo khoản 1 Điều này.",
            "5a. Nội dung được bổ sung.”", "2. Nội dung tiếp theo."])
        ids = {node["id"] for node in structure["nodes"]}
        self.assertIn("article:2/clause:2", ids)
        self.assertNotIn("article:2/clause:5a", ids)
        self.assertNotIn("article:2/clause:1/point:a", ids)
        ref = next(r for r in refs if r["source_block_id"] == "b000005")
        self.assertEqual(ref["status"], "ambiguous")
        self.assertEqual(ref["target_ids"], [])
        self.assertTrue(document["blocks"][5]["quoted_amendment"])

    def test_amendment_inline_quote_does_not_use_local_article_this(self):
        _, _, refs = synthetic(["Điều 1. Quy định", "1. Nội dung.",
            "Điều 2. Sửa đổi, bổ sung Luật X", "1. Bỏ cụm từ “khoản 1 Điều này” tại Điều 1."])
        self.assertTrue(all(r["status"] == "ambiguous" and not r["target_ids"] for r in refs))

    def test_promulgation_paragraph_is_closing_not_last_clause(self):
        _, structure, _ = synthetic(["Điều 1. Quy định", "1. Nội dung.",
            "Luật này được Quốc hội thông qua ngày 1 tháng 1 năm 2024."])
        self.assertEqual(structure["block_owners"]["b000002"], "closing")

    def test_missing_and_duplicate_points_use_source_labels(self):
        doc, structure, refs = synthetic(["Điều 1. Quy định", "1. Các trường hợp:", "a) A", "b) B", "c) C",
            "đ) Điểm thứ nhất", "đ) Điểm thứ hai",
            "2. Theo điểm d khoản 1 và điểm đ khoản 1 Điều này."])
        self.assertEqual(doc["blocks"][5]["text"], "đ) Điểm thứ nhất")
        self.assertEqual(structure["block_owners"]["b000005"], "article:1/clause:1/point:đ")
        self.assertEqual(structure["block_owners"]["b000006"], "article:1/clause:1/point:đ~2")
        self.assertTrue(any(w["code"] == "duplicate_legal_identifier" for w in structure["warnings"]))
        missing, duplicate = refs
        self.assertEqual(missing["status"], "unresolved")
        self.assertEqual(missing["target_ids"], [])
        self.assertEqual(duplicate["status"], "ambiguous")
        self.assertEqual(duplicate["target_ids"], [])
        self.assertEqual(duplicate["candidate_ids"], ["article:1/clause:1/point:đ", "article:1/clause:1/point:đ~2"])

    def test_missing_point_is_not_inferred_from_skipped_label(self):
        _, structure, refs = synthetic(["Điều 1. Quy định", "1. Các trường hợp:", "a) A", "b) B", "c) C",
            "đ) Đ", "2. Theo điểm d khoản 1 Điều này."])
        self.assertEqual(structure["block_owners"]["b000005"], "article:1/clause:1/point:đ")
        self.assertEqual(refs[-1]["status"], "unresolved")
        self.assertEqual(refs[-1]["target_ids"], [])

    def test_chapter_and_section_references(self):
        _, _, refs = synthetic([
            "Chương I", "QUY ĐỊNH CHUNG", "Điều 1. Một", "1. Nội dung.",
            "Chương II", "QUY TẮC", "Mục 1", "QUY TẮC CHUNG", "Điều 2. Hai", "1. Nội dung.",
            "Mục 2", "XỬ LÝ", "Điều 3. Ba",
            "1. Theo Chương I của Nghị định này, Chương này và Mục 1 Chương II của Nghị định này.",
            "2. Theo Mục 1 và Chương II Phần thứ hai của Luật Xử lý vi phạm hành chính.",
            "3. Theo Chương IX."])
        got = [(r["text"], r["status"], r["target_ids"]) for r in refs]
        self.assertEqual(got, [
            ("Chương I", "resolved", ["document/chapter:I"]),
            ("Chương này", "resolved", ["document/chapter:II"]),
            ("Mục 1 Chương II", "resolved", ["document/chapter:II/section:1"]),
            ("Mục 1", "resolved", ["document/chapter:II/section:1"]),
            ("Chương II Phần thứ hai", "external", []),
            ("Chương IX", "unresolved", []),
        ])

    def test_chapter_headings_and_upper_case_words_are_not_references(self):
        _, _, refs = synthetic(["Chương I. QUY ĐỊNH CHUNG", "Điều 1. Một",
                                "1. CHƯƠNG I nêu chương trình; điền mục 4 của biên bản."])
        self.assertEqual(refs, [])

    def test_preposition_tren_is_not_a_deictic_reference(self):
        _, _, refs = synthetic(["Điều 1. Một", "1. Khoản một.", "2. Khoản hai.",
                                "3. Bố trí các điểm trên lộ trình; cập nhật điểm trên Trang thông tin.",
                                "4. Áp dụng khoản trên; hồ sơ theo điểm nêu trên."])
        self.assertEqual([(r["text"], r["reason"]) for r in refs], [
            ("khoản trên", "deictic_reference_requires_context"),
            ("điểm nêu trên", "deictic_reference_requires_context")])

    def test_added_point_labels_are_preserved_and_resolved(self):
        _, structure, refs = synthetic(["Điều 1. Quy định", "1. Các trường hợp:", "a) A", "a1) A bổ sung",
            "đ2) Đ bổ sung", "2. Theo điểm a1 khoản 1 và điểm đ2 khoản 1 Điều này."])
        self.assertEqual(structure["block_owners"]["b000003"], "article:1/clause:1/point:a1")
        self.assertEqual(structure["block_owners"]["b000004"], "article:1/clause:1/point:đ2")
        self.assertEqual([r["status"] for r in refs], ["resolved", "resolved"])
        self.assertEqual([r["target_ids"] for r in refs],
                         [["article:1/clause:1/point:a1"], ["article:1/clause:1/point:đ2"]])


class GeminiValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.resolver = GeminiResolver("test-key", "test-model", 2, 3, Path(self.tmp.name) / "cache.json")
        self.doc, self.structure, self.refs = synthetic([
            "Điều 1. Tên", "1. Lần thứ nhất.", "2. Lần thứ hai.",
            "3. Các yêu cầu ở khoản trên."])
        self.ref = next(r for r in self.refs if r["text"] == "khoản trên")

    def test_hallucinated_id_and_evidence_rejected(self):
        self.resolver._call = lambda _: {"decision": "internal", "target_ids": ["invented"],
                                          "evidence": "khoản trên", "explanation": "x"}
        self.resolver.resolve(self.doc, self.structure, self.refs)
        self.assertEqual(self.ref["status"], "ambiguous")
        self.assertEqual(self.ref["target_ids"], [])
        self.resolver._call = lambda _: {"decision": "internal", "target_ids": ["article:1/clause:2"],
                                          "evidence": "not in the source", "explanation": "x"}
        self.resolver.resolve(self.doc, self.structure, self.refs)
        self.assertEqual(self.ref["status"], "ambiguous")

    def test_valid_candidate_still_requires_review(self):
        self.resolver._call = lambda _: {"decision": "internal", "target_ids": ["article:1/clause:2"],
                                          "evidence": "khoản trên", "explanation": "khoản ngay trước"}
        self.resolver.resolve(self.doc, self.structure, self.refs)
        self.assertEqual(self.ref["target_ids"], ["article:1/clause:2"])
        self.assertEqual(self.ref["status"], "resolved_by_llm")
        self.assertTrue(self.ref["llm"]["review_required"])

    def test_llm_can_mark_non_reference_without_inventing_target(self):
        self.resolver._call = lambda _: {"decision": "not_reference", "target_ids": [],
                                          "evidence": "khoản trên", "explanation": "không phải viện dẫn"}
        self.resolver.resolve(self.doc, self.structure, self.refs)
        self.assertEqual(self.ref["status"], "not_reference_by_llm")
        self.assertEqual(self.ref["target_ids"], [])
        self.assertTrue(self.ref["llm"]["review_required"])

    def test_llm_does_not_resolve_duplicate_source_labels(self):
        doc, structure, refs = synthetic(["Điều 1. Quy định", "1. Các trường hợp:",
            "đ) Trường hợp một.", "đ) Trường hợp hai.", "2. Theo điểm đ khoản 1 Điều này."])
        ref = next(r for r in refs if "duplicate" in r["reason"])
        self.resolver._call = lambda _: {"decision": "internal", "target_ids": list(ref["candidate_ids"]),
                                          "evidence": ref["text"], "explanation": "cả hai ứng viên"}
        self.resolver.resolve(doc, structure, refs)
        self.assertEqual(ref["status"], "ambiguous")
        self.assertEqual(ref["target_ids"], [])
        self.assertEqual(ref["llm"]["proposed_target_ids"], ref["candidate_ids"])

    def test_llm_internal_decision_without_targets_is_invalid(self):
        result = {"decision": "internal", "target_ids": [], "evidence": "khoản trên"}
        self.assertFalse(valid_response_shape(result))
        self.resolver._call = lambda _: result
        self.resolver.resolve(self.doc, self.structure, self.refs)
        self.assertEqual(self.ref["status"], "ambiguous")
        self.assertNotIn("llm", self.ref)

    def test_cache_hit_is_reported_without_network_request(self):
        prompt = "cached prompt"
        key = hashlib.sha256((self.resolver.model + "\n" + prompt).encode("utf-8")).hexdigest()
        result = {"decision": "not_reference", "target_ids": [], "evidence": "test"}
        self.resolver.cache[key] = result
        with patch("scripts.legal_extractor.gemini.urlopen") as request:
            self.assertEqual(self.resolver._call(prompt), result)
        request.assert_not_called()
        self.assertEqual(self.resolver.cache_hits, 1)
        self.assertEqual(self.resolver.requests, 0)

    def test_429_stops_without_unbounded_retry(self):
        error = HTTPError("https://example.invalid", 429, "quota", {}, None)
        with patch("scripts.legal_extractor.gemini.urlopen", side_effect=error) as request:
            self.assertIsNone(self.resolver._call("test"))
            self.assertIsNone(self.resolver._call("test again"))
        self.assertEqual(request.call_count, 1)
        self.assertEqual(self.resolver.requests, 1)
        self.assertEqual(self.resolver.stopped_reason, "rate_limited_429")

    def test_api_key_loaded_from_env_file(self):
        env_file = Path(self.tmp.name) / ".env"
        env_file.write_text('# comment\nGEMINI_API_KEY="file-key"\n', encoding="utf-8")
        with patch.dict("os.environ", {}, clear=True):
            self.assertEqual(gemini_api_key(env_file), "file-key")
        with patch.dict("os.environ", {"GEMINI_API_KEY": "environment-key"}, clear=True):
            self.assertEqual(gemini_api_key(env_file), "environment-key")


class VerificationTests(unittest.TestCase):
    LINES = ["Điều 1. Một", "1. K1", "a) A", "2. K2", "3. K3", "4. K4", "5. K5", "a) A", "b) B",
             "Điều 2. Hai", "1. K1", "2. Trừ điểm b khoản 5, điểm a khoản 1 Điều 1; khoản 1 Điều 2."]

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.client = GeminiResolver("test-key", "test-model", 2, 3, Path(self.tmp.name) / "cache.json")
        self.doc, self.structure, self.refs = synthetic(self.LINES)
        self.ref = next(r for r in self.refs if r["text"] == "điểm b khoản 5")
        self.prompts = []

    def answer(self, response):
        def fake(prompt, *args, **kwargs):
            self.prompts.append(prompt)
            return response
        self.client._call = fake

    @staticmethod
    def target(article="", clause="", point="", chapter="", section=""):
        return {"chapter": chapter, "section": section, "article": article, "clause": clause, "point": point}

    def test_only_references_with_inferred_article_are_sent(self):
        selected = select_paragraphs(self.doc, self.refs)
        self.assertEqual([[r["text"] for r in refs] for _, refs in selected], [["điểm b khoản 5"]])
        doc, _, refs = synthetic(["Điều 1. Một", "1. K1", "2. Theo khoản 1.", "3. Theo khoản 1 Điều 1."])
        self.assertEqual(select_paragraphs(doc, refs), [])

    def test_disagreement_is_mapped_to_existing_node_without_overwriting_rules(self):
        self.ref["target_ids"] = ["article:2/clause:1"]  # simulate a wrong rule result
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("Điều 1", "5", "b")],
                                "evidence": "Điều 1", "reason": "điều ở cuối danh sách"}], "missed": []})
        summary = verify_references(self.doc, self.structure, self.refs, self.client)
        record = self.ref["verification"]
        self.assertEqual(record["outcome"], "disputed")
        self.assertEqual(record["llm_target_ids"], ["article:1/clause:5/point:b"])
        self.assertTrue(record["review_required"])
        self.assertEqual(self.ref["target_ids"], ["article:2/clause:1"])
        self.assertEqual(summary["outcomes"], {"disputed": 1})
        self.assertNotIn("article:", self.prompts[0])  # blind: rule targets are not shown
        self.assertIn('"phrases": [{"ref_id": "%s", "text": "điểm b khoản 5"}]' % self.ref["id"], self.prompts[0])
        self.assertIn('"other_phrases": ["điểm a khoản 1 Điều 1", "khoản 1 Điều 2"]', self.prompts[0])
        self.assertIn('"location": "khoản 2 Điều 2 (Hai)"', self.prompts[0])

    def test_agreement_confirms(self):
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("1", "5", "b")], "evidence": "Điều 1", "reason": ""}],
                     "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "confirmed")
        self.assertFalse(self.ref["verification"]["review_required"])

    def test_invented_label_evidence_and_missing_answers_are_not_trusted(self):
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("99", "5", "b")], "evidence": "Điều 1", "reason": ""}],
                     "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "disputed_unmapped")
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("1", "5", "b")],
                                "evidence": "không có trong đoạn", "reason": ""}], "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "invalid_evidence")
        self.answer({"items": [], "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "no_answer")
        self.answer(None)
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "not_checked")

    def test_not_reference_on_linked_and_unlinked_phrases(self):
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "not_reference", "targets": [],
                                "evidence": "Điều 1", "reason": "văn bản khác"}], "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "disputed_not_reference")
        self.ref["target_ids"], self.ref["status"] = [], "unresolved"
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "llm_not_internal")

    def test_elided_evidence_and_implicit_article_are_accepted(self):
        # "Khoản 1... Điều 1" quotes two parts in order; a target with only
        # clause/point lies in the article containing the paragraph.
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("", "5", "b")],
                                "evidence": "Trừ điểm b… Điều 1", "reason": ""}], "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        record = self.ref["verification"]
        self.assertEqual(record["outcome"], "disputed_unmapped")  # evidence accepted; Điều 2 has no khoản 5
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("", "1", "")],
                                "evidence": "Điều 1… Điều 2", "reason": ""}], "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["llm_target_ids"], ["article:2/clause:1"])
        self.answer({"items": [{"ref_id": self.ref["id"], "verdict": "reference",
                                "targets": [self.target("1", "5", "b")],
                                "evidence": "Điều 2… Điều 1", "reason": ""}], "missed": []})
        verify_references(self.doc, self.structure, self.refs, self.client)
        self.assertEqual(self.ref["verification"]["outcome"], "invalid_evidence")  # wrong order

    def test_annex_references_are_not_sent(self):
        doc, _, refs = synthetic(["Điều 1. Một", "1. K1", "Điều 2. Hai",
                                  "1. Theo khoản 1 Điều 1 và mẫu tại Phụ lục I.", "Phụ lục I", "Mẫu"])
        self.assertEqual(select_paragraphs(doc, refs), [])

    def test_missed_reference_must_be_quoted_from_paragraph(self):
        self.answer({"items": [], "missed": [
            {"text": "Trừ", "targets": [self.target("1")], "evidence": "Trừ"},
            {"text": "khoản 9 Điều 1", "targets": [self.target("1", "9")], "evidence": "x"},
            {"text": "khoản 1 Điều 2", "targets": [self.target("2", "1")], "evidence": "x"}]})
        verify_references(self.doc, self.structure, self.refs, self.client)
        missed = self.doc["verification_missed"]
        self.assertEqual([m["text"] for m in missed], ["Trừ"])  # others absent or already found
        self.assertEqual(missed[0]["llm_target_ids"], ["article:1"])

    def test_truncated_answer_skips_item_without_stopping_run(self):
        body = json.dumps({"candidates": [{"finishReason": "MAX_TOKENS",
                                           "content": {"parts": [{"text": '{"items": ['}]}}]}).encode()
        response = MagicMock()
        response.__enter__.return_value = io.BytesIO(body)
        with patch("scripts.legal_extractor.gemini.urlopen", return_value=response):
            self.assertIsNone(self.client._call("x", verify_schema, valid_verification, 8192))
        self.assertIsNone(self.client.stopped_reason)
        self.assertEqual(self.client.invalid_responses, 1)
        self.assertEqual(self.client.cache, {})


class CorpusTests(unittest.TestCase):
    def test_real_circular_65_companion_file(self):
        paths = [Path("data/raw/thong_tu_65_2024_tt_bca.docx"),
                 Path("data/raw/thong_tu_65_2024_tt_bca_phu_luc.docx")]
        if not all(path.exists() for path in paths):
            self.skipTest("Không có cặp tệp Thông tư 65")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, output = root / "raw", root / "out"
            source.mkdir()
            for path in paths:
                shutil.copy2(path, source / path.name)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                status = main(["--input", str(source), "--output", str(output)])
            self.assertEqual(status, 0)
            body = json.loads((output / f"{paths[0].stem}/document.json").read_text(encoding="utf-8"))
            appendix = json.loads((output / f"{paths[1].stem}/document.json").read_text(encoding="utf-8"))
            self.assertEqual(body["source"]["annex_filenames"], [paths[1].name])
            self.assertEqual(appendix["source"]["parent_filename"], paths[0].name)
            self.assertEqual(appendix["source"]["sha256"], hashlib.sha256(paths[1].read_bytes()).hexdigest())
            annex, = [node for node in appendix["structure"]["nodes"] if node["kind"] == "annex"]
            self.assertIsNone(annex["number"])
            self.assertIn("form", annex["categories"])
            self.assertEqual([form["text"].strip() for form in annex["forms"]], ["Mẫu số 01", "Mẫu số 02"])
            self.assertEqual(len(annex["tables"]), 5)
            self.assertEqual(set(annex["block_ids"]), {block["id"] for block in appendix["blocks"]})
            self.assertEqual(len(annex["form_groups"]), 2)

    def test_filename_companion_is_linked_and_unnumbered_annex_is_extracted(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, output = root / "raw", root / "out"
            source.mkdir()
            write_docx(source / "van_ban.docx", ["Điều 1. Quy định", "1. Nội dung."], b"body image")
            write_docx(source / "van_ban_phu_luc.docx", [
                ["PHỤ LỤC", "Biểu mẫu kiểm tra", "(Kèm theo Thông tư này)", "Mẫu số 01"],
                "Mẫu số 02", "Họ và tên: ........"], b"annex image")
            write_docx(source / "orphan_phu_luc.docx", ["Nội dung không có tiêu đề."])
            write_docx(source / "phu_luc_giua_ten.docx", ["Điều 1. Văn bản khác"])
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                status = main(["--input", str(source), "--output", str(output)])
            self.assertEqual(status, 0)
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(manifest["errors"])
            entries = {entry["source"]: entry for entry in manifest["documents"]}
            body = json.loads((output / "van_ban/document.json").read_text(encoding="utf-8"))
            appendix = json.loads((output / "van_ban_phu_luc/document.json").read_text(encoding="utf-8"))
            orphan = json.loads((output / "orphan_phu_luc/document.json").read_text(encoding="utf-8"))
            normal = json.loads((output / "phu_luc_giua_ten/document.json").read_text(encoding="utf-8"))
            self.assertEqual(body["source"]["annex_filenames"], ["van_ban_phu_luc.docx"])
            self.assertEqual(appendix["source"]["parent_filename"], "van_ban.docx")
            self.assertEqual(entries["van_ban_phu_luc.docx"]["parent_source"], "van_ban.docx")
            self.assertEqual(normal["source"]["role"], "document")
            self.assertIsNone(orphan["source"]["parent_filename"])
            self.assertTrue(any(w["code"] == "annex_parent_file_missing" for w in orphan["warnings"]))
            annex, = [node for node in appendix["structure"]["nodes"] if node["kind"] == "annex"]
            self.assertIsNone(annex["number"])
            self.assertEqual(annex["title"], "Biểu mẫu kiểm tra")
            self.assertIn("form", annex["categories"])
            self.assertEqual(len(annex["forms"]), 2)
            self.assertEqual([g["heading_block_id"] for g in annex["form_groups"]],
                             ["b000000/r0/c3/p0", "b000001"])
            self.assertEqual(annex["form_groups"][0]["block_ids"], ["b000000"])
            self.assertEqual(appendix["structure"]["block_owners"]["b000000/r0/c3/p0"], annex["id"])
            self.assertEqual((output / "van_ban/assets/image1.png").read_bytes(), b"body image")
            self.assertEqual((output / "van_ban_phu_luc/assets/image1.png").read_bytes(), b"annex image")

    def test_numbered_annex_file_does_not_gain_an_extra_unnumbered_annex(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, output = root / "raw", root / "out"
            source.mkdir()
            write_docx(source / "vb.docx", ["Điều 1. Quy định"])
            write_docx(source / "vb_phu_luc.docx", ["Phụ lục I", "Biểu mẫu", "Phụ lục II", "Danh mục"])
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                status = main(["--input", str(source), "--output", str(output)])
            self.assertEqual(status, 0)
            appendix = json.loads((output / "vb_phu_luc/document.json").read_text(encoding="utf-8"))
            self.assertEqual([n["number"] for n in appendix["structure"]["nodes"] if n["kind"] == "annex"],
                             ["I", "II"])

    def test_console_with_limited_encoding_does_not_create_false_errors(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, output = root / "raw", root / "out"
            source.mkdir()
            write_docx(source / "vb.docx", ["Điều 1. Quy định"])
            stdout = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
            stderr = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
            with patch.object(sys, "stdout", stdout), patch.object(sys, "stderr", stderr):
                status = main(["--input", str(source), "--output", str(output)])
            self.assertEqual(status, 0)
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(manifest["errors"])

    def test_text_box_alternate_content_is_read_once(self):
        mc = "http://schemas.openxmlformats.org/markup-compatibility/2006"
        box = "<w:txbxContent><w:p><w:r><w:t>TẬP</w:t></w:r></w:p><w:p><w:r><w:t>LÁI</w:t></w:r></w:p></w:txbxContent>"
        xml = ('<?xml version="1.0" encoding="UTF-8"?>'
               f'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:mc="{mc}">'
               '<w:body><w:p><w:r><w:t>Biển</w:t></w:r><w:r><mc:AlternateContent>'
               f'<mc:Choice Requires="wps"><w:drawing>{box}</w:drawing></mc:Choice>'
               f'<mc:Fallback><w:pict>{box}</w:pict></mc:Fallback>'
               '</mc:AlternateContent></w:r><w:r><w:t>xe</w:t></w:r></w:p></w:body></w:document>')
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "box.docx"
            with ZipFile(path, "w") as archive:
                archive.writestr("word/document.xml", xml)
            document = read_docx(path, Path(temp) / "assets")
        self.assertEqual(document["blocks"][0]["text"], "Biển\nTẬP\nLÁI\nxe")

    def test_corrupt_docx_is_reported_in_manifest(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, output = root / "raw", root / "out"
            source.mkdir()
            (source / "broken.docx").write_bytes(b"not a zip archive")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                result = main(["--input", str(source), "--output", str(output)])
            self.assertEqual(result, 1)
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["errors"][0]["source"], "broken.docx")

    def test_real_word_numbering_tables_and_references(self):
        source = Path("data/raw/thong_tu_38_2024_tt_bgtvt.docx")
        if not source.exists():
            self.skipTest("Không có tệp dữ liệu mẫu")
        with tempfile.TemporaryDirectory() as temp:
            document = read_docx(source, Path(temp))
        structure = build_structure(document)
        nodes = {n["id"] for n in structure["nodes"]}
        self.assertIn("article:10/clause:2/point:d", nodes)
        self.assertIn("article:11/clause:2/point:a", nodes)
        references = extract_references(document, structure)
        ref = next(r for r in references if r["text"] == "điểm a khoản này")
        self.assertEqual(ref["target_ids"], ["article:11/clause:2/point:a"])
        self.assertTrue(any(b["type"] == "table" and len(b["rows"]) > 1 for b in document["blocks"]))

    def test_real_annexes_and_embedded_media(self):
        source = Path("data/raw/nghi_dinh_94_2026_nd_cp.docx")
        if not source.exists():
            self.skipTest("Không có tệp dữ liệu mẫu")
        with tempfile.TemporaryDirectory() as temp:
            document = read_docx(source, Path(temp))
            self.assertTrue(all((Path(temp) / Path(x["file"]).name).exists() for x in document["assets"]))
        structure = build_structure(document)
        annexes = [x for x in structure["nodes"] if x["kind"] == "annex"]
        self.assertEqual(len(annexes), 19)
        self.assertIn("technical_specification", annexes[0]["categories"])
        self.assertTrue(any(x["tables"] for x in annexes))
        self.assertGreaterEqual(len(document["assets"]), 2)
        self.assertTrue(annexes[0]["technical_measurements"])
        self.assertTrue(any(a["form_groups"] for a in annexes))
        self.assertTrue(any(t["header_cell_candidates"] for a in annexes for t in a["tables"]))

    def test_external_law_context(self):
        source = Path("data/raw/nghi_dinh_151_2024_nd_cp.docx")
        if not source.exists():
            self.skipTest("Không có tệp dữ liệu mẫu")
        with tempfile.TemporaryDirectory() as temp:
            document = read_docx(source, Path(temp))
        structure = build_structure(document)
        self.assertEqual(structure["block_owners"]["b000430"], "closing")
        refs = extract_references(document, structure)
        ref = next(r for r in refs if r["text"] == "Khoản 3 Điều 7")
        self.assertEqual(ref["status"], "ambiguous")
        self.assertEqual(ref["target_ids"], [])

if __name__ == "__main__":
    unittest.main()
