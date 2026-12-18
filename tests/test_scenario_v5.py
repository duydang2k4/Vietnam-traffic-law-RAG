"""Kiểm tra bộ câu hỏi v5 (10 dev, 78 test): lấy mẫu tái lập được, tách dev/test, câu hỏi và nhãn nháp hợp lệ."""
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts.evaluation.migrate_test_122 import DEV, EVAL, TEST, load, sources
from scripts.evaluation.scenario_v3.build_candidates import article_of
from scripts.evaluation.scenario_v3.build_questions import NUMBERED, longest_common_run, words
from scripts.evaluation.scenario_v5 import blind_agreement, build_reference, merge_sets, sample_seeds
from scripts.evaluation.scenario_v5.check_questions import blind_ids

OUT = EVAL / "scenario_v5"


class ScenarioV5Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.seeds = load(OUT / "seeds.json")
        cls.questions = load(OUT / "questions_draft.json")["questions"]
        cls.gold = load(OUT / "gold.json")

    def test_sampling_is_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "seeds.json"
            sample_seeds.main(["--output", str(out)])
            self.assertEqual(json.loads(out.read_text(encoding="utf-8")), self.seeds)

    def test_composition(self):
        seeds = self.seeds["seeds"]
        self.assertEqual(Counter((s["split"], s["stratum"]) for s in seeds),
                         {("dev", "xu_phat"): 2, ("dev", "khac"): 8, ("test", "xu_phat"): 30, ("test", "khac"): 48})
        self.assertEqual(Counter(s["group"] for s in seeds if s["split"] == "test"), Counter(sample_seeds.TEST_PLAN))
        self.assertEqual(Counter(s["group"] for s in seeds if s["split"] == "dev"), Counter(sample_seeds.DEV_PLAN))
        for d in sample_seeds.NEW_DOCS:
            self.assertTrue(any(s["document"] == d for s in seeds if s["split"] == "test"))

    def test_split_separation(self):
        seeds = self.seeds["seeds"]
        source = lambda name: {(q["document"]["id"], q["reference"]["source_node_id"]) for q in load(EVAL / name)["questions"]}
        old_sources = source(TEST) | source(DEV)
        dev_articles = {(d, article_of(u)) for d, u in source(DEV)}
        dev_articles |= {(s["document"], article_of(s["node_id"])) for s in seeds if s["split"] == "dev"}
        test_articles = {(d, article_of(u)) for d, u in source(TEST)}
        for s in seeds:
            key = (s["document"], s["node_id"])
            self.assertNotIn(key, old_sources, s["seed_id"])
            if s["split"] == "test":
                self.assertNotIn((s["document"], article_of(s["node_id"])), dev_articles, s["seed_id"])
            else:
                self.assertNotIn((s["document"], article_of(s["node_id"])), test_articles, s["seed_id"])

    def test_questions(self):
        seeds = {s["seed_id"]: s for s in self.seeds["seeds"]}
        self.assertEqual({q["id"] for q in self.questions}, set(seeds))
        for q in self.questions:
            self.assertIsNone(NUMBERED.search(q["question"]), q["id"])
            self.assertLessEqual(longest_common_run(words(q["question"]), words(seeds[q["id"]]["text"])), 7, q["id"])
        blind = blind_ids(self.seeds["seeds"])
        self.assertEqual(Counter(seeds[i]["stratum"] for i in blind), {"xu_phat": 6, "khac": 9})
        self.assertTrue(all(seeds[i]["split"] == "test" for i in blind))

    def test_reference(self):
        questions = {q["id"]: q["question"] for q in self.questions}
        seeds = {s["seed_id"]: s for s in self.seeds["seeds"]}
        rows, _, problems = build_reference.build(self.gold, questions, seeds, max_copy=8)
        self.assertEqual(problems, [])
        self.assertEqual(len(rows), 88)
        for q in rows:
            self.assertEqual(q["stratum"], seeds[q["id"]]["stratum"])
            self.assertTrue(all(e["block_ids"] for e in q["gold_evidence"]), q["id"])
        saved = load(OUT / "reference_questions_v5.json")["questions"]
        self.assertEqual(saved, rows)

    def test_review_frozen(self):
        self.assertTrue(self.gold["label_status"].startswith("author_reviewed"))
        self.assertFalse([k for k, v in self.gold["questions"].items() if "needs_decision" in v])

    def test_blind_agreement(self):
        blind = blind_agreement.parse((OUT / "blind_labelling.md").read_text(encoding="utf-8"))
        self.assertEqual(sorted(blind), sorted(blind_ids(self.seeds["seeds"])))
        result = blind_agreement.compare(blind, self.gold)
        saved = load(OUT / "blind_agreement.json")
        self.assertEqual({k: saved[k] for k in result}, result)

    def test_merged_sets(self):
        dev40, test200 = merge_sets.merge(load(EVAL / TEST), load(EVAL / DEV), load(OUT / "reference_questions_v5.json"),
                                          sources())
        self.assertEqual(load(EVAL / merge_sets.DEV_40), dev40)
        self.assertEqual(load(EVAL / merge_sets.TEST_200), test200)
        self.assertEqual([q["id"] for q in test200["questions"][:122]], [q["id"] for q in load(EVAL / TEST)["questions"]])


if __name__ == "__main__":
    unittest.main()
