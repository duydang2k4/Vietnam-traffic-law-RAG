# Kết quả thực nghiệm trên bộ test 200 câu (văn bản ngày 17/12/2026)

*Cập nhật 18/12/2026.*

- Bộ câu hỏi: `data/evaluation/reference_questions_test_200.json`, gồm 122 câu của bộ test cũ và 78 câu mới (V5-).
- Kết quả từng câu: `data/evaluation/ket_qua/comparison_200.json`. Đây là lần chạy test duy nhất, từ commit đóng băng `8e08608`.
- Tập dev 40 câu và kết quả dev: `data/evaluation/reference_questions_dev_40.json`, `data/evaluation/ket_qua/comparison_dev_40.json`.
- Kế hoạch được đăng ký trước: `data/evaluation/scenario_v5/preregistration.md`. Văn bản này gồm cách lấy mẫu, quy tắc nhãn, các ứng viên tinh chỉnh, quy tắc chọn (Sửa đổi 1), các nhóm báo cáo và hạn chế đã biết.
- Bảng và hình: `python -m scripts.evaluation.scenario_v5.report_200`. Lệnh này chỉ đọc kết quả đã lưu, không chạy lại truy hồi.
- Báo cáo riêng cho 122 câu: `docs/thesis_results/bo_test_122/bao_cao.md`.

## 1. Bộ câu hỏi và quy trình

**78 câu mới** được thêm vào bộ test 122 câu để:

- phủ 6 văn bản chưa có câu hỏi nào: VBHN 58 (NĐ 158), VBHN 65 (NĐ 165), TT 108/2026, VBHN 41 (TT 79), VBHN 27 (TT 14), VBHN 26 (TT 12);
- thu hẹp khoảng tin cậy;
- có một phần test **chưa ai xem kết quả hệ thống** trước khi chốt nhãn.

Vì vậy, **78 câu mới là kết quả chính để kiểm chứng**. Kết quả trên 122 câu là hậu kiểm: các câu này đã được xem kết quả nhiều lần trên kho gốc.

**Quy trình**, theo thứ tự (chi tiết ở `data/evaluation/scenario_v5/README.md`):

1. **Lấy mẫu quy định gốc** ngẫu nhiên theo tầng (seed `v5-2026-12-18`), không đọc dẫn chiếu hay đồ thị. Gồm 30 câu `xu_phat` (đơn vị hành vi trong điều "Xử phạt…" của NĐ 168) và 48 câu `khac`, trong đó mỗi văn bản mới có 5 câu.
2. **Soạn câu hỏi** trước khi gán nhãn. Câu hỏi không nêu số hiệu và không chép quá 7 từ liên tiếp của quy định gốc.
3. **Gán nhãn** theo quy tắc của bộ 122 câu. Câu hỏi và nhãn nháp được chuẩn bị với sự hỗ trợ của công cụ AI; tác giả gán nhãn mù 15 câu trước, rồi duyệt cả 88 câu (78 test, 10 dev) và quyết định nhãn cuối ngày 18/12/2026.
4. **Tinh chỉnh chỉ trên dev 40 câu** (30 câu dev cũ và 10 câu mới), theo quy tắc chọn đã ghi trước khi chạy.
5. **Đóng băng mã, chạy test 200 câu một lần.**

**Độ đồng thuận gán nhãn mù** (15 câu test, `scenario_v5/blind_agreement.json`):

- 12/15 câu khớp hoàn toàn với nhãn nháp.
- Tính theo quy định: độ chính xác 1.00 (26/26), độ phủ 0.90 (26/29). Nếu tính cả hai nhãn tác giả ghi là phân vân, độ phủ là 0.97.
- Ba quy định thiếu đều là nhãn hệ quả: tạm giữ phương tiện theo khoản 1 Điều 48 (V5-002, V5-007) và buộc dỡ hàng theo điểm c khoản 5 Điều 47 (V5-020). Khi duyệt, tác giả giữ cả ba theo quy tắc nhãn của bộ 122 câu.

**Sửa nhãn và câu hỏi khi duyệt**, tất cả trước mọi lần chạy hệ thống trên câu mới:

- V5-018: thêm điểm c khoản 7 và điểm c khoản 16 Điều 6, vì dừng xe sai nơi trên cao tốc là hành vi thứ hai.
- V5-043: bỏ khoản 2 Điều 26 TT 108 (hồ sơ lưu trữ).
- D5-002 (dev): đổi nhãn sang điểm d khoản 6 và điểm a khoản 13 Điều 7, và sửa lời câu hỏi.
- V5-008, V5-015, V5-022, V5-034: chỉ sửa lời câu hỏi.

**Thành phần bộ 200 câu:** 93 câu `xu_phat` (63 cũ, 30 mới) và 107 câu `khac` (59 cũ, 48 mới). Thước đo, bootstrap và bốn hệ thống giống báo cáo 122 câu: coverage@1000w là thước đo chính; bootstrap ghép cặp 2000 lần, seed 20261207.

## 2. Tinh chỉnh trên dev 40 câu

Ba ứng viên đã đăng ký được thử, mỗi ứng viên đổi đúng một yếu tố so với `struckg|point|full`. Quy tắc chọn, ghi trước khi chạy: một ứng viên chỉ được chọn khi hiệu số coverage@1000w ≥ +0.010 **và** cận dưới KTC 95% > 0.

| Ứng viên | dev cov@1000w | Δ so với `full` (0.943) | KTC 95% |
|---|---:|---:|---|
| Bỏ mở rộng xuôi (`no_forward`) | 0.927 | −0.016 | [−0.043; 0.000] |
| Không đi cạnh ngược nhãn `other` | 0.943 | 0.000 | [0.000; 0.000] |
| Mở rộng mẫu câu hỏi thẩm quyền | 0.943 | 0.000 | [0.000; 0.000] |

Không ứng viên nào đạt, nên **cấu hình đóng băng vẫn là `struckg|point|full`**. Đây cũng là cấu hình đã chọn trên dev v3 của kho gốc. Ý tưởng bỏ cạnh `other` có một phần đến từ thống kê nhãn của bộ 122 câu (0/59 câu `khac` cần dẫn chiếu ngược). Cả ba ứng viên vẫn được chạy và báo cáo như biến thể ablation.

## 3. Kết quả chính: 78 câu mới (Hình 7, Bảng 5, 6)

![Hình 7](hinh_7_theo_nhom.png)

**Hình 7** là hiệu số ghép cặp StrucKG − Legal KG (baseline mạnh nhất) trên mọi nhóm đã đăng ký. Chấm đặc là 78 câu mới.

| Hệ thống | cov@1000w | complete@1000w | Số câu đủ |
|---|---:|---:|---:|
| Naive 100 từ | 0.679 | 0.551 | 43 |
| StrucChunk | 0.684 | 0.603 | 47 |
| Legal KG | 0.836 | 0.769 | 60 |
| **StrucKG** | **0.911** [0.846; 0.964] | **0.897** [0.821; 0.962] | **70** |

| StrucKG − … (78 câu mới) | Δ cov@1000w | Δ complete@1000w |
|---|---|---|
| Naive 100 từ | **+0.232** [0.140; 0.321] | +0.346 [0.231; 0.462] |
| StrucChunk | **+0.227** [0.134; 0.317] | +0.295 [0.192; 0.397] |
| Legal KG | **+0.075** [0.018; 0.138] | +0.128 [0.051; 0.218] |

**Ý nghĩa:**

- **Trên 78 câu mới, StrucKG tốt hơn cả ba baseline có ý nghĩa thống kê, ở cả hai thước đo.** Kết luận chính của bộ 122 câu được xác nhận trên các câu chưa ai xem kết quả trước khi chốt nhãn.
- **Mức hơn Legal KG nhỏ hơn trên bộ 122 câu:** +0.075 so với +0.148 về coverage, +0.128 so với +0.230 về complete. Chênh lệch này có hai nguyên nhân:
  - Tỉ lệ câu xử phạt thấp hơn: 30/78 (38%) so với 63/122 (52%).
  - Câu xử phạt mới cần ít quy định hệ quả hơn: 17/30 câu có hơn một nhãn (trung bình 1.77 nhãn mỗi câu), so với 51/63 câu ở bộ 122 (2.11 nhãn mỗi câu). Câu xử phạt mới được lấy ngẫu nhiên trong mọi đơn vị hành vi; nhiều hành vi không kèm trừ điểm, hình thức bổ sung hay biện pháp khắc phục nào.
  - Mức hơn Legal KG trên bộ 122 câu vì vậy cao hơn mức điển hình trên toàn bộ quy định xử phạt. Báo cáo 122 câu đã nêu hạn chế này: một đợt câu hỏi của bộ đó được chọn từ ứng viên có dẫn chiếu.

## 4. Theo tầng và theo văn bản mới (Bảng 5, 6)

| Nhóm | n | Legal KG cov / complete | StrucKG cov / complete | StrucKG − Legal KG, cov |
|---|---:|---:|---:|---|
| 78 câu mới · xử phạt | 30 | 0.672 / 0.500 | **0.835 / 0.800** | **+0.163** [0.030; 0.289] |
| 78 câu mới · quy định khác | 48 | 0.938 / 0.938 | 0.958 / 0.958 | +0.021 [0.000; 0.062] |
| 6 văn bản mới | 30 | 0.967 / 0.967 | 0.967 / 0.967 | 0.000 |
| 200 câu · xử phạt | 93 | 0.640 / 0.430 | **0.859 / 0.817** | **+0.219** [0.152; 0.288] |
| 200 câu · quy định khác | 107 | 0.910 / 0.869 | 0.943 / 0.888 | +0.033 [−0.009; 0.079] |

**Ý nghĩa:**

- **Câu xử phạt mới:**
  - StrucKG có đủ bằng chứng cho 24/30 câu, Legal KG cho 15/30.
  - Tính theo từng câu, StrucKG hơn Legal KG ở 10 câu, kém 2, bằng 18.
  - Trên 93 câu xử phạt của bộ 200, StrucKG có đủ bằng chứng cho 82% số câu, gần gấp đôi Legal KG (43%).
- **Câu quy định khác:**
  - StrucKG và Legal KG gần như ngang nhau, giống bộ 122 câu. Trên 48 câu mới, 47 câu bằng nhau và StrucKG hơn 1 câu.
  - StrucKG vẫn hơn Naive và StrucChunk có ý nghĩa: +0.16 đến +0.17 trên 48 câu mới.
- **Sáu văn bản mới** (30 câu, đều thuộc tầng `khac`):
  - StrucKG và Legal KG cho kết quả giống hệt nhau: 29/30 câu đủ bằng chứng.
  - Cả hai hơn Naive (+0.139) và StrucChunk (+0.157) có ý nghĩa.
  - Phần truy hồi cấp điểm chung của hai phương pháp hoạt động tốt trên các văn bản chưa dùng khi phát triển phương pháp. Mở rộng dẫn chiếu ngược không thêm được gì ở đây, vì các câu này không cần quy định hệ quả.

## 5. Toàn bộ 200 câu (Hình 1–4, Bảng 1–3)

![Hình 1](hinh_1_ket_qua_chinh.png)

| Hệ thống | cov@500w | cov@1000w | KTC 95% | cov@2000w | complete@1000w | KTC 95% | Số câu đủ |
|---|---:|---:|---|---:|---:|---|---:|
| Naive 100 từ | 0.555 | 0.684 | [0.632; 0.734] | 0.753 | 0.500 | [0.430; 0.565] | 100 |
| StrucChunk | 0.504 | 0.688 | [0.637; 0.741] | 0.793 | 0.550 | [0.485; 0.615] | 110 |
| Legal KG | 0.740 | 0.784 | [0.740; 0.830] | 0.822 | 0.665 | [0.600; 0.730] | 133 |
| **StrucKG** | **0.819** | **0.904** | [0.866; 0.938] | **0.943** | **0.855** | [0.805; 0.900] | **171** |

![Hình 2](hinh_2_theo_ngan_sach.png)

![Hình 3](hinh_3_theo_tang.png)

![Hình 4](hinh_4_hieu_so.png)

| StrucKG − … (200 câu) | Δ cov@1000w | Δ complete@1000w |
|---|---|---|
| Naive 100 từ | +0.220 [0.169; 0.275] | +0.355 [0.285; 0.430] |
| StrucChunk | +0.216 [0.164; 0.268] | +0.305 [0.240; 0.370] |
| Legal KG | +0.120 [0.080; 0.162] | +0.190 [0.125; 0.255] |

**Ý nghĩa:**

- StrucKG dẫn đầu ở cả ba mức ngân sách.
- Ở 500 từ, StrucKG (0.819) đã cao hơn mọi baseline ở 1000 từ. Mức này cũng gần bằng Legal KG ở 2000 từ (0.822).
- Mọi kết luận trên 200 câu trùng với bộ 122 câu, chỉ khác về độ lớn (mục 3).

## 6. Ablation StrucKG (Hình 5, Bảng 4, 7)

![Hình 5](hinh_5_ablation.png)

| Biến thể | dev 40 | Δ test 200 | KTC 95% | Δ 78 câu xử phạt mới | KTC 95% |
|---|---:|---:|---|---:|---|
| Bỏ mở rộng ngược | −0.210 | **−0.095** | [−0.126; −0.063] | **−0.122** | [−0.205; −0.050] |
| Không lọc nhãn cạnh | −0.028 | −0.003 | [−0.019; 0.013] | −0.026 | [−0.078; 0.000] |
| Bỏ bước 2 | 0.000 | +0.001 | [0.000; 0.004] | 0.000 | [0.000; 0.000] |
| Bỏ mở rộng xuôi | −0.016 | +0.003 | [−0.013; 0.022] | +0.009 | [−0.057; 0.100] |
| Thêm mở rộng cha | −0.045 | **−0.024** | [−0.048; −0.002] | −0.007 | [−0.082; 0.083] |
| Chỉ dense (bỏ BM25) | −0.013 | −0.007 | [−0.034; 0.020] | −0.067 | [−0.209; 0.070] |
| Nhúng không breadcrumb | −0.030 | −0.002 | [−0.018; 0.014] | +0.013 | [−0.087; 0.113] |
| Không đi cạnh ngược `other` | 0.000 | −0.003 | [−0.015; 0.011] | −0.017 | [−0.050; 0.000] |
| Mở rộng mẫu câu hỏi thẩm quyền | 0.000 | 0.000 | [0.000; 0.000] | 0.000 | [0.000; 0.000] |

**Ý nghĩa:**

- **Mở rộng dẫn chiếu ngược là thành phần cốt lõi**, trên cả dev, 200 câu và câu xử phạt mới.
  - Trên toàn bộ 78 câu mới, bỏ nó chỉ làm giảm −0.041 [−0.085; 0.006], và KTC chứa 0. Lý do là 48/78 câu thuộc tầng `khac`, nơi thành phần này hầu như không có tác dụng.
  - Phải nêu sự khác biệt này với bộ 122 câu (−0.129): hiệu ứng tập trung ở câu xử phạt và nhỏ hơn khi câu xử phạt cần ít quy định hệ quả.
- **Mở rộng tới quy định cha gây hại** trên 200 câu (−0.024, KTC không chứa 0). Kết quả này lặp lại kết quả trên 122 câu.
- **Các thành phần còn lại không có tác dụng đo được**, kể cả hai ứng viên mới: mở rộng xuôi, lọc nhãn cạnh, bước 2, BM25, breadcrumb khi nhúng, bỏ cạnh `other`, và mở rộng mẫu thẩm quyền.
  - Mẫu thẩm quyền mở rộng không đổi kết quả của câu nào trên cả dev và test.
  - Bỏ cạnh `other` có lợi ở 3 câu (V5-041, SC-060, SC-061) nhưng thiệt ở 5 câu (V5-022, V5-034, V5-076, SC-069, V4-046), nên tổng gần 0.

## 7. Phân tích từng câu trên 78 câu mới (Hình 6)

![Hình 6](hinh_6_tung_cau.png)

Có 8/78 câu StrucKG không phủ hết bằng chứng ở 1000 từ:

- **Cả bốn hệ thống đều trượt (coverage = 0):**
  - V5-078 (TT 65, đăng ký kiểm tra lại kiến thức khi bị trừ hết điểm).
  - V5-041 (TT 108, nhiệm vụ của Phòng Cảnh sát giao thông khi cấp giấy phép lái xe quốc tế). Ở câu này, StrucKG có quy định nhãn ở 2000 từ. Biến thể bỏ mở rộng ngược, hoặc chỉ bỏ cạnh `other`, đạt 1.0 ở 1000 từ: các phần mở rộng `other` của những đơn vị xếp trên đã chiếm hết ngân sách. Đây là ví dụ cụ thể cho cái giá của cạnh `other`.
- **Lỗi ở bước truy hồi ban đầu, không ở bước mở rộng:**
  - V5-002 (lái ô tô chưa từng có giấy phép lái xe): StrucKG, Legal KG và StrucChunk đều đạt 0; Naive đạt 0.5.
  - V5-011 (chủ xe cho mượn xe có biển số dán đề can): StrucKG và Legal KG đạt 0.
  - V5-009 (xe biển số nước ngoài đi ngoài phạm vi được phép): StrucKG đạt 0, ba baseline đều đạt 1.0. Biến thể chỉ dense cũng đạt 1.0, nên ở câu này phần BM25 của truy hồi lai đã kéo sai quy định lên đầu, giống SC-075 trên bộ 122 câu.
- **Phủ một phần:** V5-020 (0.22), V5-021 (0.33), V5-018 (0.50). Đây đều là câu có 3–4 nhãn. Ở V5-018, biến thể chỉ dense đạt 1.0.

Ngược lại, có 11 câu mới StrucKG đủ bằng chứng còn Legal KG thì không: 10 câu xử phạt (V5-001, -003, -006, -007, -010, -012, -013, -015, -022, -024) và một câu quy định khác (V5-070). Mỗi câu xử phạt trong số này cần thêm, ngoài quy định hành vi, ít nhất một quy định trừ điểm, tạm giữ phương tiện, biện pháp khắc phục hoặc hình thức bổ sung, hoặc quy định về hiệu lực (V5-022).

## 8. Kết luận

1. **Kết quả chính để kiểm chứng (78 câu mới):** StrucKG đạt coverage@1000w 0.911 và complete@1000w 0.897. Mức hơn Legal KG là +0.075 [0.018; 0.138] và +0.128 [0.051; 0.218], đều có ý nghĩa thống kê. StrucKG cũng hơn Naive và StrucChunk khoảng +0.23.
2. **Trên 200 câu:** StrucKG đạt 0.904 và 0.855, hơn Legal KG +0.120 [0.080; 0.162] và +0.190 [0.125; 0.255].
3. **Mức cải thiện đến từ mở rộng dẫn chiếu ngược ở câu xử phạt.**
   - Ở tầng quy định khác và trên 6 văn bản mới, StrucKG ngang Legal KG.
   - Mức hơn trên câu mới chỉ bằng khoảng một nửa trên bộ 122 câu, vì câu xử phạt lấy ngẫu nhiên cần ít quy định hệ quả hơn.
4. **Không ứng viên tinh chỉnh nào tốt hơn cấu hình đã chọn** trên dev 40. Các thành phần phụ của StrucKG không có tác dụng đo được; mở rộng tới quy định cha gây hại.

## 9. Hạn chế

- **Nhãn:**
  - Câu hỏi và nhãn nháp được chuẩn bị với sự hỗ trợ của công cụ AI; tác giả duyệt và quyết định nhãn cuối.
  - Phiếu mù chỉ gồm 15/78 câu, và chỉ một người gán nhãn.
- **Văn bản và phạm vi chấm:**
  - Nhãn chỉ nằm trong văn bản của câu hỏi; không có cạnh giữa các văn bản. Câu cần quy định ở văn bản khác hoặc ở phụ lục đã bị thay khi lấy mẫu (V5-057).
  - NĐ 151/2024 và NĐ 168/2024 là bản tác giả tự hợp nhất.
- **Cạnh dẫn chiếu:**
  - Đích dẫn chiếu là cả một điều thì bị bỏ qua.
  - Khoản 3 Điều 47 NĐ 168 (chủ xe đồng thời là người lái) mang nhãn `procedure`, nên không bao giờ được đi theo.
  - Luật nhãn cạnh được xây theo văn phong NĐ 168.
- **Dữ liệu và quy trình:**
  - 30 câu `xu_phat` mới có KTC rộng (ví dụ StrucKG − Legal KG: [0.030; 0.289]).
  - Bộ 122 câu là hậu kiểm. Lần chạy lại ngày 18/12/2026 sau hai lỗi đã sửa chỉ đổi một câu (V4-044); xem báo cáo 122 câu.
- **Thước đo chỉ đánh giá bước truy hồi;** câu trả lời do mô hình ngôn ngữ sinh ra chưa được đánh giá.

## Tệp

| Tệp | Nội dung |
|---|---|
| `hinh_1` … `hinh_6` | Như bộ 122 câu, tính trên 200 câu; hình 5 kèm dev 40 |
| `hinh_7_theo_nhom` | Hiệu số StrucKG − Legal KG theo nhóm đã đăng ký |
| `bang_1` … `bang_4` | Kết quả chính, theo tầng, hiệu số ghép cặp, ablation (200 câu, dev 40) |
| `bang_5_theo_nhom.csv` | Bốn hệ thống trên mọi nhóm đã đăng ký |
| `bang_6_hieu_so_theo_nhom.csv` | Hiệu số StrucKG − từng baseline theo nhóm, kèm P(Δ ≤ 0) |
| `bang_7_ablation_78.csv` | Ablation trên 78 câu mới và 30 câu xử phạt mới |
| `bang_8_bo_loc_theo_ngan_sach.csv` | Bỏ bộ lọc nhãn cạnh ở 500, 1000 và 2000 từ (200 câu); phân tích thêm, không đăng ký trước |
