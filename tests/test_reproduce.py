import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import reproduce


def write_doc(extracted: Path, raw: Path, name: str, content: bytes, sha: str | None = None) -> None:
    (raw / name).write_bytes(content)
    folder = extracted / Path(name).stem
    folder.mkdir(parents=True)
    source = {"filename": name, "sha256": sha or hashlib.sha256(content).hexdigest()}
    (folder / "document.json").write_text(json.dumps({"source": source}), encoding="utf-8")


class RawGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        base = Path(self.temp.name)
        self.raw, self.extracted = base / "raw", base / "extracted"
        self.raw.mkdir()
        self.extracted.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def test_matching_sources_pass(self):
        write_doc(self.extracted, self.raw, "a.docx", b"a")
        write_doc(self.extracted, self.raw, "b.docx", b"b")
        (self.raw / "~$a.docx").write_bytes(b"lock")
        self.assertEqual(reproduce.raw_mismatch(self.raw, self.extracted), [])

    def test_missing_extra_and_changed_sources_are_reported(self):
        write_doc(self.extracted, self.raw, "a.docx", b"a")
        write_doc(self.extracted, self.raw, "b.docx", b"b", sha="0" * 64)
        write_doc(self.extracted, self.raw, "c.docx", b"c")
        (self.raw / "c.docx").unlink()
        (self.raw / "moi.docx").write_bytes(b"new")
        self.assertEqual(reproduce.raw_mismatch(self.raw, self.extracted),
                         ["thiếu c.docx", "thừa moi.docx", "khác nội dung b.docx"])

    def test_extract_stops_before_running_on_mismatch(self):
        (self.raw / "moi.docx").write_bytes(b"new")
        err = io.StringIO()
        with mock.patch.object(reproduce, "run") as run, contextlib.redirect_stderr(err):
            code = reproduce.main(["extract", "--raw-dir", str(self.raw)])
        self.assertEqual(code, 1)
        run.assert_not_called()
        self.assertIn("refresh_122", err.getvalue())
        self.assertIn(reproduce.ORIGINAL_RAW_COMMIT, err.getvalue())

    def test_all_does_not_extract(self):
        self.assertNotIn("extract", reproduce.ALL)


if __name__ == "__main__":
    unittest.main()
