"""Mẫu cạnh dẫn chiếu để người gán nhãn kiểm chứng bộ phân loại, độc lập với bộ câu hỏi.

* ``sample``: lấy mẫu phân tầng theo nhãn dự đoán (thứ tự SHA-256 xác định), bỏ mọi cạnh có
  nguồn hoặc đích chạm nhãn của bộ câu hỏi v3 (cả dev lẫn test). Ghi ``review.md`` (không
  hiện nhãn dự đoán) và ``sample.json`` (có nhãn dự đoán, để chấm).
* ``score``: đọc ``review.md`` đã điền và so với nhãn của bộ phân loại *hiện tại* (tính lại,
  không dùng nhãn lưu lúc lấy mẫu); mục không còn là cạnh (vd. đích là phụ lục) bị loại khỏi
  mẫu số và liệt kê riêng. Báo cáo ma trận nhầm lẫn theo nhãn và
  độ chính xác của quyết định "có mở rộng cạnh này không" (với câu hỏi về người vi phạm,
  không hỏi thẩm quyền/chủ xe).

    python -m scripts.struckg.edge_sample sample
    python -m scripts.struckg.edge_sample score
    # mẫu mới, độc lập với mẫu đã dùng để sửa luật:
    python -m scripts.struckg.edge_sample sample --output data/evaluation/edge_labels_v2         --exclude-sample data/evaluation/edge_labels/sample.json --per-label 5 --seed edges-v2
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from ..legal_extractor.__main__ import configure_console
from .edges import ALWAYS, LABELS, load_edges, within

OUT = Path("data/evaluation/edge_labels")
DESCRIPTIONS = {
    "consequence": "hệ quả bổ sung của hành vi ở đích (trừ điểm, tước, tịch thu, buộc khắc phục…)",
    "aggravation": "hành vi ở đích kèm tình tiết nặng hơn (gây tai nạn, tái phạm) với mức phạt riêng",
    "preventive": "biện pháp ngăn chặn áp dụng cho hành vi ở đích (tạm giữ phương tiện/giấy tờ)",
    "exception": "hành vi KHÁC, nói rằng nó không áp dụng cho hành vi ở đích (\"trừ…\")",
    "competence": "ai có thẩm quyền xử phạt hành vi ở đích",
    "owner": "trách nhiệm của chủ xe khi để người khác thực hiện hành vi ở đích",
    "procedure": "thủ tục/nguyên tắc áp dụng (chọn điều nào để xử phạt…)",
    "other": "quan hệ khác (định nghĩa, điều kiện, thủ tục hành chính…)",
}


def gold_nodes(paths: list[Path]) -> dict[str, list[str]]:
    out = defaultdict(list)
    for path in paths:
        for q in json.loads(path.read_text(encoding="utf-8"))["questions"]:
            for e in q["gold_evidence"]:
                out[q["document"]["source_filename"]].append(e["node_id"])
    return out


def node_text(doc, node_id: str, limit: int = 700) -> str:
    node = doc.nodes[node_id]
    parts = []
    if node["kind"] == "point":
        parent = doc.nodes.get(node.get("parent_id"))
        if parent:
            parts += [doc.text.get(b, "") for b in parent.get("block_ids", [])]
    stack = [node_id]
    children = defaultdict(list)
    for n in doc.nodes.values():
        if n.get("parent_id"):
            children[n["parent_id"]].append(n["id"])
    while stack:
        current = stack.pop(0)
        parts += [doc.text.get(b, "") for b in doc.nodes[current].get("block_ids", [])]
        stack = children[current] + stack
    text = " / ".join(dict.fromkeys(p for p in parts if p))
    return text if len(text) <= limit else text[:limit] + " …"


def label_of(doc, node_id: str) -> str:
    article = doc.nodes[node_id.split("/")[0]]
    return f"{node_id}  (Điều {article.get('number')}. {article.get('title', '')})"


def sample(args) -> int:
    if (args.output / "review.md").is_file() and not args.overwrite:
        raise ValueError(f"{args.output / 'review.md'} đã có (có thể đã gán nhãn); chọn --output khác hoặc thêm --overwrite.")
    docs = load_edges(args.extracted)
    gold = gold_nodes(args.questions)
    used = {(x["document"], x["source"], x["target"]) for path in args.exclude_sample
            for x in json.loads(path.read_text(encoding="utf-8"))["items"]}
    strata = defaultdict(list)
    for name, doc in docs.items():
        touched = gold.get(name, [])
        seen = set()
        for e in doc.edges:
            key = (name, e["source"], e["target"])
            if key in seen or key in used or any(within(e["source"], g) or within(g, e["source"]) or within(e["target"], g)
                                  or within(g, e["target"]) for g in touched):
                continue
            seen.add(key)
            order = hashlib.sha256("|".join((args.seed, *key)).encode()).hexdigest()
            strata[e["label"]].append((order, name, e))
    picked = []
    for label in LABELS:
        rows = sorted(strata[label], key=lambda r: r[0])
        # spread over source articles: at most one edge per (document, source article) on the first pass
        chosen, used = [], set()
        for order, name, e in rows:
            article = (name, e["source"].split("/")[0])
            if article not in used:
                used.add(article)
                chosen.append((order, name, e))
            if len(chosen) == args.per_label:
                break
        for row in rows:
            if len(chosen) >= args.per_label:
                break
            if row not in chosen:
                chosen.append(row)
        picked += chosen
    picked.sort(key=lambda r: r[0])  # mix labels so the reviewer cannot infer them from position
    args.output.mkdir(parents=True, exist_ok=True)
    items = []
    lines = ["# Kiểm chứng bộ phân loại cạnh dẫn chiếu", "",
             "Mỗi mục là một dẫn chiếu: **quy định nguồn** nhắc tới **quy định đích**. Hãy đọc nguồn và ghi",
             "vào dòng `Nhãn:` một nhãn mô tả đúng nhất *vai trò của nguồn đối với đích*:", ""]
    lines += [f"* `{k}`: {v}" for k, v in DESCRIPTIONS.items()]
    lines += ["", "Nhãn đầu tiên khớp được tính là nhãn của mục. Có thể ghi chú sau `Ghi chú:`.", ""]
    for i, (order, name, e) in enumerate(picked, 1):
        doc = docs[name]
        eid = f"E{i:03d}"
        items.append({"id": eid, "document": name, "source": e["source"], "target": e["target"],
                      "reference_id": e["reference_id"], "reference_text": e["reference_text"],
                      "predicted": e["label"]})
        lines += [f"### {eid}: {name}", "",
                  f"**Nguồn** {label_of(doc, e['source'])}", "", f"> {node_text(doc, e['source'])}", "",
                  f"Dẫn chiếu: `{e['reference_text']}`", "",
                  f"**Đích** {label_of(doc, e['target'])}", "", f"> {node_text(doc, e['target'], 400)}", "",
                  "Nhãn: ", "Ghi chú: ", ""]
    (args.output / "sample.json").write_text(json.dumps({"seed": args.seed, "per_label": args.per_label,
                                                         "excluded_questions": [str(p) for p in args.questions],
                                                         "excluded_samples": [str(p) for p in args.exclude_sample],
                                                         "items": items}, ensure_ascii=False, indent=1) + "\n",
                                             encoding="utf-8")
    (args.output / "review.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(items)} cạnh: {dict(Counter(x['predicted'] for x in items))} -> {args.output}", file=sys.stderr)
    return 0


def score(args) -> int:
    items = {x["id"]: x for x in json.loads((args.output / "sample.json").read_text(encoding="utf-8"))["items"]}
    docs = load_edges(args.extracted)
    current = {(name, e["source"], e["target"]): e["label"] for name, doc in docs.items() for e in doc.edges}
    excluded = []
    for eid, x in items.items():
        x["sampled_as"] = x["predicted"]
        label = current.get((x["document"], x["source"], x["target"]))
        if label is None:
            excluded.append(eid)
        x["predicted"] = label
    text = (args.output / "review.md").read_text(encoding="utf-8")
    human = {}
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        eid = block.split(":", 1)[0].strip()
        m = re.search(r"^Nhãn:\s*`?([a-z]+)", block, flags=re.M)
        if m and m.group(1) in LABELS and items[eid]["predicted"] is not None:
            human[eid] = m.group(1)
    if not human:
        raise ValueError("Chưa có nhãn nào trong review.md.")
    confusion = Counter((items[e]["predicted"], h) for e, h in human.items())
    per_label = {}
    for label in LABELS:
        tp = confusion[(label, label)]
        pred = sum(v for (p, _), v in confusion.items() if p == label)
        gold = sum(v for (_, h), v in confusion.items() if h == label)
        per_label[label] = {"precision": round(tp / pred, 3) if pred else None,
                            "recall": round(tp / gold, 3) if gold else None, "predicted": pred, "human": gold}
    # Binary decision for a question about the offender (no competence / owner wording).
    follow = lambda label: label in ALWAYS  # noqa: E731
    agree = sum(follow(items[e]["predicted"]) == follow(h) for e, h in human.items())
    false_follow = sum(follow(items[e]["predicted"]) and not follow(h) for e, h in human.items())
    missed = sum(not follow(items[e]["predicted"]) and follow(h) for e, h in human.items())
    changed = sorted(e for e in human if items[e]["predicted"] != items[e]["sampled_as"])
    report = {"labelled": len(human), "excluded_not_an_edge": excluded,
              "relabelled_since_sampling": changed, "accuracy": round(sum(confusion[(l, l)] for l in LABELS) / len(human), 3),
              "follow_decision": {"accuracy": round(agree / len(human), 3), "followed_but_should_not": false_follow,
                                  "skipped_but_should_follow": missed},
              "per_label": per_label,
              "confusion": [{"predicted": p, "human": h, "count": v} for (p, h), v in sorted(confusion.items())]}
    (args.output / args.score_name).write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


def main(argv=None) -> int:
    configure_console()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("sample", "score"))
    parser.add_argument("--extracted", type=Path, default=Path("data/ban_goc_20261210/extracted"))
    parser.add_argument("--questions", type=Path, action="append",
                        default=[Path("data/ban_goc_20261210/evaluation/reference_questions_v3.json")])
    parser.add_argument("--output", type=Path, default=OUT)
    parser.add_argument("--per-label", type=int, default=13)
    parser.add_argument("--seed", default="edges-v1")
    parser.add_argument("--score-name", default="score.json")
    parser.add_argument("--overwrite", action="store_true",
                        help="sample: ghi đè sample.json/review.md đã có (mặc định từ chối vì có thể đã gán nhãn).")
    parser.add_argument("--exclude-sample", type=Path, action="append", default=[],
                        help="sample.json của mẫu trước: không lấy lại các cạnh đó.")
    args = parser.parse_args(argv)
    try:
        return sample(args) if args.command == "sample" else score(args)
    except (OSError, ValueError, KeyError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
