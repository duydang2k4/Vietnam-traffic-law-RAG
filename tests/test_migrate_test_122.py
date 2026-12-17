"""Kiểm tra bộ test 122 câu đã chuyển sang kho văn bản ngày 17/12/2026."""
import csv
import hashlib
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts.evaluation.migrate_test_122 import CSV, EVAL, ORIGINAL, QUESTIONS, RAW, TEST, load
from scripts.legal_extractor.__main__ import metadata
from scripts.legal_extractor.docx_reader import read_docx
from scripts.legal_extractor.structure import build_structure


class MigrateTest122Test(unittest.TestCase):
    def test_number(self):
        def para(i, text):
            return {"id": str(i), "type": "paragraph", "text": text}

        blocks = [para(i, "") for i in range(30)]
        blocks.append(para(30, "Số: 49/VBHN-VPQH"))
        doc = metadata({"blocks": blocks})
        self.assertEqual((doc["number"], doc["number_evidence"]), ("49/VBHN-VPQH", "30"))
        title = para(0, "NGHỊ ĐỊNH SỐ 151/2024/NĐ-CP")
        self.assertEqual(metadata({"blocks": [title]})["number"], "151/2024/NĐ-CP")
        self.assertIsNone(metadata({"blocks": [para(0, "Theo Luật số 35/2024/QH15")]})["number"])

    def test_membership(self):
        old = load(ORIGINAL / TEST)["questions"]
        new = load(EVAL / TEST)["questions"]
        self.assertEqual(len(new), 122)
        self.assertEqual(len({q["id"] for q in new}), 122)
        for field in ("id", "category", "type", "stratum"):
            self.assertEqual([q[field] for q in old], [q[field] for q in new])
        self.assertEqual(Counter(q["stratum"] for q in new), {"xu_phat": 63, "khac": 59})
        self.assertEqual({q["id"] for q, r in zip(new, old) if q["question"] != r["question"]}, set(QUESTIONS))
        self.assertEqual(len(QUESTIONS), 8)
        with (EVAL / CSV).open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([r["ma_cau"] for r in rows], [q["id"] for q in new])
        for q, r in zip(new, rows):
            self.assertEqual(q["question"], q["question_no_quote"])
            self.assertEqual(q["question"], r["cau_hoi"])
            self.assertEqual(q["document"]["source_filename"], r["tep_van_ban_goc"])
            self.assertNotIn("None", r["van_ban"])
            self.assertNotIn("đã bị bãi bỏ", r["noi_dung_bang_chung"].lower())

    def test_evidence_from_raw(self):
        test = load(EVAL / TEST)
        raw = RAW
        hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in raw.glob("*.docx")
                  if not p.name.startswith("~$")}
        self.assertEqual(hashes, test["sources_sha256"])
        self.assertEqual(len(hashes), 14)
        cache = {}
        for q in test["questions"]:
            filename = q["document"]["source_filename"]
            self.assertEqual(Path(filename).stem, q["document"]["id"])
            if filename not in cache:
                with tempfile.TemporaryDirectory() as tmp:
                    structure = build_structure(read_docx(raw / filename, Path(tmp)))
                cache[filename] = {n["id"]: n for n in structure["nodes"]}
            nodes = cache[filename]
            gold = q["gold_evidence"]
            self.assertEqual(q["reference"]["source_node_id"], gold[0]["node_id"])
            self.assertEqual(q["reference"]["target_node_ids"], [g["node_id"] for g in gold])
            self.assertEqual(q["gold_source_block_ids"], gold[0]["block_ids"])
            for g in gold:
                n = nodes[g["node_id"]]
                self.assertTrue(n["block_ids"])
                self.assertTrue(set(n["block_ids"]) <= set(g["block_ids"]))
                prefix = n["id"] + "/"
                allowed = {b for k, v in nodes.items() if k == n["id"] or k.startswith(prefix)
                           for b in v["block_ids"]}
                if n["kind"] == "point":
                    allowed.update(nodes[n["parent_id"]]["block_ids"])
                self.assertEqual(allowed, set(g["block_ids"]), q["id"])
        nd = cache["nghi_dinh_168_2024_nd_cp_tu_hop_nhat.docx"]
        self.assertFalse(any("~" in key for key in nd))
        for key in ("article:16/clause:2/point:d", "article:40/clause:3/point:d"):
            self.assertIn(key, nd)
