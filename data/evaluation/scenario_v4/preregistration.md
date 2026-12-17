# Đăng ký trước: bộ câu hỏi kiểm chứng v4

Lập ngày 10/12/2026, **trước khi soạn câu hỏi và trước khi chạy bất kỳ hệ thống nào trên v4**.
Mã nguồn truy hồi và đánh giá được đóng băng tại commit `8d86eb3a1cdf7c66212e8727102027d1bd641da6`
(mọi thay đổi sau đó chỉ thuộc `scripts/evaluation/scenario_v4/` và dữ liệu v4).

## 1. Mục đích

Kiểm chứng kết quả của test v3 (62 câu) trên một bộ câu hỏi:

- không chọn ứng viên qua cạnh dẫn chiếu của bộ phân giải (v3 có thiên lệch chọn mẫu với câu loại R);
- có tỉ lệ câu cần dẫn chiếu ngược hình thành tự nhiên theo văn bản (v3: 28/30 câu thuộc điều xử phạt là loại R, trong khi tỉ lệ thực tế khoảng 65%);
- có nhãn gán bằng cách đọc văn bản, kể cả nhãn nằm ở văn bản khác;
- tăng cỡ mẫu (gộp v3 test + v4 khoảng 120 câu).

## 2. Chọn quy định gốc

`python -m scripts.evaluation.scenario_v4.sample_seeds` (seed `v4-2026-12-10`), kết quả tại `seeds.json`:

- Tầng `xu_phat`, 30 câu: lấy mẫu đều trên đơn vị hành vi trong các điều "Xử phạt…" của NĐ 168/2024 (khoản "Phạt tiền…/Phạt cảnh cáo…"), tối đa 2 quy định gốc mỗi điều.
- Tầng `khac`, 30 câu: Luật 35 (5), Luật 36 (5), NĐ 168 phần còn lại (4), NĐ 151 (4), NĐ 94 (4), TT 38 (4), TT 65 (4); tối đa 1 quy định gốc mỗi điều.
- Loại trừ: các điều nguồn của câu dev v3 (24 điều), các điều hiệu lực/thi hành.
- Không đọc `references` hay đồ thị khi lấy mẫu.
- Thay thế: chỉ khi không soạn được câu hỏi hợp lý từ quy định gốc; lấy quy định dự phòng kế tiếp **cùng nhóm**, theo thứ tự; ghi lý do vào `seeds.json` → `replaced`.

## 3. Soạn câu hỏi

- Tầng `xu_phat`: tình huống một người/tổ chức thực hiện hành vi ở quy định gốc; câu hỏi **luôn theo cùng khuôn**: hỏi người đó bị xử lý thế nào (mức phạt và các hình thức xử phạt, biện pháp khác nếu có). Khuôn này áp dụng như nhau dù hành vi có hay không có quy định hệ quả ở nơi khác.
- Tầng `khac`: câu hỏi tự nhiên mà quy định gốc trả lời.
- Không nêu số hiệu điều/khoản/điểm; không chép nguyên văn quá 7 từ liên tiếp (kiểm tra tự động như v3).
- Câu hỏi được soạn và cố định **trước** khi soạn nhãn.

## 4. Gán nhãn

- Nhãn = mọi quy định trong 7 văn bản của corpus cần để trả lời **đầy đủ và đúng đúng phạm vi câu hỏi**; được phép nằm ở văn bản khác văn bản của quy định gốc. Quy định ngoài corpus không được gán.
- Với điểm, câu dẫn của khoản tự động thuộc bằng chứng (như v3).
- **Gán nhãn mù (15 câu)**: V4-006, V4-011, V4-013, V4-016, V4-017, V4-018, V4-019, V4-020, V4-039, V4-042, V4-044, V4-045, V4-052, V4-059, V4-060 (chọn bằng SHA-256 của `v4-blind|<mã>`, 8 câu `xu_phat` + 7 câu `khac`). Người dùng tự gán nhãn cho các câu này **trước khi xem nhãn nháp**; báo cáo mức đồng thuận (theo node, và theo câu: trùng khớp hoàn toàn). Nhãn cuối cùng do người dùng quyết định sau khi đối chiếu.
- Mọi nhãn cuối cùng do người dùng duyệt. Không ai xem kết quả của hệ thống trên v4 trước khi chốt nhãn.
- Loại câu (R/F/S, cùng/khác văn bản) được **gán sau** khi chốt nhãn, chỉ để mô tả.

### Sửa đổi 10/12/2026 (sau khi so sánh 15 câu mù, trước khi chạy hệ thống)

Quy tắc phạm vi nhãn cho tầng `xu_phat`, áp dụng thống nhất cho 60 câu:

- **Tính**: quy định hành vi + mức phạt; hình thức xử phạt bổ sung; trừ điểm; biện pháp khắc phục hậu quả (kể cả "buộc chấm dứt…" ở NĐ 168 Điều 47 khoản 5); **tạm giữ phương tiện** (NĐ 168 Điều 48); quy tắc chọn quy định áp dụng khi trùng đối tượng (NĐ 168 Điều 47 khoản 3) **chỉ khi** tình huống nêu rõ người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải.
- **Không tính**: quy định nêu nghĩa vụ ở văn bản khác (căn cứ của hành vi), tình tiết không có trong câu hỏi (gây tai nạn, tái phạm…), biện pháp khắc phục khi câu hỏi chỉ hỏi "hình thức xử phạt".

Mức đồng thuận gán nhãn mù (trước khi đối chiếu, theo nhãn): `blind_agreement.json`.

### Sửa đổi 10/12/2026 (lần 2, sau khi người dùng duyệt 6 câu có cảnh báo, trước khi chạy hệ thống)

Quy tắc bổ sung, áp dụng thống nhất cho 60 câu (chi tiết và nguồn đối chiếu: `review.md`):

1. Câu hỏi xử lý vi phạm: tính cả thủ tục riêng **trực tiếp quyết định kết quả** của tình huống (ví dụ NĐ 168 Điều 48 khoản 3 điểm a, b khi không xuất trình được giấy tờ). Không tính thủ tục chung hoặc nhánh giả định không có trong câu hỏi.
2. Quy định chỉ dẫn chiếu mà nội dung đích cần để trả lời đủ: tính cả node nguồn và các node đích cần thiết (V4-029, V4-035, V4-046). Nếu câu hỏi chỉ hỏi "theo quy định nào" thì node nguồn là đủ (V4-054).
3. Tạm giữ theo danh sách (Điều 48 khoản 1): chỉ tính khi danh sách nêu **đúng** điểm/khoản xử phạt áp dụng (V4-029: không tính).
4. Nhãn theo ID điều khoản trong corpus. Văn bản sửa đổi ngoài corpus (NĐ 238/2026, TT 105/2026, …) không làm đổi nhãn.
5. Ghi nhận mức trùng từ với mọi node nhãn (kể cả node đích) nhưng không sửa câu hỏi đã cố định.

### Chốt nhãn 10/12/2026

Người dùng đã duyệt đủ 60 câu (`review.md`): 121/121 node được giữ, không thêm hoặc bỏ node nào ngoài các quyết định ở sửa đổi lần 2. `gold.json` và `reference_questions_v4.json` có `label_status = reviewed_by_user_2026-12-10`. Nhãn là đáp án theo **corpus** (snapshot văn bản đang dùng). Các câu mà đáp án theo pháp luật hiện hành khác corpus (V4-012, 023, 038, 042, 055, 058) được ghi trong `review.md` và chỉ dùng để mô tả hạn chế, không dùng để chấm điểm. Từ thời điểm này không sửa nhãn nữa.

### Chạy và chọn bộ test cuối cùng (10/12/2026, sau khi có kết quả)

- Đã chạy một lần trên commit `0d86af3` (`comparison_v4.json`). Lần chạy đầu lỗi trước khi ghi kết quả: script tìm báo cáo dev qua tên tệp đầu ra. Không có kết quả nào được xem ở lần đó.
- Người dùng chọn **bộ gộp test v3 + v4 (122 câu)** làm bộ test cuối cùng của luận văn. Quyết định này đưa ra **sau khi** đã thấy kết quả v4, và bộ gộp cho hiệu số StrucKG − Legal KG lớn hơn v4 riêng (+0.119 so với +0.059). Vì vậy báo cáo luôn trình bày kèm hai thành phần và các tầng (`docs/thesis_results/bo_test_gop_122/bao_cao.md`, nay ở `docs/thesis_results/ban_goc_20261210/bo_test_gop_122/`).
- Tầng của bộ gộp dùng một quy tắc thống nhất theo tiêu đề điều (63 câu xử phạt / 59 câu khác). Báo cáo v4 riêng (`report_v4.json`) vẫn dùng tầng đã đăng ký trước (30/30).

## 5. Hệ thống và chạy

Chạy **một lần** sau khi chốt nhãn, bằng `scripts/evaluation/compare_strucchunk_legal_kg.py` không sửa đổi:

- Naive `legal_kg|naive100w|dense|base`; StrucChunk `strucchunk|article|hybrid|plain`; Legal KG `legal_kg|point|dense|combined` (cấu hình đã chọn trên dev v3); StrucKG `struckg|point|full`.
- Mọi biến thể ablation hiện có của StrucKG (`ABLATIONS` trong `scripts/struckg/method.py`).
- Biến thể mới (nếu có) chỉ được thêm khi đã commit **trước khi chốt nhãn**, và được báo cáo là biến thể đề xuất sau test v3. Tại thời điểm lập văn bản này: không có.

## 6. Thước đo và báo cáo

- Chính: coverage@1000w. Phụ: complete@1000w, coverage@500w/2000w.
- Khoảng tin cậy bootstrap 2000 lần (cài đặt sẵn của script), hiệu số ghép cặp StrucKG − từng baseline.
- Báo cáo: v4 riêng, gộp v3 test + v4, và theo tầng (`xu_phat` / `khac`). Báo cáo đầy đủ bất kể kết quả.
