# Dữ liệu

Đầu vào duy nhất là các tệp DOCX trong `raw/`. Mọi thư mục khác sinh lại được bằng `python -m scripts.reproduce` (xem [docs/tai_lap.md](../docs/tai_lap.md)), trừ phần nhãn do người gán trong `evaluation/`.

| Thư mục | Nội dung | Sinh bởi | Git |
|---|---|---|---|
| `raw/` | 7 văn bản (Luật 35/2024, Luật 36/2024, NĐ 151/2024, NĐ 168/2024, NĐ 94/2026, TT 38/2024, TT 65/2024) và phụ lục TT 65 | tải thủ công, bản gốc/v1 | có |
| `extracted/` | `document.json` mỗi văn bản: khối, cây Điều/Khoản/Điểm, dẫn chiếu đã phân giải; `manifest.json` | `reproduce extract` (`scripts.legal_extractor`) | có |
| `strucchunks/` | chunk StrucChunk (tách theo độ dài, chồng lấn 15%, tối đa 3 trích đoạn dẫn chiếu) | `reproduce extract` (`scripts.strucchunk --split-strategy length`) | có |
| `legal_kg/` | `graph.json`, `corpus-<cấp>.json`, chỉ mục dense `dense-<cấp>*.faiss` cho 5 cấp và `dense-point-struc*` (nhúng có breadcrumb của StrucKG) | `reproduce extract` (đồ thị, corpus), `reproduce index` (chỉ mục) | không |
| `retrieval_index/` | chỉ mục BM25 + BGE-M3 của StrucChunk; `current.json` trỏ tới generation đang dùng | `reproduce index` | không |
| `evaluation/` | bộ câu hỏi, nhãn, phiếu duyệt, kết quả so sánh | xem [evaluation/README.md](evaluation/README.md) | có |
| `baselines/` | chunk cố định 500 token (`fixed500`) và StrucChunk không trích đoạn (`strucchunk_noref`) của giai đoạn đầu; không dùng trong luận văn | `scripts.legal_extractor.baseline_chunk` | có |

Trong `retrieval_index/` còn vài thư mục của các thử nghiệm đầu (`fixed500/`, `strucchunk_noref/`, `luat_36/`) và các generation cũ. Chúng không được dùng cho kết quả luận văn và có thể xóa để giải phóng dung lượng.

Mô hình nhúng là `BAAI/bge-m3`, revision `5617a9f61b028005a4858fdac845db406aefb181`. Mọi chỉ mục ghi model/revision trong metadata, và bộ so sánh dừng lại nếu các chỉ mục không cùng model.
