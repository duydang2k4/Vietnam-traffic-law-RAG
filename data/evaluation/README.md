# Dữ liệu đánh giá

Bản đồ mọi tệp trong thư mục này: tệp là gì, sinh bởi lệnh nào và có dùng trong luận văn không. Các lệnh chạy tại thư mục gốc.

Kết quả chính dùng kho văn bản ngày 17/12/2026 (`data/raw`). Bộ câu hỏi, kết quả và báo cáo của kho gốc ngày 10/12/2026 nằm trong [`data/ban_goc_20261210/`](../ban_goc_20261210/README.md). Quá trình xây bộ câu hỏi (v3, v4) và các mẫu kiểm chứng nhãn cạnh vẫn ở đây, vì đó là nguồn gốc của bộ test và là nhãn do người gán.

**Trạng thái:** **chính** là dùng cho kết quả luận văn. **phụ** là kiểm chứng hoặc tư liệu. **nhãn người** là phiếu do người điền, không sinh lại được.

## Bộ test 122 câu

| Tệp | Nội dung | Sinh bởi | Trạng thái |
|---|---|---|---|
| `reference_questions_test_122.json` | **Bộ test**: 62 câu test v3 và 60 câu v4 trên kho 17/12/2026, có trường `stratum` (`xu_phat` 63, `khac` 59) và SHA-256 của từng DOCX nguồn | `reproduce questions` (`scripts.evaluation.migrate_test_122`) | chính |
| `cau_hoi_test_122_noi_dung.csv` | Bộ test dạng bảng: câu hỏi và nội dung các quy định cần tìm (để đọc, đưa vào phụ lục) | như trên | chính |
| `duyet.md` | Phiếu duyệt 24 câu có nguy cơ sai sau khi đổi kho văn bản, tác giả duyệt ngày 17/12/2026 | — | nhãn người |
| `ket_qua/comparison_122.json` | Kết quả **từng câu** của mọi cấu hình: 4 hệ thống, các biến thể Legal KG/StrucChunk, 8 biến thể ablation StrucKG; bootstrap 2000 lần, seed 20261207 | `reproduce compare` | chính |
| `ket_qua/ket_qua.md` | Bảng tổng hợp theo toàn tập, v3, v4 và hai tầng | `reproduce report` | chính |

Bảng, hình và báo cáo cho luận văn nằm ở [`docs/thesis_results/bo_test_122/`](../../docs/thesis_results/bo_test_122/).

## Tập dev 30 câu

Tập dev v3 (30 câu, `split_v3.json` trong kho gốc) dùng để chọn cấu hình. Ngày 18/12/2026, tập này được chuyển sang kho 17/12/2026 theo cùng quy tắc với bộ test. Tập dev không dùng chung điều gốc với bộ test. Kết quả trên bộ test hiện tại vẫn dùng cấu hình đã chọn trên tập dev của kho gốc.

| Tệp | Nội dung | Sinh bởi | Trạng thái |
|---|---|---|---|
| `reference_questions_dev_30.json` | **Tập dev** trên kho 17/12/2026, có trường `stratum` (`xu_phat` 14, `khac` 16). Viết lại SC-016 (đổi chức danh sang Đội trưởng, khoản 3 Điều 43 NĐ 168, để giữ câu hỏi về ngoại lệ buộc tái xuất) và SC-085 (cấp huyện thành cấp xã, thêm khoản 2 Điều 45) | `reproduce questions` (`migrate_test_122.dev_questions`) | chính |
| `cau_hoi_dev_30_noi_dung.csv` | Tập dev dạng bảng | như trên | chính |
| `duyet_dev.md` | Phiếu duyệt 6 câu có thay đổi sau khi đổi kho văn bản, tác giả duyệt ngày 18/12/2026 | — | nhãn người |

### Chuyển bộ 122 câu từ kho gốc sang kho 17/12/2026

Đầu vào là bộ 122 câu đã duyệt trên kho gốc (`ban_goc_20261210/evaluation/reference_questions_test_122.json`). Mỗi bằng chứng được ánh xạ sang văn bản mới theo mã văn bản và mã nút. Script dừng nếu một bằng chứng trỏ tới nội dung đã bãi bỏ, nằm ngoài văn bản hoặc chunk StrucChunk, làm câu đổi tầng, hoặc câu hỏi chép nguyên văn quá 8 từ của bằng chứng.

Giữ mã câu, thứ tự, loại và tầng của toàn bộ 122 câu. Giữ cách hỏi của 114 câu. Trong 28 câu có đoạn trích khác: 8 câu đổi cách hỏi, 3 câu cập nhật mô tả căn cứ, 10 câu được rà lại phạm vi, 7 câu chỉ khác thuật ngữ hoặc chính tả. Tổng số mục bằng chứng giảm từ 251 xuống 246. Xem [đối chiếu trước khi sửa](../../docs/doi_chieu_122_raw_20261217.md) và [phiếu duyệt](duyet.md).

| Mã | Quyết định | Căn cứ trong kho mới |
|---|---|---|
| SC-020 | Hỏi nhóm thông tin sát hạch và nguồn cung cấp dữ liệu. Bỏ sáu mục cũ, dùng hai mục mới. | NĐ 151, khoản 14 Điều 11 và khoản 10 Điều 12 |
| SC-026 | Hỏi hạn mức phạt tiền ghi cho Giám đốc Khu Quản lý đường bộ. | NĐ 168, điểm b khoản 1 Điều 44 |
| SC-055 | Bỏ yêu cầu xác định nơi hạ tải. | NĐ 168, Điều 21 và điểm c khoản 5 Điều 47 |
| SC-059 | Đổi chủ thể sang Giám đốc Sở Xây dựng, điểm đ thành điểm d. | NĐ 168, điểm d khoản 2 Điều 44 và điểm a khoản 3 Điều 3 |
| SC-070 | Bỏ mốc bản gốc, hỏi về cấp tỉnh, cập nhật căn cứ khắc phục hậu quả. | NĐ 168, điểm đ khoản 2 Điều 42 và điểm c khoản 3 Điều 3 |
| V4-038 | Chỉ rõ xe gia đình hai hàng ghế, không kinh doanh vận tải. | VBHN 55, khoản 3 Điều 10 |
| V4-042 | Hỏi về Cục trưởng Cục Đường bộ Việt Nam, bỏ mục tịch thu, nêu rõ mức trần cho cá nhân và tổ chức. Điểm d mới là biện pháp khắc phục, ngoài phạm vi câu hỏi. | NĐ 168, điểm a, b, c khoản 3 Điều 44 và khoản 2 Điều 45 |
| V4-055 | Hỏi về quốc lộ do Bộ Xây dựng quản lý. | VBHN 74, điểm a khoản 3 Điều 10 |
| SC-028, SC-062 | Cập nhật vai trò Bộ Xây dựng, Bộ trưởng Bộ Xây dựng trong bằng chứng. | VBHN 49, khoản 2 Điều 82; VBHN 55, điểm h khoản 5 Điều 42 |
| V4-046 | Bổ sung dữ liệu thanh toán điện tử, cập nhật cơ quan và phạm vi dữ liệu đào tạo. | NĐ 151, Điều 12 |

Lưu ý khi trình bày: NĐ 151 và NĐ 168 là bản tự hợp nhất, chưa xác minh hiệu lực từng quy định hay tính đầy đủ. Ở SC-063 (và một phần SC-060), văn bản khác trong kho có đoạn trả lời được câu hỏi nhưng bộ chấm chỉ tính bằng chứng trong văn bản của câu hỏi. Cấu hình hệ thống được chọn trên dev v3 của kho gốc và giữ nguyên.

## Tập dev 40 câu và bộ test 200 câu (bộ v5)

Thêm 10 câu dev (D5-) và 78 câu test (V5-) trên kho 17/12/2026, phủ cả 6 văn bản chưa có câu hỏi. Tác giả gán nhãn mù 15 câu rồi duyệt cả 88 câu ngày 18/12/2026. Quy trình, quyết định duyệt và độ đồng thuận mù xem [`scenario_v5/README.md`](scenario_v5/README.md); kế hoạch tinh chỉnh và chạy xem [`scenario_v5/preregistration.md`](scenario_v5/preregistration.md). Mã câu, tầng và nhãn giữ nguyên khi gộp; dev và test không dùng chung điều gốc.

| Tệp | Nội dung | Sinh bởi | Trạng thái |
|---|---|---|---|
| `reference_questions_dev_40.json` | **Tập dev 40 câu**: 30 câu của `reference_questions_dev_30.json` và 10 câu D5- (`xu_phat` 16, `khac` 24) | `reproduce questions` (`scripts.evaluation.scenario_v5.merge_sets`) | chính |
| `reference_questions_test_200.json` | **Bộ test 200 câu**: 122 câu của `reference_questions_test_122.json` (hậu kiểm) và 78 câu V5- (`xu_phat` 93, `khac` 107). Khi báo cáo tách riêng 122 câu, 78 câu mới và 200 câu | như trên | chính |
| `cau_hoi_dev_40_noi_dung.csv`, `cau_hoi_test_200_noi_dung.csv` | Hai bộ trên dạng bảng | như trên | chính |
| `ket_qua/comparison_dev_40.json` | Kết quả từng câu trên dev 40 của mọi cấu hình, dùng để chọn cấu hình (Sửa đổi 1 của `scenario_v5/preregistration.md`); giữ `struckg\|point\|full` | `compare_strucchunk_legal_kg --questions reference_questions_dev_40.json` | chính |
| `ket_qua/comparison_200.json` | Kết quả từng câu trên test 200, **chạy một lần** từ commit đóng băng `8e08608`; không chạy lại để tinh chỉnh | `compare_strucchunk_legal_kg --questions reference_questions_test_200.json` | chính |

Bảng, hình và báo cáo cho bộ 200 câu nằm ở [`docs/thesis_results/bo_test_200/`](../../docs/thesis_results/bo_test_200/) (`reproduce report`, `scripts.evaluation.scenario_v5.report_200`).

## Quá trình xây bộ câu hỏi (trên kho gốc)

Các tệp sinh ra từ những phiếu này (`reference_questions_v3.json`, `split_v3.json`, `reference_questions_v4.json`, bộ 122 câu gốc) nằm ở `ban_goc_20261210/evaluation/`.

| Tệp | Nội dung | Trạng thái |
|---|---|---|
| `scenario_v3/candidates.json`, `candidates_batch2.json` | Ứng viên R/F/S (chọn xác định từ bộ phân giải; chỉ để đề xuất) — `scenario_v3.build_candidates` | phụ |
| `scenario_v3/questions_draft.json` | Câu hỏi + nhãn sau duyệt (nguồn của `reference_questions_v3.json`) | chính |
| `scenario_v3/review.md`, `review_batch2.md` | Phiếu duyệt nhãn v3 đã tick và nhận xét (duyệt 07/12/2026) | nhãn người |
| `scenario_v4/preregistration.md` | **Đăng ký trước** v4: mục đích, cách chọn seed, quy tắc nhãn, hệ thống, thước đo, các sửa đổi có ghi ngày | chính: trích dẫn trong luận văn |
| `scenario_v4/seeds.json` | 60 quy định gốc chọn ngẫu nhiên (seed `v4-2026-12-10`) — `scenario_v4.sample_seeds` | chính |
| `scenario_v4/questions_draft.json` | 60 câu hỏi (viết trước khi gán nhãn) — kiểm tra bằng `scenario_v4.check_questions` | chính |
| `scenario_v4/blind_labelling.md` | Phiếu gán nhãn mù 15 câu, người dùng điền trước khi xem nhãn nháp | nhãn người |
| `scenario_v4/blind_agreement.json` | Độ khớp nhãn mù với nhãn nháp (Dice 0.842) | phụ (tính thủ công) |
| `scenario_v4/gold_draft.json` → `gold.json` | Nhãn nháp → nhãn chốt (121 node) | chính |
| `scenario_v4/review.md` | Phiếu duyệt nhãn v4 đã tick và nhận xét (duyệt 10/12/2026) | nhãn người |

`build_questions`, `build_reference` và `check_questions` **không ghi đè** phiếu duyệt đã có nội dung khác. Muốn sinh phiếu mới thì truyền `--review <tệp khác>` (hoặc `--overwrite-review` / `--overwrite-blind` nếu thật sự muốn ghi đè).

`preregistration.md` được giữ nguyên như lúc đóng băng, nên các đường dẫn trong đó là đường dẫn cũ (xem bảng đối chiếu bên dưới).

## Kiểm chứng bộ phân loại nhãn cạnh (StrucKG, trên kho gốc)

| Tệp | Nội dung | Trạng thái |
|---|---|---|
| `edge_labels/sample.json`, `review.md` | Mẫu 1: 104 cạnh (13/nhãn, seed `edges-v1`), người dùng gán nhãn; luật v2 được sửa **sau khi** đọc mẫu này (điểm lạc quan) | nhãn người |
| `edge_labels/review_labelled_backup.md` | Bản sao lưu phiếu mẫu 1 đã gán nhãn | nhãn người |
| `edge_labels/score*.json` | Điểm của bộ phân loại v1/v2/v3 trên mẫu 1 — `struckg.edge_sample score --score-name …` | phụ |
| `edge_labels_v2/sample.json`, `review.md` | Mẫu 2: 40 cạnh độc lập (5/nhãn, seed `edges-v2`, loại mẫu 1), gán nhãn 09/12/2026 — điểm **held-out** của bộ phân loại | nhãn người |
| `edge_labels_v2/score*.json` | Điểm trên mẫu 2 (v2: nhãn 0.90, quyết định 0.925; v3: hậu kiểm) | chính (bảng kiểm chứng nhãn cạnh) |

## Đối chiếu đường dẫn cũ (trước 17/12/2026)

`preregistration.md`, các phiếu duyệt và lịch sử commit dùng đường dẫn cũ:

| Đường dẫn cũ | Đường dẫn hiện tại |
|---|---|
| `data/evaluation/chunking_comparison/` | `data/ban_goc_20261210/evaluation/chunking_comparison/` |
| `data/evaluation/reference_questions_v2.json`, `_v3.json`, `_v4.json`, `split_v2.json`, `split_v3.json` | `data/ban_goc_20261210/evaluation/` (cùng tên) |
| `data/evaluation/reference_questions_test_122.json`, `cau_hoi_test_122_noi_dung.csv` (bản gốc) | `data/ban_goc_20261210/evaluation/` (cùng tên); tên cũ giờ là bản trên kho mới |
| `data/evaluation/cau_hoi_test_v3*.csv`, `data/evaluation/archive/` | `data/ban_goc_20261210/evaluation/` |
| `data/evaluation/refresh_20261217/` | `data/evaluation/` (bộ câu hỏi, `duyet.md`) và `data/evaluation/ket_qua/` (kết quả) |
| `data/extracted`, `data/strucchunks`, `data/baselines` (kho gốc) | `data/ban_goc_20261210/` (cùng tên) |
| `docs/thesis_results/bo_test_gop_122/`, `v3_test_62/` | `docs/thesis_results/ban_goc_20261210/` |
| `scripts/evaluation/refresh_122.py` | `scripts/evaluation/migrate_test_122.py`, điều phối bằng `scripts/reproduce.py` |
