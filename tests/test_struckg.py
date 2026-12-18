from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.legal_kg.graph import Graph, build_corpus, build_graph
from scripts.struckg import ABLATIONS, MAIN, DocumentEdges, StrucKG, allowed, load_edges

TEXTS = [
    "Điều 1. Xử phạt người điều khiển xe mô tô",                                                      # b0
    "1. Phạt tiền từ 100.000 đồng đến 200.000 đồng đối với một trong các hành vi vi phạm sau đây:",   # b1
    "a) Không đội mũ bảo hiểm khi điều khiển xe;",                                                     # b2
    "b) Chở quá số người, trừ hành vi quy định tại điểm a khoản 1 Điều này;",                          # b3
    "2. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây:",  # b4
    "a) Vi phạm quy định tại điểm a khoản 1 Điều này mà gây tai nạn giao thông;",                      # b5
    "b) Giao phương tiện hoặc để cho người khác thực hiện hành vi quy định tại điểm a khoản 1 Điều này.",  # b6
    "3. Ngoài việc bị phạt tiền, người vi phạm còn bị trừ điểm giấy phép lái xe như sau:",             # b7
    "a) Thực hiện hành vi quy định tại điểm a khoản 1 Điều này bị trừ điểm giấy phép lái xe 02 điểm;",  # b8
    "b) Thực hiện hành vi quy định tại điểm a khoản 2 Điều này bị trừ điểm giấy phép lái xe 10 điểm.",  # b9
    "Điều 2. Thẩm quyền xử phạt của Công an nhân dân",                                                 # b10
    "1. Trưởng Công an cấp xã có quyền xử phạt hành vi quy định tại khoản 1 Điều 1 theo mẫu tại Phụ lục I.",  # b11
    "Điều 3. Thủ tục cấp giấy phép",                                                                    # b12
    "1. Hồ sơ đề nghị cấp giấy phép theo khoản 1 Điều 2.",                                             # b13
    "Phụ lục I",                                                                                        # b14
]
NODES = [  # id, kind, number, parent, own blocks, title
    ("document", "document", None, None, [], ""),
    ("article:1", "article", "1", "document", ["b0"], "Xử phạt người điều khiển xe mô tô"),
    ("article:1/clause:1", "clause", "1", "article:1", ["b1"], ""),
    ("article:1/clause:1/point:a", "point", "a", "article:1/clause:1", ["b2"], ""),
    ("article:1/clause:1/point:b", "point", "b", "article:1/clause:1", ["b3"], ""),
    ("article:1/clause:2", "clause", "2", "article:1", ["b4"], ""),
    ("article:1/clause:2/point:a", "point", "a", "article:1/clause:2", ["b5"], ""),
    ("article:1/clause:2/point:b", "point", "b", "article:1/clause:2", ["b6"], ""),
    ("article:1/clause:3", "clause", "3", "article:1", ["b7"], ""),
    ("article:1/clause:3/point:a", "point", "a", "article:1/clause:3", ["b8"], ""),
    ("article:1/clause:3/point:b", "point", "b", "article:1/clause:3", ["b9"], ""),
    ("article:2", "article", "2", "document", ["b10"], "Thẩm quyền xử phạt của Công an nhân dân"),
    ("article:2/clause:1", "clause", "1", "article:2", ["b11"], ""),
    ("article:3", "article", "3", "document", ["b12"], "Thủ tục cấp giấy phép"),
    ("article:3/clause:1", "clause", "1", "article:3", ["b13"], ""),
    ("annex:I", "annex", "I", "document", ["b14"], ""),
]
REFS = [  # source block, cited text, target
    (3, "điểm a khoản 1 Điều này", "article:1/clause:1/point:a"),   # exception
    (5, "điểm a khoản 1 Điều này", "article:1/clause:1/point:a"),   # aggravation
    (6, "điểm a khoản 1 Điều này", "article:1/clause:1/point:a"),   # owner
    (8, "điểm a khoản 1 Điều này", "article:1/clause:1/point:a"),   # consequence
    (9, "điểm a khoản 2 Điều này", "article:1/clause:2/point:a"),   # consequence (second hop)
    (11, "khoản 1 Điều 1", "article:1/clause:1"),                   # competence, cites the parent clause
    (11, "Phụ lục I", "annex:I"),                                   # appendix: not an edge
    (13, "khoản 1 Điều 2", "article:2/clause:1"),                   # "Thủ tục cấp…": other, not procedure
]


def fixture(path: Path) -> Path:
    blocks = [{"id": f"b{i}", "type": "paragraph", "text": t, "numbering": None} for i, t in enumerate(TEXTS)]
    nodes = [{"id": i, "kind": k, "number": n, "parent_id": p, "heading_block_id": (b[0] if b else None),
              "title": title, "block_ids": b} for i, k, n, p, b, title in NODES]
    owners = {b: i for i, _, _, _, bs, _ in NODES for b in bs}
    refs = []
    for number, (block, value, target) in enumerate(REFS, 1):
        start = TEXTS[block].index(value)
        refs.append({"id": f"ref:{number:06d}", "source_node_id": owners[f"b{block}"], "source_block_id": f"b{block}",
                     "span": {"start": start, "end": start + len(value)}, "text": value,
                     "scope": "internal_explicit", "status": "resolved", "target_ids": [target]})
    document = {"source": {"filename": "nd.docx", "sha256": "abc", "role": "document"},
                "metadata": {"type": "Nghị định", "number": "1/2024/NĐ-CP"}, "blocks": blocks,
                "structure": {"nodes": nodes, "block_owners": owners}, "references": refs}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(document, ensure_ascii=False), encoding="utf-8")
    return path


def labels(doc, source: str) -> set[str]:
    return {e["label"] for e in doc.edges if e["source"] == source}


class EdgeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.extracted = Path(self.temp.name) / "extracted"
        fixture(self.extracted / "nd" / "document.json")
        self.doc = load_edges(self.extracted)["nd.docx"]

    def test_rules_label_each_role(self):
        expected = {"article:1/clause:1/point:b": "exception", "article:1/clause:2/point:a": "aggravation",
                    "article:1/clause:2/point:b": "owner", "article:1/clause:3/point:a": "consequence",
                    "article:1/clause:3/point:b": "consequence", "article:2/clause:1": "competence",
                    "article:3/clause:1": "other"}
        for source, label in expected.items():
            self.assertEqual(labels(self.doc, source), {label}, source)

    def test_appendix_targets_are_not_edges(self):
        self.assertFalse(any(e["target"].startswith("annex:") for e in self.doc.edges))
        self.assertEqual(self.doc.skipped, 1)

    def test_reverse_matches_the_unit_and_its_clause(self):
        found = dict(self.doc.reverse("article:1/clause:1/point:a"))
        self.assertEqual(found, {"article:1/clause:1/point:b": "exception",
                                 "article:1/clause:2/point:a": "aggravation",
                                 "article:1/clause:2/point:b": "owner",
                                 "article:1/clause:3/point:a": "consequence",
                                 "article:2/clause:1": "competence"})
        # A clause also collects edges into its points; nothing points back into itself.
        clause = dict(self.doc.reverse("article:1/clause:1"))
        self.assertNotIn("article:1/clause:1/point:b", clause)
        self.assertIn("article:1/clause:3/point:a", clause)

    def test_query_dependent_labels(self):
        self.assertTrue(allowed("consequence", "bị phạt bao nhiêu"))
        self.assertFalse(allowed("exception", "bị phạt bao nhiêu"))
        self.assertFalse(allowed("procedure", "bị phạt bao nhiêu"))
        self.assertFalse(allowed("competence", "bị phạt bao nhiêu"))
        self.assertTrue(allowed("competence", "Trưởng Công an xã có thẩm quyền xử phạt không?"))
        self.assertTrue(allowed("owner", "chủ xe giao xe cho người khác thì sao?"))
        self.assertFalse(allowed("owner", "tài xế (không phải chủ xe) bị phạt thế nào?"))
        self.assertTrue(allowed("exception", "bất kỳ", policy="all"))
        self.assertTrue(allowed("other", "bất kỳ"))
        self.assertFalse(allowed("other", "bất kỳ", policy="filtered_no_other"))
        self.assertTrue(allowed("consequence", "bất kỳ", policy="filtered_no_other"))
        question = "Đội trưởng Đội Cảnh sát giao thông có được áp dụng biện pháp buộc tái xuất không?"
        self.assertFalse(allowed("competence", question))
        self.assertTrue(allowed("competence", question, competence="wide"))
        self.assertFalse(allowed("competence", "bị phạt bao nhiêu", competence="wide"))


def mini_document(title: str, texts: list[str], refs: list[tuple[int, str, int]]) -> dict:
    """One article whose clause ``i`` has text ``texts[i]``; refs are (source clause, cited text, target clause)."""
    blocks = [{"id": "h", "type": "paragraph", "text": f"Điều 1. {title}", "numbering": None}]
    blocks += [{"id": f"c{i}", "type": "paragraph", "text": t, "numbering": None} for i, t in enumerate(texts)]
    nodes = [{"id": "document", "kind": "document", "parent_id": None, "title": "", "block_ids": []},
             {"id": "article:1", "kind": "article", "parent_id": "document", "title": title, "block_ids": ["h"]}]
    nodes += [{"id": f"article:1/clause:{i}", "kind": "clause", "parent_id": "article:1", "title": "",
               "block_ids": [f"c{i}"]} for i in range(len(texts))]
    references = []
    for n, (src, value, dst) in enumerate(refs):
        start = texts[src].index(value)
        references.append({"id": f"r{n}", "source_node_id": f"article:1/clause:{src}", "source_block_id": f"c{src}",
                           "span": {"start": start, "end": start + len(value)}, "text": value,
                           "scope": "internal_explicit", "status": "resolved",
                           "target_ids": [f"article:1/clause:{dst}"]})
    return {"source": {"filename": "x.docx"}, "blocks": blocks, "structure": {"nodes": nodes},
            "references": references}


class EdgeRuleV3Tests(unittest.TestCase):
    def label(self, title, texts, ref):
        doc = DocumentEdges(mini_document(title, texts, [ref]))
        return doc.edges[0]["label"]

    def test_scope_exception_outside_penalty_clauses(self):
        texts = ["1. Bộ Giao thông vận tải quản lý quốc lộ, trừ trường hợp quy định tại khoản 2 Điều này.",
                 "2. Quốc lộ do địa phương quản lý.", "3. Đối với trường hợp không thuộc quy định tại khoản 2 Điều này, áp dụng khoản 1."]
        self.assertEqual(self.label("Quản lý đường bộ", texts, (0, "khoản 2 Điều này", 1)), "exception")
        self.assertEqual(self.label("Quản lý đường bộ", texts, (2, "khoản 2 Điều này", 1)), "exception")

    def test_point_deduction_and_distant_except_are_not_exceptions(self):
        texts = ["1. Ngoài việc bị phạt tiền, còn bị trừ điểm giấy phép lái xe theo khoản 2 Điều này.",
                 "2. Phạt tiền đối với hành vi vượt đèn đỏ.",
                 "3. Áp dụng cho mọi xe, trừ xe ưu tiên. Mức phạt theo khoản 2 Điều này."]
        self.assertEqual(self.label("Xử phạt", texts, (0, "khoản 2 Điều này", 1)), "consequence")
        self.assertEqual(self.label("Quy định chung", texts, (2, "khoản 2 Điều này", 1)), "other")

    def test_scope_exception_wins_over_clause_role(self):
        # Một khoản hình thức bổ sung hay tạm giữ có thể loại trừ chính hành vi ở đích
        # (NĐ 168: điểm a khoản 9 Điều 13, điểm c khoản 17 Điều 32, điểm c khoản 3 Điều 48).
        texts = ["1. Phạt tiền đối với hành vi điều khiển xe quá niên hạn chở khách.",
                 "2. Ngoài việc bị phạt tiền, còn bị tịch thu phương tiện khi điều khiển xe quá niên hạn, "
                 "trừ hành vi quy định tại khoản 1 Điều này."]
        self.assertEqual(self.label("Xử phạt người điều khiển xe ô tô", texts, (1, "khoản 1 Điều này", 0)), "exception")
        held = ["1. Tạm giữ phương tiện đối với hành vi không có giấy phép lái xe.",
                "2. Trả lại phương tiện nếu người vi phạm (trừ trường hợp quy định tại khoản 1 Điều này) "
                "xuất trình được giấy tờ."]
        self.assertEqual(self.label("Tạm giữ phương tiện, giấy tờ", held, (1, "khoản 1 Điều này", 0)), "exception")
        # Không có dấu hiệu loại trừ thì vẫn là hệ quả/ngăn chặn như trước.
        plain = [texts[0], "2. Ngoài việc bị phạt tiền, còn bị tịch thu phương tiện khi vi phạm khoản 1 Điều này."]
        self.assertEqual(self.label("Xử phạt người điều khiển xe ô tô", plain, (1, "khoản 1 Điều này", 0)),
                         "consequence")
        held[1] = "2. Tạm giữ phương tiện đến 07 ngày đối với hành vi quy định tại khoản 1 Điều này."
        self.assertEqual(self.label("Tạm giữ phương tiện, giấy tờ", held, (1, "khoản 1 Điều này", 0)), "preventive")

    def test_remedy_inside_procedure_article_is_consequence(self):
        texts = ["1. Thực hiện hành vi vi phạm quy định tại khoản 2 Điều này thì buộc hạ phần hàng quá tải.",
                 "2. Phạt tiền đối với hành vi chở quá tải.",
                 "3. Trường hợp vi phạm khoản 2 Điều này thì lập biên bản."]
        title = "Thủ tục xử phạt, nguyên tắc xử phạt"
        self.assertEqual(self.label(title, texts, (0, "khoản 2 Điều này", 1)), "consequence")
        self.assertEqual(self.label(title, texts, (2, "khoản 2 Điều này", 1)), "procedure")


class MethodTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        extracted = Path(self.temp.name) / "extracted"
        path = fixture(extracted / "nd" / "document.json")
        graph = Graph(build_graph(path))
        self.corpus = build_corpus(graph, "point")
        self.method = StrucKG(graph, self.corpus, load_edges(extracted))
        self.unit = next(c for c in self.corpus if c["node_id"] == "nd.docx::article:1/clause:1/point:a")

    def expanded(self, query, config=MAIN):
        return [x["node_id"].split("::")[1] for x in self.method.expansions(self.unit, query, config)]

    def test_main_config_follows_consequences_and_second_hop_only(self):
        got = self.expanded("Không đội mũ bảo hiểm bị phạt thế nào?")
        self.assertEqual(set(got), {"article:1/clause:2/point:a", "article:1/clause:3/point:a",
                                    "article:1/clause:3/point:b"})

    def test_ablations_change_what_is_followed(self):
        query = "Không đội mũ bảo hiểm bị phạt thế nào?"
        self.assertEqual(self.expanded(query, ABLATIONS["no_reverse"]), [])
        self.assertNotIn("article:1/clause:3/point:b", self.expanded(query, ABLATIONS["no_second_hop"]))
        everything = set(self.expanded(query, ABLATIONS["no_filter"]))
        self.assertTrue({"article:1/clause:1/point:b", "article:1/clause:2/point:b",
                         "article:2/clause:1"} <= everything)
        self.assertIn("article:2/clause:1", self.expanded("Công an xã có thẩm quyền xử phạt không?"))

    def test_expansions_render_the_clause_lead_in(self):
        consequence = next(x for x in self.method.expansions(self.unit, "phạt", MAIN)
                           if x["node_id"].endswith("article:1/clause:3/point:a"))
        self.assertIn("Ngoài việc bị phạt tiền", consequence["text"])
        self.assertIn("02 điểm", consequence["text"])

    def test_breadcrumb_text_replaces_the_article_heading_only(self):
        from scripts.struckg.contextual import contextual_text
        text = contextual_text(self.method.graph, self.unit)
        first, *rest = text.split("\n")
        self.assertEqual(first, "Nghị định 1/2024/NĐ-CP > Điều 1: Xử phạt người điều khiển xe mô tô"
                                " > khoản 1 > điểm a")
        self.assertEqual(rest, self.unit["text"].split("\n")[1:])
        self.assertIn("Phạt tiền từ 100.000", rest[0])

    def test_bm25_search_and_budgeted_assembly(self):
        config = MAIN.with_(retrieval="bm25")
        result = self.method.search("không đội mũ bảo hiểm", top_k=3, config=config)
        self.assertEqual(result["results"][0]["chunk"]["node_id"], self.unit["node_id"])
        for budget in (15, 40, 1000):
            context = self.method.assemble(result, budget)
            self.assertLessEqual(context["words"], budget)
        full = self.method.assemble(result, 1000)
        self.assertIn("Không đội mũ bảo hiểm", full["text"])
        self.assertIn("02 điểm", full["text"])
        # A unit that does not fit is skipped together with its expansions.
        self.assertNotIn("02 điểm", self.method.assemble(result, 15)["text"])


if __name__ == "__main__":
    unittest.main()
