"""Tái lập kết quả của luận văn theo từng bước, từ DOCX trong ``data/raw`` tới bảng và hình.

    python -m scripts.reproduce <bước> [<bước> ...] [--dry-run]

Các bước, theo thứ tự (chi tiết và thời gian chạy: ``docs/tai_lap.md``):

  extract    data/raw (13 văn bản và 1 phụ lục, ngày 17/12/2026) -> data/extracted, data/strucchunks
             (chiến lược ``length`` của baseline), data/legal_kg (đồ thị + corpus). Chỉ CPU.
  index      Chỉ mục BM25/BGE-M3 của StrucChunk, chỉ mục dense Legal KG cấp point và naive100w, chỉ mục
             nhúng breadcrumb của StrucKG. Cần model BGE-M3 (thêm --download-model nếu chưa có).
  questions  Chuyển bộ test 122 câu và tập dev 30 câu đã duyệt của kho gốc sang kho mới:
             reference_questions_test_122.json, reference_questions_dev_30.json và hai CSV trong data/evaluation;
             rồi gộp với bộ v5 đã duyệt (data/evaluation/scenario_v5) thành reference_questions_dev_40.json,
             reference_questions_test_200.json và hai CSV.
  compare    Chạy 4 hệ thống, các biến thể và ablation trên 122 câu, cấu hình chọn trên dev v3 của kho gốc.
             Cần chỉ mục; GPU 4 GB: khoảng 3 phút. --results-dir để ghi ra thư mục khác.
  report     Bảng tổng hợp data/evaluation/ket_qua/ket_qua.md, bảng và hình docs/thesis_results/bo_test_122
             và docs/thesis_results/bo_test_200 (từ comparison_200.json, chạy một lần theo
             scenario_v5/preregistration.md), sơ đồ kiến trúc, đồng bộ sang thesis/.
  check      Kiểm thử đơn vị, kiểm tra thesis/ đã đồng bộ, liệt kê tệp kết quả khác bản đã commit.
  all        extract questions report check (không gồm index và compare vì cần GPU).

So kết quả chạy lại với kết quả đã commit (chỉ số chính của mọi cấu hình, từng câu):

    python -m scripts.reproduce compare --results-dir <thư mục>
    python -m scripts.reproduce diff --results-dir <thư mục>

Kho gốc ngày 10/12/2026 nằm ở data/ban_goc_20261210/ dưới dạng ảnh chụp đóng băng (xem README ở đó).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from .evaluation import migrate_test_122 as migrate
from .evaluation.scenario_v5 import merge_sets

ROOT = Path(__file__).resolve().parents[1]
RAW = Path("data/raw")
EXTRACTED = Path("data/extracted")
STRUCCHUNKS = Path("data/strucchunks")
LEGAL_KG = Path("data/legal_kg")
RETRIEVAL_INDEX = Path("data/retrieval_index")
EVAL = Path("data/evaluation")
RESULTS = EVAL / "ket_qua"
QUESTIONS = EVAL / migrate.TEST
# Cấu hình Legal KG và StrucKG đã chọn trên dev v3 của kho gốc, dùng lại cho kho mới.
DEV_REPORT = Path("data/ban_goc_20261210/evaluation/chunking_comparison/comparison_v3_dev.json")
FIGURES = Path("docs/thesis_results/bo_test_122")
KG_LEVELS = ("point", "naive100w")
STAGES = ("extract", "index", "questions", "compare", "report", "check")
ALL = ("extract", "questions", "report", "check")


def commands(stage: str, args) -> list:
    """Danh sách bước con: list[str] là module chạy bằng ``python -m``, tuple là (mô tả, hàm trong tiến trình)."""
    dl = ["--download-model"] if args.download_model else []
    if stage == "extract":
        return [["scripts.legal_extractor", "--input", str(RAW), "--output", str(EXTRACTED)],
                # Baseline StrucChunk dùng cách tách theo độ dài của bài gốc; mặc định CLI (structural) KHÔNG phải baseline.
                ["scripts.strucchunk", "--input", str(EXTRACTED), "--output", str(STRUCCHUNKS),
                 "--split-strategy", "length"],
                ["scripts.legal_kg", "build", "--input", str(EXTRACTED), "--output", str(LEGAL_KG), "--level", "all"]]
    if stage == "index":
        bs = ["--batch-size", str(args.batch_size)]
        return [["scripts.legal_extractor.retrieval", "build", "--input", str(STRUCCHUNKS),
                 "--index", str(RETRIEVAL_INDEX), "--batch-size", "1", *dl],
                *(["scripts.legal_kg", "index", "--dir", str(LEGAL_KG), "--level", level,
                   "--backend", "sentence-transformers", *bs, *dl] for level in KG_LEVELS),
                ["scripts.struckg", "index-contextual", "--kg-dir", str(LEGAL_KG), *bs]]
    if stage == "questions":
        return [("migrate_test_122.questions()", migrate.questions),
                ("scenario_v5.merge_sets.main()", merge_sets.main)]
    if stage == "compare":
        target = Path(args.results_dir) / migrate.COMPARISON
        return [("migrate_test_122.check_sources()", migrate.check_sources),
                ["scripts.evaluation.compare_strucchunk_legal_kg", "--questions", str(QUESTIONS), "--split", "all",
                 "--fields", "question_no_quote", "--kg-levels", ",".join(KG_LEVELS),
                 "--dev-report", str(DEV_REPORT), "--extracted", str(EXTRACTED),
                 "--strucchunk-index", str(RETRIEVAL_INDEX), "--kg-dir", str(LEGAL_KG), "--output", str(target)],
                (f"migrate_test_122.finalize({target})", lambda: migrate.finalize(ROOT / target))]
    if stage == "report":
        return [("migrate_test_122.report()", migrate.report),
                ["scripts.evaluation.scenario_v4.make_figures", "--questions", str(QUESTIONS),
                 "--results", str(RESULTS / migrate.COMPARISON), "--dev", str(DEV_REPORT),
                 "--dev-label", "Tập dev v3 (n = 30, kho gốc)", "--output", str(FIGURES)],
                ["scripts.evaluation.scenario_v5.report_200"],
                ["scripts.evaluation.make_architecture_diagrams"],
                ["scripts.sync_thesis_assets"]]
    if stage == "check":
        return [["unittest", "discover", "-s", "tests"],
                ["scripts.sync_thesis_assets", "--check"]]
    raise ValueError(stage)


def run(step, dry_run: bool) -> None:
    if isinstance(step, tuple):
        label, func = step
        print(f"$ (trong tiến trình) {label}", flush=True)
        if not dry_run:
            func()
        return
    print("$ python -m " + " ".join(step), flush=True)
    if not dry_run:
        subprocess.run([sys.executable, "-m", *step], cwd=ROOT, check=True)


def changed_outputs() -> None:
    paths = ["data/extracted", "data/strucchunks", "data/evaluation", "docs", "thesis"]
    out = subprocess.run(["git", "status", "--porcelain", "--", *paths], cwd=ROOT, capture_output=True,
                         text=True, encoding="utf-8")
    lines = [x for x in out.stdout.splitlines() if x.strip()]
    print("Không có tệp kết quả nào khác bản đã commit." if not lines else
          "Tệp khác bản đã commit (nếu vừa chạy lại pipeline thì đây là phần không tái lập đúng từng byte):\n"
          + "\n".join(lines))


def diff_results(results_dir: Path, reference_dir: Path, metric: str) -> int:
    """So chỉ số ``metric`` từng câu của mọi cấu hình giữa hai thư mục kết quả."""
    worst = 0.0
    found = False
    for ref in sorted(reference_dir.glob("comparison_*.json")):
        new = results_dir / ref.name
        if not new.is_file():
            continue
        found = True
        a = json.loads(ref.read_text(encoding="utf-8"))["per_question"]
        b = json.loads(new.read_text(encoding="utf-8"))["per_question"]
        if set(a) != set(b):
            print(f"{ref.name}: tập cấu hình khác nhau: chỉ có ở bản cũ {sorted(set(a) - set(b))[:5]}, "
                  f"chỉ có ở bản mới {sorted(set(b) - set(a))[:5]}")
        diffs = []
        for key in sorted(set(a) & set(b)):
            old = {r["id"]: r.get(metric) for r in a[key]}
            for r in b[key]:
                if old.get(r["id"]) is not None and r.get(metric) is not None:
                    d = abs(old[r["id"]] - r[metric])
                    if d > 1e-9:
                        diffs.append((d, key, r["id"]))
        worst = max([worst, *(d for d, _, _ in diffs)])
        print(f"{ref.name}: {len(diffs)} cặp (cấu hình, câu) khác ở {metric}"
              + (f"; lớn nhất {max(diffs)[0]:.4f} ({max(diffs)[1]}, {max(diffs)[2]})" if diffs else ""))
    if not found:
        print(f"Không có comparison_*.json nào trong {results_dir}.")
        return 2
    return 0 if worst == 0 else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0],
                                     formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    parser.add_argument("stages", nargs="+", choices=(*STAGES, "all", "diff"))
    parser.add_argument("--dry-run", action="store_true", help="Chỉ in lệnh, không chạy.")
    parser.add_argument("--download-model", action="store_true", help="index: cho phép tải BGE-M3 nếu chưa có.")
    parser.add_argument("--batch-size", type=int, default=4,
                        help="index: batch nhúng của Legal KG và StrucKG (StrucChunk luôn dùng 1).")
    parser.add_argument("--results-dir", type=Path, default=RESULTS,
                        help="compare/diff: thư mục kết quả (mặc định ghi đè kết quả đã commit).")
    parser.add_argument("--metric", default="coverage@1000w", help="diff: chỉ số so sánh từng câu.")
    args = parser.parse_args(argv)
    stages = [s for stage in args.stages for s in (ALL if stage == "all" else (stage,))]
    for stage in stages:
        if stage == "diff":
            if (ROOT / args.results_dir).resolve() == (ROOT / RESULTS).resolve():
                parser.error("diff cần --results-dir là thư mục kết quả chạy lại (khác kết quả đã commit).")
            return diff_results(ROOT / args.results_dir, ROOT / RESULTS, args.metric)
        print(f"\n== {stage} ==", flush=True)
        if stage == "compare" and not args.dry_run:
            (ROOT / args.results_dir).mkdir(parents=True, exist_ok=True)
        try:
            for step in commands(stage, args):
                run(step, args.dry_run)
        except subprocess.CalledProcessError as exc:
            print(f"LỖI ở bước {stage}: {' '.join(exc.cmd[2:])} (mã {exc.returncode})", file=sys.stderr)
            return exc.returncode or 1
        except ValueError as exc:
            print(f"LỖI ở bước {stage}: {exc}", file=sys.stderr)
            return 1
        if stage == "check" and not args.dry_run:
            changed_outputs()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
