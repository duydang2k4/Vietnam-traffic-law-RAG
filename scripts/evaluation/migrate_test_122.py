"""Chuyển bộ test 122 câu và tập dev 30 câu sang kho văn bản ngày 17/12/2026, lập bảng tổng hợp kết quả.

Đầu vào là bộ 122 câu đã duyệt trên kho gốc (``data/ban_goc_20261210/evaluation``) và kho mới đã trích
xuất (``data/extracted``, ``data/strucchunks``). Các câu viết lại và bằng chứng thay thế khai báo trong
``QUESTIONS``, ``REPLACEMENTS``, ``ROLES``; của tập dev trong ``DEV_QUESTIONS``, ``DEV_REPLACEMENTS``. Gọi qua ``python -m scripts.reproduce questions`` và ``report``.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

from .scenario_v3.build_candidates import ROOT, Doc
from .scenario_v3.build_questions import NUMBERED, chunk_blocks, longest_common_run, words
from .scenario_v4.export_test_csv import main as export_csv

DATA = ROOT / "data"
RAW = DATA / "raw"
EXTRACTED = DATA / "extracted"
STRUCCHUNKS = DATA / "strucchunks"
EVAL = DATA / "evaluation"
RESULTS = EVAL / "ket_qua"
ORIGINAL = DATA / "ban_goc_20261210" / "evaluation"
TEST = "reference_questions_test_122.json"
CSV = "cau_hoi_test_122_noi_dung.csv"
COMPARISON = "comparison_122.json"
DEV = "reference_questions_dev_30.json"
DEV_CSV = "cau_hoi_dev_30_noi_dung.csv"
DEV_STATUS = "post_hoc_2026-12-18_reviewed_2026-12-18"
LABEL_NOTE = ("Bộ 122 câu chuyển sang 14 DOCX ngày 17/12/2026: giữ mã, loại và tầng của từng câu, viết lại 8 câu "
              "và cập nhật bằng chứng. Tác giả đã duyệt 24 câu có nguy cơ sai và giữ nguyên nhãn; xem duyet.md.")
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


# Tập dev 30 câu (split_v3.json), tác giả duyệt ngày 18/12/2026 (duyet_dev.md). SC-016: Trưởng phòng CSGT cấp tỉnh
# nay ở khoản 5 Điều 43 và được áp dụng mọi biện pháp khắc phục, nên đổi chức danh sang Đội trưởng (khoản 3, còn
# ngoại lệ buộc tái xuất) để giữ kiểu câu hỏi về ngoại lệ. SC-085: chức danh cấp huyện không còn.
DEV_QUESTIONS = {
    "SC-016": "Đội trưởng thuộc Phòng Cảnh sát giao thông Công an cấp tỉnh có được áp dụng biện pháp buộc tái xuất "
              "phương tiện khỏi Việt Nam không?",
    "SC-085": "Đối với một hành vi vi phạm giao thông đường bộ của cá nhân, Trưởng Công an cấp xã "
              "được phạt tiền tối đa bao nhiêu?",
}
DEV_REPLACEMENTS = {
    "SC-016": [
        ("article:43/clause:3/point:đ", "nguồn: Đội trưởng áp dụng biện pháp khắc phục, trừ buộc tái xuất"),
        ("article:3/clause:3/point:c", "đích: buộc tái xuất"),
    ],
    "SC-085": [
        ("article:43/clause:4/point:b", "quy định"),
        ("article:45/clause:2", "thẩm quyền tính cho một hành vi của cá nhân; tổ chức gấp 02 lần"),
    ],
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sources():
    files = sorted(p for p in RAW.glob("*.docx") if not p.name.startswith("~$"))
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    extracted = {p.parent.name for p in EXTRACTED.glob("*/document.json")}
    if len(files) != 14 or extracted != {p.stem for p in files}:
        raise ValueError("data/extracted phải khớp 14 DOCX của data/raw; chạy python -m scripts.reproduce extract")
    for p in files:
        doc = load(EXTRACTED / p.stem / "document.json")
        if doc["source"]["filename"] != p.name or doc["source"]["sha256"] != hashes[p.name]:
            raise ValueError(f"Cần trích xuất lại {p.name}")
    return hashes


def update(q, doc, chunks, questions=QUESTIONS, replacements=REPLACEMENTS,
           status="post_hoc_2026-12-17_reviewed_2026-12-17"):
    key = q["id"]
    text = questions.get(key, q["question"])
    pairs = replacements.get(key, [(g["node_id"], g["role"]) for g in q["gold_evidence"]])
    ids = [node for node, _ in pairs]
    evidence = []
    copied = 0
    for node, role in pairs:
        e = doc.evidence(node)
        if not e["text"].strip() or "đã bị bãi bỏ" in e["text"].casefold() or not doc.blocks(node):
            raise ValueError(f"{key} thiếu căn cứ còn nội dung tại {node}")
        copied = max(copied, longest_common_run(words(text), words(e["text"])))
        # Bỏ khối rỗng (ví dụ bảng chữ ký sau khoản cuối của văn bản hợp nhất): không có từ nào để chấm.
        kept = [b for b in e["block_ids"] if doc.text.get(b, "").strip()]
        evidence.append(dict(node_id=node, role=ROLES.get((key, node), role), block_ids=kept))
    if NUMBERED.search(text) or (copied > 8 and (key in questions or q["type"] != "v4")):
        raise ValueError(f"{key} cần kiểm tra trích dẫn, trùng {copied} từ")
    blocks = {b for e in evidence for b in e["block_ids"]}
    if not blocks <= set(doc.text) or not blocks <= set().union(*chunks):
        raise ValueError(f"{key} thiếu đoạn trong văn bản hoặc StrucChunk")
    title = doc.nodes[ids[0].split("/")[0]]["title"]
    penalty = doc.stem == STEMS["nghi_dinh_168_2024_nd_cp"] and title.startswith("Xử phạt")
    stratum = "xu_phat" if penalty else "khac"
    if q.get("stratum", stratum) != stratum:
        raise ValueError(f"{key} đổi tầng")
    return dict(q, question=text, question_no_quote=text, stratum=stratum,
                document=dict(id=doc.stem, source_filename=doc.filename),
                reference=dict(source_node_id=ids[0], target_node_ids=ids),
                gold_evidence=evidence, gold_source_block_ids=evidence[0]["block_ids"],
                source_target_chunk_overlap=any(blocks <= chunk for chunk in chunks),
                max_copied_words=copied, label_status=status)


def migrate(items, **kwargs):
    docs, chunks, rows = {}, {}, []
    for q in items:
        old = q["document"]["id"]
        stem = STEMS.get(old, old)
        if stem not in docs:
            docs[stem] = Doc(stem, EXTRACTED)
            chunks[stem] = chunk_blocks(stem, STRUCCHUNKS)
        rows.append(update(q, docs[stem], chunks[stem], **kwargs))
    return rows


def questions():
    hashes = sources()
    original = load(ORIGINAL / TEST)
    rows = migrate(original["questions"])
    ids = {q["id"] for q in rows}
    strata = Counter(q["stratum"] for q in rows)
    if (len(ids) != 122 or len(rows) != 122 or sum(k.startswith("V4-") for k in ids) != 60
            or strata != {"xu_phat": 63, "khac": 59} or not QUESTIONS.keys() <= ids):
        raise ValueError("Sai thành phần bộ test")
    result = dict(schema_version="test-1.1", description="Bản hậu kiểm ngày 17/12/2026, đã rà soát 24 câu rủi ro (duyet.md).",
                  strata=original["strata"], sources_sha256=hashes, questions=rows)
    (EVAL / TEST).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    export_csv(["--input", str(EVAL / TEST), "--extracted", str(EXTRACTED), "--output", str(EVAL / CSV)])
    print(strata, sum(len(q["gold_evidence"]) for q in rows), "bằng chứng")
    dev_questions(hashes, original["strata"], {q["id"] for q in rows})


def dev_questions(hashes, strata, test_ids):
    """Chuyển 30 câu dev của split_v3 sang kho mới; cùng quy tắc với bộ test."""
    ids = load(ORIGINAL / "split_v3.json")["dev"]
    v3 = {q["id"]: q for q in load(ORIGINAL / "reference_questions_v3.json")["questions"]}
    rows = migrate([v3[i] for i in ids], questions=DEV_QUESTIONS, replacements=DEV_REPLACEMENTS, status=DEV_STATUS)
    if len(rows) != 30 or set(ids) & test_ids or not (DEV_QUESTIONS.keys() | DEV_REPLACEMENTS.keys()) <= set(ids):
        raise ValueError("Sai thành phần tập dev")
    result = dict(schema_version="dev-1.0",
                  description="Tập dev 30 câu (split_v3.json) chuyển sang 14 DOCX ngày 17/12/2026, tác giả duyệt ngày "
                              "18/12/2026 (duyet_dev.md). Không dùng chung điều gốc với bộ test.",
                  strata=strata, sources_sha256=hashes, questions=rows)
    (EVAL / DEV).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    export_csv(["--input", str(EVAL / DEV), "--extracted", str(EXTRACTED), "--output", str(EVAL / DEV_CSV)])
    print("dev:", Counter(q["stratum"] for q in rows), sum(len(q["gold_evidence"]) for q in rows), "bằng chứng")

def check_sources(questions_file: Path = EVAL / TEST) -> None:
    """Dừng nếu DOCX đã đổi kể từ lúc tạo bộ câu hỏi."""
    if sources() != load(questions_file)["sources_sha256"]:
        raise ValueError("Nguồn đã thay đổi từ lúc tạo câu hỏi; chạy lại bước extract và questions")


def finalize(target: Path, questions_file: Path = EVAL / TEST) -> None:
    """Ghi chú nhãn và SHA-256 bộ câu hỏi vào kết quả của compare_strucchunk_legal_kg."""
    result = load(target)
    result["label_note"] = LABEL_NOTE
    result["questions_sha256"] = hashlib.sha256(questions_file.read_bytes()).hexdigest()
    target.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def report(results: Path = RESULTS) -> None:
    result = load(results / COMPARISON)
    if result["questions_sha256"] != hashlib.sha256((EVAL / TEST).read_bytes()).hexdigest():
        raise ValueError("Kết quả thuộc bộ câu hỏi khác")
    rows = load(EVAL / TEST)["questions"]
    groups = {"Tất cả": [q["id"] for q in rows],
              "v3": [q["id"] for q in rows if q["id"].startswith("SC-")],
              "v4": [q["id"] for q in rows if q["id"].startswith("V4-")],
              "Xử phạt": [q["id"] for q in rows if q["stratum"] == "xu_phat"],
              "Khác": [q["id"] for q in rows if q["stratum"] == "khac"]}
    labels = {"naive100w": "Naive 100 từ", "strucchunk": "StrucChunk",
              "legal_kg": "Legal KG", "struckg": "StrucKG"}
    lines = ["# Kết quả trên bộ test 122 câu (văn bản ngày 17/12/2026)", "", result["label_note"], "",
             "Giữ cấu hình đã chọn trên dev v3 của kho gốc. Kho văn bản và nhãn khác bộ gốc ngày 10/12/2026 "
             "nên chênh lệch giữa hai bộ không đo riêng tác động của thuật toán.", "",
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
    (results / "ket_qua.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:13]))
