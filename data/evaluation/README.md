# Dữ liệu đánh giá

> **Nguồn ngày 17/12/2026** gồm 13 văn bản và 1 phụ lục. Xem [bộ 122 câu cập nhật và lệnh tái lập](refresh_20261217/README.md). Đây là bộ kết quả chính, chạy bằng `python -m scripts.evaluation.refresh_122 extract questions index compare`. Các kết quả và lệnh `scripts.reproduce` dưới đây thuộc bộ gốc ngày 10/12/2026, dựng từ 8 DOCX lưu ở commit `41485fe`. Hai bộ và cách tái lập: [docs/tai_lap.md](../../docs/tai_lap.md).

Bản đồ mọi tệp trong thư mục này: tệp là gì, sinh bởi lệnh nào, và có dùng trong luận văn không. Các lệnh chạy tại thư mục gốc. Đường dẫn được giữ nguyên vì `preregistration.md`, các phiếu duyệt và lịch sử commit đều tham chiếu tới chúng.

**Trạng thái:** **chính** là dùng cho kết quả luận văn. **phụ** là kiểm tra hồi quy, kiểm chứng, hoặc thành phần của bộ chính. **nhãn người** là phiếu do người dùng điền, không sinh lại được. **lưu trữ** là giai đoạn đầu, không dùng.

## Bộ câu hỏi và chia dev/test

| Tệp | Nội dung | Sinh bởi | Trạng thái |
|---|---|---|---|
| `reference_questions_test_122.json` | **Bộ test cuối cùng**: 62 câu test v3 + 60 câu v4, thêm trường `stratum` (`xu_phat` 63 / `khac` 59) | `scenario_v4.build_test_set` | chính |
| `cau_hoi_test_122_noi_dung.csv` | Bộ test 122 câu dạng bảng: câu hỏi + nội dung các quy định cần tìm (để đọc/đưa vào phụ lục) | `scenario_v4.export_test_csv` | chính |
| `reference_questions_v3.json` | 92 câu tình huống (R 43 / F 24 / S 25), nhãn được người dùng duyệt 07/12/2026 | `scenario_v3.build_questions` từ `scenario_v3/questions_draft.json` | chính |
| `split_v3.json` | Chia v3: dev 30 / test 62, gom theo điều nguồn, phân tầng theo loại, seed `v3-167` | `make_split --questions …v3.json --output …split_v3.json --stratify type --dev-count 30 --seed v3-167` | chính |
| `reference_questions_v4.json` | 60 câu v4 (đăng ký trước), nhãn được người dùng duyệt 10/12/2026 | `scenario_v4.build_reference` từ `scenario_v4/gold.json` | chính |
| `cau_hoi_test_v3.csv`, `cau_hoi_test_v3_noi_dung.csv` | Test v3 (62 câu) dạng bảng | xuất thủ công (không có script; định dạng giống `export_test_csv`) | phụ |
| `reference_questions_v2.json` | 120 câu theo mẫu, nhãn sinh tự động từ bộ phân giải (vòng lặp với cạnh dẫn chiếu) | `build_reference_questions` (ghi lại generation của chỉ mục; **không** chạy lại nếu không cần, vì `split_v2.json` khóa theo SHA-256 của tệp) | phụ: chỉ kiểm tra hồi quy |
| `split_v2.json` | Chia v2: dev 40 / test 80, seed `v2-23` | `make_split` (mặc định) | phụ |

## Kết quả so sánh (`chunking_comparison/`)

Mỗi tệp `comparison_*.json` chứa kết quả **từng câu** của mọi cấu hình (4 hệ thống chính, các biến thể Legal KG/StrucChunk, 8 biến thể ablation của StrucKG), bootstrap 2000 lần với seed 20261207. Mọi hình/bảng được tính lại từ các tệp này.

| Tệp | Bộ câu hỏi | Sinh bởi (`python -m scripts.evaluation.compare_strucchunk_legal_kg …`) | Trạng thái |
|---|---|---|---|
| `comparison_v3_dev.json` | dev v3 (30): chọn cấu hình Legal KG, chốt StrucKG | `--questions …v3.json --split-file …split_v3.json --split dev --output …` | chính (chỉ cho ablation/chọn cấu hình) |
| `comparison_v3_test.json` | test v3 (62) | như trên, `--split test` | chính |
| `comparison_v4.json` | v4 (60) | `--questions …v4.json --split all --fields question_no_quote --dev-report …comparison_v3_dev.json --output …` | chính |
| `report_v4.json` | báo cáo v4 theo `preregistration.md` mục 6 (v4, tầng đăng ký trước, gộp) | `scenario_v4.report` | chính |
| `comparison_dev.json`, `comparison_test.json` | dev/test v2 | `--split dev` / `--split test` (mặc định v2) | phụ: hồi quy v2 |

Lệnh đầy đủ: `python -m scripts.reproduce compare --dry-run`. Lưu ý: trường `label_note` trong `comparison_v4.json` là chuỗi cố định từ thời v2, không đúng cho v4. Nhãn v4 do người đọc văn bản gán.

## Quá trình xây bộ câu hỏi

| Tệp | Nội dung | Trạng thái |
|---|---|---|
| `scenario_v3/candidates.json`, `candidates_batch2.json` | Ứng viên R/F/S (chọn xác định từ bộ phân giải; chỉ để đề xuất) — `scenario_v3.build_candidates` | phụ |
| `scenario_v3/questions_draft.json` | Câu hỏi + nhãn sau duyệt (nguồn của `reference_questions_v3.json`) | chính |
| `scenario_v3/review.md`, `review_batch2.md` | Phiếu duyệt nhãn v3 đã tick và nhận xét | nhãn người |
| `scenario_v4/preregistration.md` | **Đăng ký trước** v4: mục đích, cách chọn seed, quy tắc nhãn, hệ thống, thước đo, các sửa đổi có ghi ngày | chính: trích dẫn trong luận văn |
| `scenario_v4/seeds.json` | 60 quy định gốc chọn ngẫu nhiên (seed `v4-2026-12-10`) — `scenario_v4.sample_seeds` | chính |
| `scenario_v4/questions_draft.json` | 60 câu hỏi (viết trước khi gán nhãn) — kiểm tra bằng `scenario_v4.check_questions` | chính |
| `scenario_v4/blind_labelling.md` | Phiếu gán nhãn mù 15 câu, người dùng điền trước khi xem nhãn nháp | nhãn người |
| `scenario_v4/blind_agreement.json` | Độ khớp nhãn mù của người dùng với nhãn nháp (Dice 0.842) | phụ (tính thủ công, không có script) |
| `scenario_v4/gold_draft.json` → `gold.json` | Nhãn nháp → nhãn chốt (121 node) | chính |
| `scenario_v4/review.md` | Phiếu duyệt nhãn v4 đã tick và nhận xét (gồm các câu mà luật hiện hành khác corpus) | nhãn người |

`build_questions`, `build_reference` và `check_questions` **không ghi đè** phiếu duyệt đã có nội dung khác. Muốn sinh phiếu mới thì truyền `--review <tệp khác>` (hoặc `--overwrite-review` / `--overwrite-blind` nếu thật sự muốn ghi đè).

## Kiểm chứng bộ phân loại nhãn cạnh (StrucKG)

| Tệp | Nội dung | Trạng thái |
|---|---|---|
| `edge_labels/sample.json`, `review.md` | Mẫu 1: 104 cạnh (13/nhãn, seed `edges-v1`), người dùng gán nhãn; luật v2 được sửa **sau khi** đọc mẫu này (điểm lạc quan) | nhãn người |
| `edge_labels/review_labelled_backup.md` | Bản sao lưu phiếu mẫu 1 đã gán nhãn | nhãn người |
| `edge_labels/score*.json` | Điểm của bộ phân loại v1/v2/v3 trên mẫu 1 — `struckg.edge_sample score --score-name …` | phụ |
| `edge_labels_v2/sample.json`, `review.md` | Mẫu 2: 40 cạnh độc lập (5/nhãn, seed `edges-v2`, loại mẫu 1), gán nhãn 09/12/2026 — điểm **held-out** của bộ phân loại | nhãn người |
| `edge_labels_v2/score*.json` | Điểm trên mẫu 2 (v2: nhãn 0.90, quyết định 0.925; v3: hậu kiểm) | chính (bảng kiểm chứng nhãn cạnh) |

## Lưu trữ (`archive/`)

Kết quả giai đoạn đầu (03–04/12/2026) với bộ đánh giá riêng của StrucChunk, trước khi có bộ so sánh chung. Không dùng trong luận văn, chỉ giữ để tra lịch sử: `reference_questions_v1.json`, `report_v2.json`, `fixed500.json`, `strucchunk.json`, `strucchunk_noref.json`, `strucchunk_vs_legal_kg.json`.
