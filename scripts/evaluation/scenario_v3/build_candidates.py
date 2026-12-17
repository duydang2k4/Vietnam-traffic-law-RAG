"""Chọn ứng viên (xác định, không ngẫu nhiên) cho bộ câu hỏi tình huống v3 và in nội dung nhãn.

Ba loại:
* R: một điểm/khoản mô tả hành vi trong điều "Xử phạt ..." + mọi quy định khác trong
  cùng văn bản dẫn chiếu về nó (hoặc về khoản/điều chứa nó): hình thức xử phạt bổ sung,
  trừ điểm, biện pháp khắc phục... Muốn trả lời đủ hệ quả phải đi ngược dẫn chiếu.
* F: một quy định dẫn chiếu xuôi tới quy định khác (ngoài các điều xử phạt), muốn hiểu
  nguồn phải đọc đích.
* S: một khoản/điểm không dẫn chiếu và không bị dẫn chiếu.

Bộ phân giải chỉ dùng để *đề xuất* ứng viên; nhãn cuối cùng do người soạn câu hỏi đọc
văn bản và xác nhận (xem questions_draft.json, review.md).

Mỗi bằng chứng (evidence) gồm block của node và hậu duệ; với điểm thì thêm câu dẫn của
khoản cha (nơi ghi mức phạt), vì không có nó thì không trả lời được.

Chạy tại thư mục gốc:
    python -m scripts.evaluation.scenario_v3.build_candidates
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from ...legal_extractor.docx_reader import iter_paragraphs

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data/evaluation/scenario_v3"

DOCS = ("nghi_dinh_168_2024_nd_cp", "luat_36_2024_qh15_v1", "luat_35_2024_qh15_v1", "nghi_dinh_151_2024_nd_cp",
        "nghi_dinh_94_2026_nd_cp", "thong_tu_38_2024_tt_bgtvt", "thong_tu_65_2024_tt_bca")
LEGAL = ("article", "clause", "point")


def article_of(node_id: str) -> str:
    return node_id.split("/")[0]


def is_within(node_id: str, ancestor: str) -> bool:
    return node_id == ancestor or node_id.startswith(ancestor + "/")


def order_key(seed: str, *parts: str) -> str:
    return hashlib.sha256("|".join((seed, *parts)).encode()).hexdigest()


class Doc:
    def __init__(self, stem: str, extracted: Path = ROOT / "data/ban_goc_20261210/extracted"):
        self.stem = stem
        data = json.loads((extracted / stem / "document.json").read_text(encoding="utf-8"))
        self.filename = data["source"]["filename"]
        self.nodes = {n["id"]: n for n in data["structure"]["nodes"]}
        self.text = {p["id"]: p["text"] for b in data["blocks"] for p in iter_paragraphs(b)}
        self.refs = [r for r in data["references"]
                     if r["status"] == "resolved" and r["scope"] in ("internal_explicit", "internal_inferred")
                     and r.get("target_ids") and all(t in self.nodes for t in r["target_ids"])
                     and r.get("source_node_id") in self.nodes]
        self.children = defaultdict(list)
        for n in self.nodes.values():
            if n.get("parent_id"):
                self.children[n["parent_id"]].append(n["id"])

    def blocks(self, node_id: str) -> list[str]:
        out = list(self.nodes[node_id].get("block_ids", []))
        for child in self.children[node_id]:
            out += self.blocks(child)
        return list(dict.fromkeys(out))

    def lead_in(self, node_id: str) -> list[str]:
        """Own blocks of the parent clause (the sentence before the points), for a point."""
        node = self.nodes[node_id]
        parent = self.nodes.get(node.get("parent_id"))
        if node["kind"] != "point" or not parent or parent["kind"] != "clause":
            return []
        return list(parent.get("block_ids", []))

    def evidence(self, node_id: str) -> dict:
        blocks = list(dict.fromkeys(self.lead_in(node_id) + self.blocks(node_id)))
        return {"node_id": node_id, "block_ids": blocks,
                "text": "\n".join(self.text[b] for b in blocks if b in self.text)}

    def title(self, node_id: str) -> str:
        article = self.nodes[article_of(node_id)]
        return f"Điều {article.get('number')}. {article.get('title', '')}"


def leaf_units(doc: Doc, article_id: str) -> list[str]:
    """Points, and clauses without points, of an article."""
    out = []
    for clause in doc.children[article_id]:
        if doc.nodes[clause]["kind"] != "clause":
            continue
        points = [p for p in doc.children[clause] if doc.nodes[p]["kind"] == "point"]
        out += points or [clause]
    return out


COMPETENCE = re.compile(r"^(Phân định thẩm quyền|Thẩm quyền)")


def hint(doc: Doc, source: str, ref_text: str) -> str:
    """Suggest whether a citing provision belongs in the answer (the writer decides)."""
    text = doc.evidence(source)["text"]
    if COMPETENCE.search(doc.nodes[article_of(source)].get("title", "")):
        return "có thể loại: thẩm quyền (chỉ cần nếu câu hỏi hỏi thẩm quyền)"
    position = text.find(ref_text)
    if re.search(r"trừ[^;:]*$", text[:position] if position >= 0 else text):
        return "có thể loại: câu loại trừ của hành vi khác"
    if re.search(r"trừ điểm|tước|tịch thu|buộc|tạm giữ|tái phạm|gây tai nạn", text):
        return "có thể giữ: hệ quả/biện pháp"
    return "cần xem"


def reverse_candidates(doc: Doc, seed: str) -> list[dict]:
    result = []
    for article_id, article in doc.nodes.items():
        if article["kind"] != "article" or not article.get("title", "").startswith("Xử phạt"):
            continue
        for unit in leaf_units(doc, article_id):
            citing = {}
            for ref in doc.refs:
                source = ref["source_node_id"]
                if is_within(source, unit) or is_within(unit, source):
                    continue
                if any(is_within(unit, t) and t != article_id for t in ref["target_ids"]):
                    citing.setdefault(source, ref["text"])
            if citing:
                # Second hop: a citing provision that is itself a behaviour (e.g. "... mà gây tai nạn")
                # can be cited in turn by a sanction (trừ điểm, tước...).
                second = {}
                for source in citing:
                    for ref in doc.refs:
                        s2 = ref["source_node_id"]
                        if s2 in citing or s2 in second or is_within(s2, unit) or is_within(unit, s2):
                            continue
                        if any(is_within(source, t) and t != article_of(source) for t in ref["target_ids"]):
                            second[s2] = f"{ref['text']} (qua {source})"
                gold = [doc.evidence(unit)]
                for s, t in sorted(citing.items()):
                    gold.append({**doc.evidence(s), "via_reference": t, "hint": hint(doc, s, t)})
                for s, t in sorted(second.items()):
                    gold.append({**doc.evidence(s), "via_reference": t, "hint": "bước 2: " + hint(doc, s, t)})
                result.append({"type": "R", "document": doc.stem, "filename": doc.filename,
                               "anchor": unit, "article_title": doc.title(unit), "gold": gold,
                               "order": order_key(seed, doc.stem, unit)})
    return result


def forward_candidates(doc: Doc, seed: str) -> list[dict]:
    result = []
    for ref in doc.refs:
        source = ref["source_node_id"]
        if doc.nodes[article_of(source)].get("title", "").startswith("Xử phạt") or source in ref["target_ids"]:
            continue
        if any(doc.nodes[t]["kind"] not in ("clause", "point") for t in ref["target_ids"]):
            continue
        result.append({"type": "F", "document": doc.stem, "filename": doc.filename, "anchor": source,
                       "article_title": doc.title(source), "reference_text": ref["text"],
                       "gold": [doc.evidence(source)] + [doc.evidence(t) for t in ref["target_ids"]],
                       "order": order_key(seed, doc.stem, ref["id"])})
    return result


def single_candidates(doc: Doc, seed: str) -> list[dict]:
    touched = set()
    for ref in doc.refs:
        touched.add(ref["source_node_id"])
        touched.update(ref["target_ids"])
    result = []
    for article_id, article in doc.nodes.items():
        if article["kind"] != "article":
            continue
        for unit in leaf_units(doc, article_id):
            if any(is_within(t, unit) or is_within(unit, t) for t in touched if t != article_id):
                continue
            ev = doc.evidence(unit)
            if not 15 <= len(ev["text"].split()) <= 120:
                continue
            result.append({"type": "S", "document": doc.stem, "filename": doc.filename, "anchor": unit,
                           "article_title": doc.title(unit), "gold": [ev],
                           "order": order_key(seed, doc.stem, unit)})
    return result


def spread(candidates: list[dict], count: int) -> list[dict]:
    """Round-robin over (document, article) in hash order, so picks cover many articles."""
    groups = defaultdict(list)
    for c in sorted(candidates, key=lambda c: c["order"]):
        groups[(c["document"], article_of(c["anchor"]))].append(c)
    keys = sorted(groups, key=lambda k: groups[k][0]["order"])
    picked = []
    while len(picked) < count and keys:
        for key in list(keys):
            picked.append(groups[key].pop(0))
            if not groups[key]:
                keys.remove(key)
            if len(picked) == count:
                break
    return picked


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--counts", default="R=14,F=8,S=8")
    parser.add_argument("--seed", default="v3")
    parser.add_argument("--output", type=Path, default=DATA / "candidates.json")
    parser.add_argument("--exclude", type=Path, action="append", default=[],
                        help="File ứng viên đã dùng: bỏ các anchor trong đó.")
    parser.add_argument("--start-id", type=int, default=1)
    args = parser.parse_args(argv)
    counts = {k: int(v) for k, v in (x.split("=") for x in args.counts.split(","))}
    docs = [Doc(stem) for stem in DOCS]
    pools = {"R": [c for d in docs for c in reverse_candidates(d, args.seed)],
             "F": [c for d in docs for c in forward_candidates(d, args.seed)],
             "S": [c for d in docs for c in single_candidates(d, args.seed)]}
    used = {(c["document"], c["anchor"]) for path in args.exclude
            for c in json.loads(path.read_text(encoding="utf-8"))}
    pools = {k: [c for c in v if (c["document"], c["anchor"]) not in used] for k, v in pools.items()}
    picked = []
    for kind, n in counts.items():
        chosen = spread(pools[kind], n)
        picked += chosen
        print(kind, "pool", len(pools[kind]), "picked", len(chosen), file=sys.stderr)
    for i, c in enumerate(picked, 1):
        c["candidate_id"] = f"C{i + args.start_id - 1:03d}"
        del c["order"]
    args.output.write_text(json.dumps(picked, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
