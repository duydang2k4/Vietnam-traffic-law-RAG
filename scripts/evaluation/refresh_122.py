"""Bộ test hậu kiểm trên data/raw ngày 17/12/2026. Không sửa bộ nhãn đã duyệt."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from .scenario_v3.build_candidates import ROOT, Doc
from .scenario_v3.build_questions import NUMBERED, chunk_blocks, longest_common_run, words
from .scenario_v4.export_test_csv import main as export_csv

DATA = ROOT / "data"
BUILD = DATA / "refresh_20261217"
EVAL = DATA / "evaluation"
OUT = EVAL / "refresh_20261217"
TEST = "reference_questions_test_122.json"
CSV = "cau_hoi_test_122_noi_dung.csv"
STEMS = {
    "nghi_dinh_168_2024_nd_cp": "nghi_dinh_168_2024_nd_cp_tu_hop_nhat",
    "nghi_dinh_151_2024_nd_cp": "nghi_dinh_151_2024_nd_cp_tu_hop_nhat",
    "luat_35_2024_qh15_v1": "vbhn_49_vbhn_vpqh",
    "luat_36_2024_qh15_v1": "vbhn_55_vbhn_vpqh",
    "thong_tu_38_2024_tt_bgtvt": "vbhn_74_2026_vbhn_tt_bxd",
}
QUESTIONS = {
    "SC-020": "Trong cơ sở dữ liệu về an toàn giao thông đường bộ, các thông tin như số bằng lái, "
              "nơi tổ chức thi và ngày cấp đổi bằng thuộc nhóm nào và được lấy từ cơ sở dữ liệu do cơ quan nào quản lý?",
    "SC-026": "Trong lĩnh vực giao thông đường bộ, Giám đốc một Khu Quản lý đường bộ của Cục Đường bộ Việt Nam "
              "có thể ra quyết định phạt tiền tối đa bao nhiêu theo hạn mức ghi cho chức danh này?",
    "SC-055": "Một tài xế (không phải chủ xe) lái xe tải chở hàng vượt 70% khối lượng hàng cho phép ghi trong "
              "chứng nhận kiểm định. Tài xế bị phạt bao nhiêu, bị trừ mấy điểm và phải làm gì với phần hàng quá tải?",
    "SC-059": "Khi xử lý vi phạm giao thông đường bộ, Giám đốc Sở Xây dựng có quyền buộc người vi phạm "
              "khôi phục tình trạng ban đầu đã bị thay đổi hay không?",
    "SC-070": "Khi xử lý vi phạm giao thông đường bộ, Chủ tịch UBND cấp tỉnh có quyền buộc chủ xe "
              "tái xuất phương tiện ra khỏi Việt Nam không?",
    "V4-038": "Một gia đình chở bé 7 tuổi, cao 1,2 mét trên ô tô riêng năm chỗ có hai hàng ghế, không kinh doanh "
              "vận tải. Tài xế có được cho bé ngồi ghế trước cạnh mình không và phải làm gì để bảo đảm an toàn cho bé?",
    "V4-042": "Khi xử lý một hành vi vi phạm giao thông đường bộ, Cục trưởng Cục Đường bộ Việt Nam có thể "
              "áp dụng những hình thức xử phạt nào và được phạt tiền tối đa bao nhiêu đối với cá nhân và tổ chức?",
    "V4-055": "Trên một tuyến quốc lộ thuộc quyền quản lý của Bộ Xây dựng, cơ quan nào quyết định việc "
              "đặt biển báo tốc độ khai thác?",
}

# Thứ tự của danh sách xác định quy định gốc và thứ tự các bằng chứng trong CSV.
REPLACEMENTS = {
    "SC-020": [
        ("article:12/clause:10", "nguồn dữ liệu sát hạch, cấp giấy phép lái xe do Bộ Công an quản lý"),
        ("article:11/clause:14", "nhóm thông tin sát hạch, cấp giấy phép lái xe"),
    ],
    "SC-026": [("article:44/clause:1/point:b", "hạn mức phạt tiền của Giám đốc Khu Quản lý đường bộ")],
    "SC-059": [
        ("article:44/clause:2/point:d", "thẩm quyền của Giám đốc Sở Xây dựng"),
        ("article:3/clause:3/point:a", "khôi phục tình trạng ban đầu và các ngoại lệ"),
    ],
    "V4-042": [
        ("article:44/clause:3/point:a", "phạt cảnh cáo"),
        ("article:44/clause:3/point:b", "phạt tiền đến 75 triệu đồng"),
        ("article:44/clause:3/point:c", "tước quyền sử dụng giấy phép hoặc đình chỉ hoạt động có thời hạn"),
        ("article:45/clause:2", "hạn mức cho một hành vi của cá nhân và hệ số đối với tổ chức"),
    ],
    "V4-055": [("article:10/clause:3/point:a", "Cục Đường bộ Việt Nam đối với quốc lộ thuộc Bộ Xây dựng")],
}
ROLES = {
    ("SC-028", "article:82/clause:2"): "Bộ Xây dựng giúp Chính phủ quản lý nhà nước về hoạt động đường bộ",
    ("SC-062", "article:42/clause:5/point:h"): "Bộ trưởng Bộ Xây dựng quy định yêu cầu kỹ thuật",
    ("SC-070", "article:42/clause:2/point:đ"): "quyền áp dụng biện pháp khắc phục của Chủ tịch UBND cấp tỉnh",
    ("V4-038", "article:10/clause:3"): "vị trí ngồi và thiết bị an toàn cho trẻ em trên ô tô gia đình",
    ("V4-046", "article:12/clause:1/point:b"): "CSDL đăng kiểm và thanh toán điện tử giao thông đường bộ",
    ("V4-046", "article:12/clause:2/point:a"): "CSDL đào tạo lái xe và chứng chỉ bồi dưỡng do Bộ Xây dựng quản lý",
    ("V4-046", "article:12/clause:2/point:b"): "CSDL đào tạo, sát hạch và chứng chỉ trong Công an nhân dân",
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sources():
    files = sorted(p for p in (DATA / "raw").glob("*.docx") if not p.name.startswith("~$"))
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    extracted = {p.parent.name for p in (BUILD / "extracted").glob("*/document.json")}
    if len(files) != 14 or extracted != {p.stem for p in files}:
        raise ValueError("Bản dựng phải khớp 14 DOCX của đợt 17/12/2026")
    for p in files:
        doc = load(BUILD / "extracted" / p.stem / "document.json")
        if doc["source"]["filename"] != p.name or doc["source"]["sha256"] != hashes[p.name]:
            raise ValueError(f"Cần trích xuất lại {p.name}")
    return hashes


def update(q, doc, chunks):
    key = q["id"]
    text = QUESTIONS.get(key, q["question"])
    pairs = REPLACEMENTS.get(key, [(g["node_id"], g["role"]) for g in q["gold_evidence"]])
    ids = [node for node, _ in pairs]
    evidence = []
    copied = 0
    for node, role in pairs:
        e = doc.evidence(node)
        if not e["text"].strip() or "đã bị bãi bỏ" in e["text"].casefold() or not doc.blocks(node):
            raise ValueError(f"{key} thiếu căn cứ còn nội dung tại {node}")
        copied = max(copied, longest_common_run(words(text), words(e["text"])))
        evidence.append(dict(node_id=node, role=ROLES.get((key, node), role), block_ids=e["block_ids"]))
    if NUMBERED.search(text) or (copied > 8 and (key in QUESTIONS or q["type"] != "v4")):
        raise ValueError(f"{key} cần kiểm tra trích dẫn, trùng {copied} từ")
    blocks = {b for e in evidence for b in e["block_ids"]}
    if not blocks <= set(doc.text) or not blocks <= set().union(*chunks):
        raise ValueError(f"{key} thiếu đoạn trong văn bản hoặc StrucChunk")
    title = doc.nodes[ids[0].split("/")[0]]["title"]
    penalty = doc.stem == STEMS["nghi_dinh_168_2024_nd_cp"] and title.startswith("Xử phạt")
    if penalty != (q["stratum"] == "xu_phat"):
        raise ValueError(f"{key} đổi tầng")
    return dict(q, question=text, question_no_quote=text,
                document=dict(id=doc.stem, source_filename=doc.filename),
                reference=dict(source_node_id=ids[0], target_node_ids=ids),
                gold_evidence=evidence, gold_source_block_ids=evidence[0]["block_ids"],
                source_target_chunk_overlap=any(blocks <= chunk for chunk in chunks),
                max_copied_words=copied, label_status="post_hoc_2026-12-17_reviewed_2026-12-17")


def questions():
    hashes = sources()
    original = load(EVAL / TEST)
    docs, chunks, rows = {}, {}, []
    for q in original["questions"]:
        old = q["document"]["id"]
        stem = STEMS.get(old, old)
        if stem not in docs:
            docs[stem] = Doc(stem, BUILD / "extracted")
            chunks[stem] = chunk_blocks(stem, BUILD / "strucchunks")
        rows.append(update(q, docs[stem], chunks[stem]))
    ids = {q["id"] for q in rows}
    strata = Counter(q["stratum"] for q in rows)
    if (len(ids) != 122 or len(rows) != 122 or sum(k.startswith("V4-") for k in ids) != 60
            or strata != {"xu_phat": 63, "khac": 59} or not QUESTIONS.keys() <= ids):
        raise ValueError("Sai thành phần bộ test")
    OUT.mkdir(parents=True, exist_ok=True)
    result = dict(schema_version="test-1.1", description="Bản hậu kiểm ngày 17/12/2026, đã rà soát 24 câu rủi ro (duyet.md).",
                  strata=original["strata"], sources_sha256=hashes, questions=rows)
    (OUT / TEST).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    export_csv(["--input", str(OUT / TEST), "--extracted", str(BUILD / "extracted"), "--output", str(OUT / CSV)])
    print(strata, sum(len(q["gold_evidence"]) for q in rows), "bằng chứng")

def run(module, *args):
    subprocess.run([sys.executable, "-m", "scripts." + module, *map(str, args)], cwd=ROOT, check=True)


def extract():
    run("legal_extractor", "--input", DATA / "raw", "--output", BUILD / "extracted")
    run("strucchunk", "--input", BUILD / "extracted", "--output", BUILD / "strucchunks",
        "--split-strategy", "length")
    run("legal_kg", "build", "--input", BUILD / "extracted", "--output", BUILD / "legal_kg", "--level", "all")


def index():
    kg = BUILD / "legal_kg"
    run("legal_extractor.retrieval", "build", "--input", BUILD / "strucchunks",
        "--index", BUILD / "retrieval_index", "--batch-size", 1)
    for level in ("point", "naive100w"):
        run("legal_kg", "index", "--dir", kg, "--level", level, "--backend", "sentence-transformers",
            "--batch-size", 4)
        if level == "point":
            run("struckg", "index-contextual", "--kg-dir", kg, "--batch-size", 4)


def compare():
    if sources() != load(OUT / TEST)["sources_sha256"]:
        raise ValueError("Nguồn đã thay đổi từ lúc tạo câu hỏi")
    target = OUT / "comparison_122.json"
    run("evaluation.compare_strucchunk_legal_kg", "--questions", (OUT / TEST).relative_to(ROOT),
        "--split", "all", "--fields", "question_no_quote", "--kg-levels", "point,naive100w",
        "--dev-report", EVAL / "chunking_comparison/comparison_v3_dev.json",
        "--extracted", BUILD / "extracted", "--strucchunk-index", BUILD / "retrieval_index",
        "--kg-dir", BUILD / "legal_kg", "--output", target)
    result = load(target)
    result["label_note"] = ("Nhãn hậu kiểm trên 14 DOCX ngày 17/12/2026. Kế thừa bộ 122 câu, "
                            "đổi cách hỏi 8 câu và cập nhật bằng chứng. Đã rà soát 24 câu rủi ro sau lần chạy, "
                            "giữ nguyên nhãn; xem duyet.md.")
    result["questions_sha256"] = hashlib.sha256((OUT / TEST).read_bytes()).hexdigest()
    target.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    report()


def report():
    result = load(OUT / "comparison_122.json")
    if result["questions_sha256"] != hashlib.sha256((OUT / TEST).read_bytes()).hexdigest():
        raise ValueError("Kết quả thuộc bộ câu hỏi khác")
    rows = load(OUT / TEST)["questions"]
    groups = {"Tất cả": [q["id"] for q in rows],
              "v3": [q["id"] for q in rows if q["id"].startswith("SC-")],
              "v4": [q["id"] for q in rows if q["id"].startswith("V4-")],
              "Xử phạt": [q["id"] for q in rows if q["stratum"] == "xu_phat"],
              "Khác": [q["id"] for q in rows if q["stratum"] == "khac"]}
    labels = {"naive100w": "Naive 100 từ", "strucchunk": "StrucChunk",
              "legal_kg": "Legal KG", "struckg": "StrucKG"}
    lines = ["# Kết quả hậu kiểm trên 122 câu ngày 17/12/2026", "", result["label_note"], "",
             "Giữ cấu hình đã chọn trên dev v3. Bộ dữ liệu và nhãn đã thay đổi nên chênh lệch "
             "với lần chạy trước không đo riêng tác động của thuật toán.", "",
             "Coverage là tỷ lệ số từ thu hồi trung bình theo từng bằng chứng rồi theo câu. Complete là tỷ lệ câu "
             "thu hồi ít nhất 99% số từ của từng bằng chứng. Ngân sách là 1.000 từ.", "",
             "| Nhóm | Số câu | Hệ thống | Coverage | Complete | Tìm đủ |",
             "|---|---:|---|---:|---:|---:|"]
    for group, ids in groups.items():
        for name, label in labels.items():
            key = result["systems"][name] + "|" + result["primary_field"]
            items = result["per_question"][key]
            if len(items) != 122 or {r["id"] for r in items} != set(groups["Tất cả"]):
                raise ValueError(f"Thiếu hoặc trùng câu trong {key}")
            subset = [r for r in items if r["id"] in ids]
            cov = sum(r["coverage@1000w"] for r in subset) / len(ids)
            count = sum(int(r["complete@1000w"]) for r in subset)
            lines.append(f"| {group} | {len(ids)} | {label} | {cov:.3f} | {count/len(ids):.3f} | {count} |")
    (OUT / "ket_qua.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:13]))


if __name__ == "__main__":
    stages = {"extract": extract, "questions": questions, "index": index, "compare": compare, "report": report}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stages", nargs="+", choices=stages)
    for stage in parser.parse_args().stages:
        stages[stage]()

