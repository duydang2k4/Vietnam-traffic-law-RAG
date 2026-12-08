from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.legal_kg.graph import Graph, build_corpus, build_graph
from scripts.struckg import ABLATIONS, MAIN, StrucKG, allowed, load_edges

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
