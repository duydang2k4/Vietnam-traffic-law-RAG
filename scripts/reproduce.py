"""Tái lập toàn bộ kết quả của luận văn theo từng bước, từ DOCX tới hình/bảng trong ``thesis/``.

    python -m scripts.reproduce <bước> [<bước> ...] [--dry-run]

Các bước, theo thứ tự (chi tiết và thời gian chạy: ``docs/tai_lap.md``):

  extract    DOCX -> data/extracted, data/strucchunks (chiến lược ``length`` của baseline), data/legal_kg
             (đồ thị + corpus). Chỉ CPU, vài giây. Chỉ chạy khi các DOCX ở --raw-dir khớp SHA-256 với
             tệp nguồn ghi trong data/extracted; data/raw hiện là kho ngày 17/12/2026 nên bị chặn
             (kho đó dùng ``python -m scripts.evaluation.refresh_122``).
  index      Chỉ mục BM25/BGE-M3 của StrucChunk, chỉ mục dense Legal KG cho 5 cấp, chỉ mục nhúng breadcrumb
             của StrucKG. Cần model BGE-M3 (thêm --download-model nếu chưa có); bước lâu nhất.
  questions  Bộ câu hỏi v3/v4, chia dev/test, bộ test 122 câu và tệp CSV nội dung. Phiếu duyệt
             (review.md, blind_labelling.md) không bị ghi đè.
  compare    Chạy mọi hệ thống trên v2 dev/test, v3 dev/test, v4. Cần chỉ mục; GPU 4 GB: ~3 phút/30 câu.
             --results-dir để ghi ra thư mục khác thay vì ghi đè kết quả đã commit.
  report     report_v4.json, hình/bảng (docs/thesis_results, docs/so_do_kien_truc) và đồng bộ sang thesis/.
  check      Kiểm thử đơn vị, kiểm tra thesis/ đã đồng bộ, liệt kê tệp kết quả khác bản đã commit.
  all        questions report check (không gồm extract vì cần kho gốc, index và compare vì cần GPU).

So kết quả chạy lại với kết quả đã commit (chỉ số chính của mọi cấu hình, từng câu):

    python -m scripts.reproduce compare --results-dir <thư mục>
    python -m scripts.reproduce diff --results-dir <thư mục>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = Path("data/raw")
EXTRACTED = Path("data/extracted")
# Commit cuối cùng mà data/raw chỉ chứa 8 tệp của kho gốc ngày 10/12/2026.
ORIGINAL_RAW_COMMIT = "41485fe"
EVAL = Path("data/evaluation")
RESULTS = EVAL / "chunking_comparison"
KG_LEVELS = ("sentence", "point", "clause", "article", "naive100w")
STAGES = ("extract", "index", "questions", "compare", "report", "check")
ALL = ("questions", "report", "check")


def commands(stage: str, args) -> list[list[str]]:
    dl = ["--download-model"] if args.download_model else []
    bs = ["--batch-size", str(args.batch_size)]
    if stage == "extract":
        return [["scripts.legal_extractor", "--input", str(args.raw_dir), "--output", str(EXTRACTED)],
                # Baseline StrucChunk dùng cách tách theo độ dài của bài gốc; mặc định CLI (structural) KHÔNG phải baseline.
                ["scripts.strucchunk", "--input", "data/extracted", "--output", "data/strucchunks",
                 "--split-strategy", "length"],
                ["scripts.legal_kg", "build", "--input", "data/extracted", "--output", "data/legal_kg", "--level", "all"]]
    if stage == "index":
        return [["scripts.legal_extractor.retrieval", "build", "--input", "data/strucchunks",
                 "--index", "data/retrieval_index", *bs, *dl],
                *(["scripts.legal_kg", "index", "--dir", "data/legal_kg", "--level", level,
                   "--backend", "sentence-transformers", *bs, *dl] for level in KG_LEVELS),
                ["scripts.struckg", "index-contextual", "--kg-dir", "data/legal_kg", *bs]]
    if stage == "questions":
        return [["scripts.evaluation.scenario_v3.build_questions"],
                ["scripts.evaluation.make_split"],  # v2: mặc định
                ["scripts.evaluation.make_split", "--questions", str(EVAL / "reference_questions_v3.json"),
                 "--output", str(EVAL / "split_v3.json"), "--stratify", "type", "--dev-count", "30",
                 "--seed", "v3-167"],
                ["scripts.evaluation.scenario_v4.build_reference"],
                ["scripts.evaluation.scenario_v4.build_test_set"],
                ["scripts.evaluation.scenario_v4.export_test_csv"]]
    if stage == "compare":
        out = Path(args.results_dir)
        cmp_ = ["scripts.evaluation.compare_strucchunk_legal_kg"]
        v3 = ["--questions", str(EVAL / "reference_questions_v3.json"), "--split-file", str(EVAL / "split_v3.json")]
        return [[*cmp_, "--split", "dev", "--output", str(out / "comparison_dev.json")],
                [*cmp_, "--split", "test", "--output", str(out / "comparison_test.json")],
                [*cmp_, *v3, "--split", "dev", "--output", str(out / "comparison_v3_dev.json")],
                [*cmp_, *v3, "--split", "test", "--output", str(out / "comparison_v3_test.json")],
                # v4 không có dev riêng: dùng lại cấu hình đã chọn trên dev v3 (preregistration.md mục 5).
                [*cmp_, "--questions", str(EVAL / "reference_questions_v4.json"), "--split", "all",
                 "--fields", "question_no_quote", "--dev-report", str(out / "comparison_v3_dev.json"),
                 "--output", str(out / "comparison_v4.json")]]
    if stage == "report":
        return [["scripts.evaluation.scenario_v4.report"],
                ["scripts.evaluation.scenario_v4.make_figures"],
                ["scripts.evaluation.make_thesis_figures"],
                ["scripts.evaluation.make_architecture_diagrams"],
                ["scripts.sync_thesis_assets"]]
    if stage == "check":
        return [["unittest", "discover", "-s", "tests"],
                ["scripts.sync_thesis_assets", "--check"]]
    raise ValueError(stage)


def raw_mismatch(raw_dir: Path, extracted_dir: Path) -> list[str]:
    """Liệt kê khác biệt giữa các DOCX ở ``raw_dir`` và tệp nguồn đã trích xuất trong ``extracted_dir``."""
    raw = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
           for p in sorted(Path(raw_dir).glob("*.docx")) if not p.name.startswith("~$")}
    done = {}
    for path in sorted(Path(extracted_dir).glob("*/document.json")):
        source = json.loads(path.read_text(encoding="utf-8"))["source"]
        done[source["filename"]] = source["sha256"]
    problems = [f"thiếu {name}" for name in sorted(done.keys() - raw.keys())]
    problems += [f"thừa {name}" for name in sorted(raw.keys() - done.keys())]
    problems += [f"khác nội dung {name}" for name in sorted(raw.keys() & done.keys()) if raw[name] != done[name]]
    return problems


def raw_error(raw_dir: Path, problems: list[str]) -> str:
    shown = "; ".join(problems[:6]) + (f"; và {len(problems) - 6} khác biệt khác" if len(problems) > 6 else "")
    return (f"LỖI: {raw_dir} không khớp kho gốc đã trích xuất trong {EXTRACTED} ({shown}).\n"
            f"Bước extract sẽ ghi đè {EXTRACTED} và {Path('data/strucchunks')} nên đã dừng.\n"
            "- Kho ngày 17/12/2026 trong data/raw: dùng python -m scripts.evaluation.refresh_122.\n"
            f"- Dựng lại kho gốc: lấy data/raw ở commit {ORIGINAL_RAW_COMMIT} ra thư mục riêng rồi thêm "
            "--raw-dir <thư mục> (xem docs/tai_lap.md).")


def run(module_args: list[str], dry_run: bool) -> None:
    cmd = [sys.executable, "-m", *module_args]
    print("$ python -m " + " ".join(module_args), flush=True)
    if not dry_run:
        subprocess.run(cmd, cwd=ROOT, check=True)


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
    parser.add_argument("--batch-size", type=int, default=1, help="index: batch nhúng (GPU 4 GB: 1).")
    parser.add_argument("--results-dir", type=Path, default=RESULTS,
                        help="compare/diff: thư mục kết quả (mặc định ghi đè kết quả đã commit).")
    parser.add_argument("--metric", default="coverage@1000w", help="diff: chỉ số so sánh từng câu.")
    parser.add_argument("--raw-dir", type=Path, default=RAW,
                        help="extract: thư mục DOCX của kho gốc (phải khớp SHA-256 với data/extracted).")
    args = parser.parse_args(argv)
    stages = [s for stage in args.stages for s in (ALL if stage == "all" else (stage,))]
    for stage in stages:
        if stage == "diff":
            if Path(args.results_dir).resolve() == (ROOT / RESULTS).resolve():
                parser.error("diff cần --results-dir là thư mục kết quả chạy lại (khác kết quả đã commit).")
            return diff_results(Path(args.results_dir), ROOT / RESULTS, args.metric)
        print(f"\n== {stage} ==", flush=True)
        if stage == "extract":
            problems = raw_mismatch(ROOT / args.raw_dir, ROOT / EXTRACTED)
            if problems:
                print(raw_error(args.raw_dir, problems), file=sys.stderr)
                if not args.dry_run:
                    return 1
        if stage == "compare" and not args.dry_run:
            Path(args.results_dir).mkdir(parents=True, exist_ok=True)
        try:
            for cmd in commands(stage, args):
                run(cmd, args.dry_run)
        except subprocess.CalledProcessError as exc:
            print(f"LỖI ở bước {stage}: {' '.join(exc.cmd[2:])} (mã {exc.returncode})", file=sys.stderr)
            return exc.returncode or 1
        if stage == "check" and not args.dry_run:
            changed_outputs()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
