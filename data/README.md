# Dữ liệu

Đầu vào là các tệp DOCX trong `raw/`: kho văn bản ngày 17/12/2026. Mọi thư mục khác sinh lại được bằng `python -m scripts.reproduce` (xem [docs/tai_lap.md](../docs/tai_lap.md)), trừ phần nhãn do người gán trong `evaluation/`. Kho gốc ngày 10/12/2026 và kết quả của nó được lưu riêng trong [`ban_goc_20261210/`](ban_goc_20261210/README.md).

| Thư mục | Nội dung | Sinh bởi | Git |
|---|---|---|---|
| `raw/` | 13 văn bản và phụ lục TT 65 (xem bảng dưới) | tải thủ công; NĐ 151, NĐ 168 tự hợp nhất | có |
| `extracted/` | `document.json` mỗi văn bản: khối, cây Điều/Khoản/Điểm, dẫn chiếu đã phân giải; `manifest.json` | `reproduce extract` (`scripts.legal_extractor`) | có |
| `strucchunks/` | chunk StrucChunk (tách theo độ dài, chồng lấn 15%, tối đa 3 trích đoạn dẫn chiếu) | `reproduce extract` (`scripts.strucchunk --split-strategy length`) | có |
| `legal_kg/` | `graph.json`, `corpus-<cấp>.json` cho 5 cấp, chỉ mục dense `dense-point*`, `dense-naive100w*` và `dense-point-struc*` (nhúng có breadcrumb của StrucKG) | `reproduce extract` (đồ thị, corpus), `reproduce index` (chỉ mục) | không |
| `retrieval_index/` | chỉ mục BM25 + BGE-M3 của StrucChunk; `current.json` trỏ tới generation đang dùng | `reproduce index` | không |
| `evaluation/` | bộ test 122 câu, phiếu duyệt, kết quả so sánh, quá trình xây bộ câu hỏi | xem [evaluation/README.md](evaluation/README.md) | có |
| `ban_goc_20261210/` | kho gốc 8 DOCX, trích xuất, chunk, bộ câu hỏi v2/v3/v4 và kết quả ngày 10/12/2026 (đóng băng) | xem [README](ban_goc_20261210/README.md) | có (trừ chỉ mục) |

## Kho văn bản ngày 17/12/2026

| Tệp | Văn bản |
|---|---|
| `vbhn_49_vbhn_vpqh.docx` | Luật Đường bộ 35/2024/QH15, văn bản hợp nhất 49/VBHN-VPQH (xác thực 17/3/2026, gồm sửa đổi của Luật 118/2025/QH15) |
| `vbhn_55_vbhn_vpqh.docx` | Luật Trật tự, an toàn giao thông đường bộ 36/2024/QH15, văn bản hợp nhất |
| `nghi_dinh_151_2024_nd_cp_tu_hop_nhat.docx` | NĐ 151/2024/NĐ-CP hướng dẫn Luật TTATGTĐB, **tự hợp nhất** |
| `nghi_dinh_168_2024_nd_cp_tu_hop_nhat.docx` | NĐ 168/2024/NĐ-CP xử phạt vi phạm hành chính, trừ và phục hồi điểm GPLX, **tự hợp nhất** |
| `vbhn_65_2026_vbhn_nd_bxd.docx` | NĐ 165/2024/NĐ-CP hướng dẫn Luật Đường bộ và Điều 77 Luật TTATGTĐB, văn bản hợp nhất |
| `vbhn_58_vbhn_bxd.docx` | NĐ 158/2024/NĐ-CP về hoạt động vận tải đường bộ, văn bản hợp nhất |
| `nghi_dinh_94_2026_nd_cp.docx` | NĐ 94/2026/NĐ-CP về đào tạo và sát hạch lái xe |
| `vbhn_26_vbhn_bxd.docx` | TT 12/2025/TT-BXD về tải trọng, khổ giới hạn đường bộ, xe quá khổ quá tải, văn bản hợp nhất |
| `vbhn_27_vbhn_bxd.docx` | TT 14/2025/TT-BXD về đào tạo lái xe, bồi dưỡng kiến thức pháp luật, văn bản hợp nhất |
| `vbhn_41_vbhn_bca.docx` | TT 79/2024/TT-BCA về cấp, thu hồi chứng nhận đăng ký xe, biển số xe, văn bản hợp nhất |
| `vbhn_74_2026_vbhn_tt_bxd.docx` | TT 38/2024/TT-BGTVT về tốc độ và khoảng cách an toàn, văn bản hợp nhất |
| `thong_tu_108_2026_tt_bca.docx` | TT 108/2026/TT-BCA về sát hạch, cấp giấy phép lái xe |
| `thong_tu_65_2024_tt_bca.docx`, `…_phu_luc.docx` | TT 65/2024/TT-BCA về kiểm tra kiến thức pháp luật, và phụ lục biểu mẫu |

Về Luật Đường bộ: đã có VBHN 144/2026/VBHN-LQ-VPQH (xác thực 23/9/2026), hợp nhất thêm Luật 24/2026/QH16. Luật 24/2026 có hiệu lực từ 01/03/2027, sau mốc 17/12/2026, nên kho vẫn dùng VBHN 49.

Mô hình nhúng là `BAAI/bge-m3`, revision `5617a9f61b028005a4858fdac845db406aefb181`. Mọi chỉ mục ghi model/revision trong metadata, và bộ so sánh dừng lại nếu các chỉ mục không cùng model. Đồ thị và chỉ mục ghi đường dẫn tuyệt đối tới `extracted/` và `strucchunks/` để phát hiện dữ liệu cũ; khi chuyển thư mục cần dựng lại (`reproduce extract index`).
