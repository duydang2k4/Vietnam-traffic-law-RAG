import contextlib
import io
import json
import shutil
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest import mock

from scripts import reproduce


def args(**kw):
    base = dict(download_model=False, batch_size=4, results_dir=reproduce.RESULTS)
    return Namespace(**{**base, **kw})


class ReproduceTests(unittest.TestCase):
    def test_all_runs_cpu_stages_only(self):
        self.assertEqual(reproduce.ALL, ("extract", "questions", "report", "check"))

    def test_main_pipeline_reads_and_writes_main_folders(self):
        extract = reproduce.commands("extract", args())
        self.assertEqual(extract[0][:5], ["scripts.legal_extractor", "--input", str(reproduce.RAW),
                                          "--output", str(reproduce.EXTRACTED)])
        self.assertIn("length", extract[1])
        compare = next(s for s in reproduce.commands("compare", args()) if isinstance(s, list))
        self.assertEqual(compare[compare.index("--questions") + 1], str(Path("data/evaluation/reference_questions_test_122.json")))
        self.assertEqual(compare[compare.index("--output") + 1], str(reproduce.RESULTS / "comparison_122.json"))
        self.assertTrue((reproduce.ROOT / reproduce.DEV_REPORT).is_file())
        index = reproduce.commands("index", args(batch_size=2))
        self.assertEqual(index[0][index[0].index("--batch-size") + 1], "1")
        self.assertTrue(all(step[step.index("--batch-size") + 1] == "2" for step in index[1:]))

    def test_report_includes_test_200(self):
        self.assertIn(["scripts.evaluation.scenario_v5.report_200"], reproduce.commands("report", args()))

    def test_dry_run_executes_nothing(self):
        out = io.StringIO()
        with mock.patch.object(reproduce.subprocess, "run") as run, \
                mock.patch.object(reproduce.migrate, "questions") as questions, contextlib.redirect_stdout(out):
            self.assertEqual(reproduce.main(["all", "index", "compare", "--dry-run"]), 0)
        run.assert_not_called()
        questions.assert_not_called()
        self.assertIn("migrate_test_122.questions()", out.getvalue())
        self.assertIn("scenario_v5.merge_sets.main()", out.getvalue())

    def test_diff_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref, new = Path(tmp) / "ref", Path(tmp) / "new"
            ref.mkdir()
            new.mkdir()
            data = {"per_question": {"x|q": [{"id": "A", "coverage@1000w": 0.5}]}}
            (ref / "comparison_122.json").write_text(json.dumps(data), encoding="utf-8")
            shutil.copy(ref / "comparison_122.json", new / "comparison_122.json")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(reproduce.diff_results(new, ref, "coverage@1000w"), 0)
                data["per_question"]["x|q"][0]["coverage@1000w"] = 0.4
                (new / "comparison_122.json").write_text(json.dumps(data), encoding="utf-8")
                self.assertEqual(reproduce.diff_results(new, ref, "coverage@1000w"), 1)

    def test_diff_refuses_committed_results(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            reproduce.main(["diff"])


if __name__ == "__main__":
    unittest.main()
