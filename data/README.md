# Dữ liệu

> **Nguồn ngày 17/12/2026** gồm 13 văn bản và 1 phụ lục. Xem [bộ 122 câu cập nhật và lệnh tái lập](evaluation/refresh_20261217/README.md). Đây là bộ kết quả chính, chạy bằng `python -m scripts.evaluation.refresh_122 extract questions index compare`. Các kết quả và lệnh `scripts.reproduce` dưới đây thuộc bộ gốc ngày 10/12/2026, dựng từ 8 DOCX lưu ở commit `41485fe`. Hai bộ và cách tái lập: [docs/tai_lap.md](../docs/tai_lap.md).

Đầu vào là các tệp DOCX. `raw/` chứa kho ngày 17/12/2026, được dựng vào `refresh_20261217/` bằng `python -m scripts.evaluation.refresh_122`. Các thư mục `extracted/`, `strucchunks/`, `legal_kg/` và `retrieval_index/` thuộc kho gốc ngày 10/12/2026, sinh bằng `python -m scripts.reproduce` từ 8 DOCX ở commit `41485fe` (xem [docs/tai_lap.md](../docs/tai_lap.md)). Phần nhãn do người gán trong `evaluation/` không sinh lại được.

| Thư mục | Nội dung | Sinh bởi | Git |
|---|---|---|---|
| `raw/` | 13 văn bản và phụ lục TT 65 | nguồn ngày 17/12/2026 | có |
| `refresh_20261217/` | `extracted/`, `strucchunks/`, `legal_kg/`, `retrieval_index/` của kho 17/12/2026, cùng cấu trúc với các thư mục bên dưới | `refresh_122 extract index` | không |
| `extracted/` | `document.json` mỗi văn bản: khối, cây Điều/Khoản/Điểm, dẫn chiếu đã phân giải; `manifest.json` | `reproduce extract --raw-dir` (`scripts.legal_extractor`), kho gốc | có |
| `strucchunks/` | chunk StrucChunk (tách theo độ dài, chồng lấn 15%, tối đa 3 trích đoạn dẫn chiếu) | `reproduce extract` (`scripts.strucchunk --split-strategy length`) | có |
| `legal_kg/` | `graph.json`, `corpus-<cấp>.json`, chỉ mục dense `dense-<cấp>*.faiss` cho 5 cấp và `dense-point-struc*` (nhúng có breadcrumb của StrucKG) | `reproduce extract` (đồ thị, corpus), `reproduce index` (chỉ mục) | không |
| `retrieval_index/` | chỉ mục BM25 + BGE-M3 của StrucChunk; `current.json` trỏ tới generation đang dùng | `reproduce index` | không |
| `evaluation/` | bộ câu hỏi, nhãn, phiếu duyệt, kết quả so sánh | xem [evaluation/README.md](evaluation/README.md) | có |
| `baselines/` | chunk cố định 500 token (`fixed500`) và StrucChunk không trích đoạn (`strucchunk_noref`) của giai đoạn đầu; không dùng trong luận văn | `scripts.legal_extractor.baseline_chunk` | có |

Trong `retrieval_index/` còn vài thư mục của các thử nghiệm đầu (`fixed500/`, `strucchunk_noref/`, `luat_36/`) và các generation cũ. Chúng không được dùng cho kết quả luận văn và có thể xóa để giải phóng dung lượng.

Mô hình nhúng là `BAAI/bge-m3`, revision `5617a9f61b028005a4858fdac845db406aefb181`. Mọi chỉ mục ghi model/revision trong metadata, và bộ so sánh dừng lại nếu các chỉ mục không cùng model.
