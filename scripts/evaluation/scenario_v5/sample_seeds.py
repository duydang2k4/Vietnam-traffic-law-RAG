"""Lấy mẫu quy định gốc cho 10 câu dev và 78 câu test mới (v5), trên kho ngày 17/12/2026.

Như v4: lấy đều trên đơn vị lá của các điều (thứ tự SHA-256 theo seed), không đọc ``references``
hay đồ thị; bỏ phụ lục, điều hiệu lực/thi hành/sửa đổi văn bản khác, đơn vị đã bãi bỏ. Không tránh
điều hay nhãn đã có trong bộ 122/30, chỉ bỏ đơn vị đã là quy định gốc của một câu cũ (câu ``xu_phat``
cùng khuôn hỏi nên sẽ trùng câu cũ). Giữ tách dev và test theo điều: dev mới không lấy điều gốc
của 122 câu test, test mới không lấy điều gốc của 40 câu dev (kể cả điều của quy định dự phòng dev).

Tầng ``xu_phat``: đơn vị hành vi ("Phạt tiền…/Phạt cảnh cáo…") trong điều "Xử phạt…" của NĐ 168, tối đa
2 quy định gốc mỗi điều ở test. Tầng ``khac``: theo ``DEV_PLAN``/``TEST_PLAN``, tối đa 1 mỗi điều.
Chỉ thay một quy định gốc khi không soạn được câu hỏi hợp lý, hoặc câu trả lời cần phụ lục hay văn bản
khác (bộ chấm chỉ chấm trong văn bản của câu hỏi); lấy dự phòng kế tiếp cùng nhóm và ghi lý do vào
``replaced``.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v5.sample_seeds
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from ..migrate_test_122 import DEV, EVAL, EXTRACTED, TEST
from ..scenario_v3.build_candidates import Doc, article_of, leaf_units, order_key

OUT = EVAL / "scenario_v5"
SANCTION_DOC = "nghi_dinh_168_2024_nd_cp_tu_hop_nhat"
FINE_LEAD = re.compile(r"^\d+\.\s*(Phạt tiền|Phạt cảnh cáo)")
EXCLUDED_TITLE = re.compile(r"^(Hiệu lực|Trách nhiệm thi hành|Trách nhiệm thực hiện|Điều khoản thi hành|"
                            r"Tổ chức thực hiện|Sửa đổi, bổ sung một số điều của)")
REPEALED = re.compile(r"^\S+[.)]\s*\(\s*(đã bị|được)\s+bãi bỏ\s*\)\s*$", re.I)
NEW_DOCS = ("vbhn_58_vbhn_bxd", "vbhn_65_2026_vbhn_nd_bxd", "thong_tu_108_2026_tt_bca",
            "vbhn_41_vbhn_bca", "vbhn_27_vbhn_bxd", "vbhn_26_vbhn_bxd")
DEV_PLAN = {"xu_phat": 2, "vbhn_58_vbhn_bxd": 2, "vbhn_65_2026_vbhn_nd_bxd": 2, "thong_tu_108_2026_tt_bca": 1,
            "vbhn_41_vbhn_bca": 1, "vbhn_27_vbhn_bxd": 1, "vbhn_26_vbhn_bxd": 1}
TEST_PLAN = {"xu_phat": 30, **{d: 5 for d in NEW_DOCS}, "vbhn_49_vbhn_vpqh": 4, "vbhn_55_vbhn_vpqh": 4,
             "nghi_dinh_151_2024_nd_cp_tu_hop_nhat": 3, "nghi_dinh_94_2026_nd_cp": 3, SANCTION_DOC: 2,
             "vbhn_74_2026_vbhn_tt_bxd": 1, "thong_tu_65_2024_tt_bca": 1}
PER_ARTICLE = {("test", "xu_phat"): 2}
RESERVE = 10
# Thay thế, ghi khi soạn câu hỏi: mã -> (lý do, quy định dự phòng dùng thay, {dự phòng bỏ qua: lý do}).
# Dự phòng được xét theo đúng thứ tự trong nhóm; câu giữ mã cũ.
REPLACED = {
    "V5-057": ("chiều cao xếp hàng rời do Luật TTATGTĐB quy định (văn bản khác)", "V5-R062",
               {"V5-R061": "chỉ dẫn tới hướng dẫn ở Phụ lục XIV"}),
}


def lead_text(doc: Doc, unit: str) -> str:
    clause = unit.split("/point:")[0]
    return " ".join(doc.text.get(b, "") for b in doc.nodes[clause].get("block_ids", []))


def sources(*names: str) -> set:
    """(document, source unit) of the questions in existing sets."""
    return {(q["document"]["id"], q["reference"]["source_node_id"])
            for name in names for q in json.loads((EVAL / name).read_text(encoding="utf-8"))["questions"]}


def articles(units: set) -> set:
    return {(stem, article_of(unit)) for stem, unit in units}


def pools(docs: dict[str, Doc], excluded_articles: set, excluded_units: set) -> dict[str, list]:
    out: dict[str, list] = {}
    for stem, doc in docs.items():
        for article_id, article in doc.nodes.items():
            if article["kind"] != "article" or (stem, article_id) in excluded_articles:
                continue
            title = article.get("title", "") or ""
            if EXCLUDED_TITLE.search(title) or REPEALED.search(f"0. {title}"):
                continue
            penalty = stem == SANCTION_DOC and title.startswith("Xử phạt")
            for unit in leaf_units(doc, article_id):
                own = " ".join(doc.text.get(b, "") for b in doc.blocks(unit)).strip()
                if not own or REPEALED.search(own) or (stem, unit) in excluded_units:
                    continue
                if penalty and not FINE_LEAD.search(lead_text(doc, unit)):
                    continue  # câu dẫn hình thức bổ sung, biện pháp khắc phục: không phải hành vi
                out.setdefault("xu_phat" if penalty else stem, []).append((stem, unit))
    return out


def draw(units: list, count: int, seed: str, per_article: int) -> tuple[list, list]:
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
    if len(chosen) < count:
        raise ValueError(f"Không đủ đơn vị: {seed} {len(chosen)}/{count}")
    return chosen[:count], chosen[count:]


def describe(doc: Doc, unit: str, split: str, group: str, slot: str) -> dict:
    ev = doc.evidence(unit)
    return {"split": split, "stratum": "xu_phat" if group == "xu_phat" else "khac", "group": group, "slot": slot,
            "document": doc.stem, "source_filename": doc.filename, "node_id": unit,
            "article_title": doc.title(unit), "text": ev["text"]}


def sample(docs, split, plan, seed, excluded_articles, excluded_units, prefix):
    available = pools(docs, excluded_articles, excluded_units)
    seeds, reserve = [], []
    for group, count in plan.items():
        main, spare = draw(available[group], count, f"{seed}|{split}|{group}", PER_ARTICLE.get((split, group), 1))
        seeds += [describe(docs[s], u, split, group, "main") for s, u in main]
        reserve += [describe(docs[s], u, split, group, "reserve") for s, u in spare]
    for i, item in enumerate(seeds, 1):
        item["seed_id"] = f"{prefix}-{i:03d}"
    for i, item in enumerate(reserve, 1):
        item["seed_id"] = f"{prefix}-R{i:03d}"
    return seeds, reserve, {k: len(v) for k, v in available.items() if k in plan}


def apply_replacements(seeds: list[dict], reserve: list[dict]) -> list[dict]:
    by_id = {s["seed_id"]: s for s in reserve}
    log = []
    for i, item in enumerate(seeds):
        if item["seed_id"] not in REPLACED:
            continue
        reason, new, skipped = REPLACED[item["seed_id"]]
        group = [s["seed_id"] for s in reserve if s["group"] == item["group"] and s["split"] == item["split"]]
        used = {r for rep in REPLACED.values() for r in [rep[1], *rep[2]]} - {new, *skipped}
        expected = [r for r in group if r not in used][:len(skipped) + 1]
        if expected != [*skipped, new]:
            raise ValueError(f"{item['seed_id']}: phải xét dự phòng theo thứ tự {expected}")
        seeds[i] = dict(by_id[new], seed_id=item["seed_id"], slot="replacement", reserve_id=new)
        log.append({"seed_id": item["seed_id"], "original_node_id": item["node_id"], "reason": reason,
                    "replacement": new, "skipped": skipped})
    return log


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", default="v5-2026-12-18")
    parser.add_argument("--output", type=Path, default=OUT / "seeds.json")
    args = parser.parse_args(argv)
    docs = {p.parent.name: Doc(p.parent.name, EXTRACTED) for p in sorted(EXTRACTED.glob("*/document.json"))}
    used = sources(TEST, DEV)
    dev, dev_reserve, dev_pools = sample(docs, "dev", DEV_PLAN, args.seed, articles(sources(TEST)), used, "D5")
    # Loại cả điều của quy định dự phòng dev, để dev và test vẫn tách điều khi phải thay thế.
    dev_articles = articles(sources(DEV) | {(s["document"], s["node_id"]) for s in dev + dev_reserve})
    test, test_reserve, test_pools = sample(docs, "test", TEST_PLAN, args.seed, dev_articles, used, "V5")
    seeds, reserve = dev + test, dev_reserve + test_reserve
    replaced = apply_replacements(seeds, reserve)
    report = {"seed": args.seed, "pool_sizes": {"dev": dev_pools, "test": test_pools},
              "seeds": seeds, "reserve": reserve, "replaced": replaced}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"dev": len(dev), "test": len(test), "pool_sizes": report["pool_sizes"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
