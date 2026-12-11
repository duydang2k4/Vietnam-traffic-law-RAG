import tempfile
import unittest
from pathlib import Path

from scripts.evaluation.safe_io import write_human_file


class WriteHumanFileTest(unittest.TestCase):
    def test_keeps_reviewed_file_unless_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "review.md"
            self.assertTrue(write_human_file(path, "- [ ] a\n"))
            path.write_text("- [x] a\nNhận xét: đúng\n", encoding="utf-8")  # người dùng đã duyệt
            self.assertFalse(write_human_file(path, "- [ ] a\n"))
            self.assertIn("[x]", path.read_text(encoding="utf-8"))
            self.assertTrue(write_human_file(path, "- [ ] a\n", overwrite=True))
            self.assertEqual(path.read_text(encoding="utf-8"), "- [ ] a\n")

    def test_same_content_is_not_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "review.md"
            path.write_text("x", encoding="utf-8")
            self.assertTrue(write_human_file(path, "x"))


if __name__ == "__main__":
    unittest.main()
