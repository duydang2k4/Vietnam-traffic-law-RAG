import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import sync_thesis_assets as sync


class CsvToTabularTest(unittest.TestCase):
    def test_escapes_and_aligns(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "bang.csv"
            src.write_text("\ufeffHệ thống,Cấu hình,Δ cov,KTC 95%\n"
                           "StrucKG − Legal KG,legal_kg|point|dense|combined,-0.017,[-0.102; 0.068]\n",
                           encoding="utf-8")
            with mock.patch.object(sync, "ROOT", Path(tmp)):
                tex = sync.csv_to_tabular(src).decode("utf-8")
        self.assertIn(r"\begin{tabular}{@{}llrr@{}}", tex)
        self.assertIn(r"$\Delta$ cov & KTC 95\%", tex)
        self.assertIn(r"StrucKG $-$ Legal KG", tex)
        self.assertIn(r"\texttt{legal\_kg\textbar{}point\textbar{}dense\textbar{}combined}", tex)
        self.assertIn(r"& $-$0.017 & {}[-0.102; 0.068] \\", tex)


if __name__ == "__main__":
    unittest.main()
