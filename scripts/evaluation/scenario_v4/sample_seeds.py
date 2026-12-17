"""Lấy mẫu quy định gốc cho bộ câu hỏi kiểm chứng v4 (xác định, không dựa trên đồ thị dẫn chiếu).

Khác v3: ứng viên v3 được khai thác từ cạnh dẫn chiếu của resolver (câu R luôn có cạnh ngược).
Ở v4, quy định gốc được lấy mẫu đều trên mọi đơn vị lá (điểm; khoản không có điểm) của các
điều, **không đọc** ``references``; nhãn được gán sau bằng cách đọc văn bản.

Phân tầng (cố định trước khi soạn câu hỏi):
* ``xu_phat`` (30): đơn vị hành vi trong các điều "Xử phạt…" của NĐ 168/2024, khoản bắt đầu
  bằng "Phạt tiền…/Phạt cảnh cáo…" (cùng tập 631 đơn vị của thống kê tỉ lệ cạnh ngược).
* ``khac`` (30): mọi đơn vị lá còn lại, chia theo văn bản (``ALLOCATION``).

Quy tắc:
* Bỏ các điều là điều nguồn của câu hỏi dev v3 (dev đã dùng để chỉnh StrucKG) và các điều
  thi hành/hiệu lực (``EXCLUDED_TITLE``).
* Mỗi điều góp tối đa ``PER_ARTICLE`` quy định gốc: 2 ở tầng ``xu_phat`` (NĐ 168 không đủ 30 điều
  xử phạt khác nhau sau khi bỏ điều nguồn dev), 1 ở các nhóm khác.
* Thứ tự = SHA-256(``--seed`` | văn bản | node). Ngoài suất chính, mỗi nhóm có danh sách dự
  phòng; chỉ thay một quy định gốc khi không soạn được câu hỏi hợp lý, theo đúng thứ tự dự
  phòng, và phải ghi lý do trong ``seeds.json`` (trường ``replaced``).

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v4.sample_seeds
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from ..scenario_v3.build_candidates import DOCS, ROOT, Doc, article_of, leaf_units, order_key

OUT = ROOT / "data/evaluation/scenario_v4"
SANCTION_DOC = "nghi_dinh_168_2024_nd_cp"
FINE_LEAD = re.compile(r"^\d+\.\s*(Phạt tiền|Phạt cảnh cáo)")
EXCLUDED_TITLE = re.compile(r"^(Hiệu lực|Trách nhiệm thi hành|Điều khoản thi hành|Tổ chức thực hiện|Hiệu lực thi hành)")
SANCTION_COUNT = 30
# Tầng "khac": 30 câu. Hai luật lớn 5 câu, các nhóm khác 4 câu.
ALLOCATION = {"luat_35_2024_qh15_v1": 5, "luat_36_2024_qh15_v1": 5, SANCTION_DOC: 4,
              "nghi_dinh_151_2024_nd_cp": 4, "nghi_dinh_94_2026_nd_cp": 4,
              "thong_tu_38_2024_tt_bgtvt": 4, "thong_tu_65_2024_tt_bca": 4}
RESERVE = 10
PER_ARTICLE = {"xu_phat": 2}


def dev_source_articles(questions: Path, split: Path) -> set[tuple[str, str]]:
    data = json.loads(questions.read_text(encoding="utf-8"))
    items = data["questions"] if isinstance(data, dict) else data
    dev = set(json.loads(split.read_text(encoding="utf-8"))["dev"])
    return {(q["document"]["id"], article_of(q["reference"]["source_node_id"])) for q in items if q["id"] in dev}


def lead_text(doc: Doc, unit: str) -> str:
    clause = unit.split("/point:")[0]
    return " ".join(doc.text.get(b, "") for b in doc.nodes[clause].get("block_ids", []))


def pools(docs: dict[str, Doc], excluded: set[tuple[str, str]]) -> dict[str, list[tuple[str, str]]]:
    """(stratum or document) -> [(document, unit)] of eligible leaf units."""
    out: dict[str, list[tuple[str, str]]] = {"xu_phat": [], **{d: [] for d in ALLOCATION}}
    for stem, doc in docs.items():
        for article_id, article in doc.nodes.items():
            if article["kind"] != "article" or (stem, article_id) in excluded:
                continue
            title = article.get("title", "") or ""
            if EXCLUDED_TITLE.search(title):
                continue
            for unit in leaf_units(doc, article_id):
                if not doc.evidence(unit)["text"].strip():
                    continue
                sanction = stem == SANCTION_DOC and title.startswith("Xử phạt") and FINE_LEAD.search(lead_text(doc, unit))
                out["xu_phat" if sanction else stem].append((stem, unit))
    return out


def draw(units: list[tuple[str, str]], count: int, seed: str, per_article: int = 1) -> tuple[list, list]:
    ordered = sorted(units, key=lambda x: order_key(seed, *x))
    chosen, used = [], {}
    for stem, unit in ordered:
        key = (stem, article_of(unit))
        if used.get(key, 0) >= per_article:
            continue
        used[key] = used.get(key, 0) + 1
        chosen.append((stem, unit))
        if len(chosen) == count + RESERVE:
            break
    return chosen[:count], chosen[count:]


def describe(doc: Doc, stem: str, unit: str, stratum: str, group: str, slot: str) -> dict:
    ev = doc.evidence(unit)
    return {"stratum": stratum, "group": group, "slot": slot, "document": stem, "source_filename": doc.filename,
            "node_id": unit, "article_title": doc.title(unit), "text": ev["text"]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", default="v4-2026-12-10")
    parser.add_argument("--questions", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/reference_questions_v3.json")
    parser.add_argument("--split", type=Path, default=ROOT / "data/ban_goc_20261210/evaluation/split_v3.json")
    parser.add_argument("--output", type=Path, default=OUT / "seeds.json")
    args = parser.parse_args(argv)

    docs = {stem: Doc(stem) for stem in DOCS}
    excluded = dev_source_articles(args.questions, args.split)
    available = pools(docs, excluded)
    seeds, reserve = [], []
    plan = [("xu_phat", "xu_phat", SANCTION_COUNT)] + [("khac", stem, n) for stem, n in ALLOCATION.items()]
    for stratum, group, count in plan:
        main_units, spare = draw(available[group], count, f"{args.seed}|{group}", PER_ARTICLE.get(group, 1))
        if len(main_units) < count:
            raise ValueError(f"Không đủ đơn vị cho nhóm {group}: {len(main_units)}/{count}")
        seeds += [describe(docs[s], s, u, stratum, group, "main") for s, u in main_units]
        reserve += [describe(docs[s], s, u, stratum, group, "reserve") for s, u in spare]
    for i, item in enumerate(seeds, 1):
        item["seed_id"] = f"V4-{i:03d}"
    for i, item in enumerate(reserve, 1):
        item["seed_id"] = f"V4-R{i:03d}"
    report = {"seed": args.seed, "method": "uniform over leaf units, graph-free; per-article cap " + json.dumps(PER_ARTICLE) + ", else 1",
              "excluded_dev_articles": sorted(f"{d}::{a}" for d, a in excluded),
              "pool_sizes": {k: len(v) for k, v in available.items()},
              "seeds": seeds, "reserve": reserve, "replaced": []}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"pool_sizes": report["pool_sizes"], "seeds": len(seeds), "reserve": len(reserve),
                      "excluded_dev_articles": len(excluded)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
