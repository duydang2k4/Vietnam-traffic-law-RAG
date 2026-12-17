# Kết quả thực nghiệm trên bộ test (122 câu)

*Cập nhật 11/12/2026.*

- Bộ câu hỏi: `data/evaluation/reference_questions_test_122.json`, tạo bằng `python -m scripts.evaluation.scenario_v4.build_test_set`.
- Hình và bảng: `python -m scripts.evaluation.scenario_v4.make_figures`. Script chỉ đọc kết quả từng câu đã ghi, không chạy lại truy hồi.

## 1. Bộ test và cách đánh giá

**Bộ test** gồm 122 câu hỏi tình huống về pháp luật giao thông đường bộ, trên 7 văn bản của corpus.
- Mỗi câu có một tập **quy định nhãn**: mọi quy định cần để trả lời đầy đủ, đúng phạm vi câu hỏi.
- Nhãn được người dùng duyệt từng câu.
- Câu hỏi không nêu số hiệu điều, khoản, điểm, và không chép quá 7–8 từ liên tiếp từ văn bản.

Bộ test được chia thành **hai tầng**:
- **Câu từ điều xử phạt** (63 câu): quy định gốc nằm trong một điều NĐ 168 có tiêu đề "Xử phạt…". Đây là câu hỏi dạng "bị xử lý thế nào". Câu trả lời đầy đủ cần mức phạt cùng các hình thức bổ sung, trừ điểm, biện pháp khắc phục, tạm giữ phương tiện, và các quy định này thường nằm ở khoản hoặc điều khác.
- **Câu từ quy định khác** (59 câu): thủ tục, thẩm quyền, điều kiện, quy tắc giao thông…

**Bốn hệ thống** được so sánh ở cùng ngân sách ngữ cảnh. Cấu hình của Legal KG và StrucKG được chọn trên tập dev (30 câu, tách riêng khỏi bộ test) và giữ nguyên khi chạy test.

| Hệ thống | Cấu hình |
|---|---|
| Naive 100 từ | `legal_kg\|naive100w\|dense\|base` |
| StrucChunk | `strucchunk\|article\|hybrid\|plain` |
| Legal KG | `legal_kg\|point\|dense\|combined` |
| StrucKG (đề xuất) | `struckg\|point\|full` |

**Thước đo:**
- **coverage@1000w** (chính): tỉ lệ số từ của các quy định nhãn có mặt trong 1000 từ ngữ cảnh đầu tiên, lấy trung bình theo câu.
- **complete@1000w**: tỉ lệ câu có đủ mọi quy định nhãn.
- **Khoảng tin cậy 95%** (KTC): bootstrap 2000 lần, seed 20261207.
- **Hiệu số**: luôn là StrucKG − baseline, bootstrap ghép cặp trên cùng câu hỏi. KTC không chứa 0 nghĩa là khác biệt có ý nghĩa ở mức 5%.

## 2. Kết quả chính (Hình 1, Bảng 1)

![Hình 1](hinh_1_ket_qua_chinh.png)

**Hình 1** so sánh bốn hệ thống trên toàn bộ 122 câu. Mỗi cột là trung bình trên câu hỏi, thanh lỗi là KTC 95%. Ô trái là độ phủ bằng chứng, ô phải là tỉ lệ câu có đủ mọi quy định cần tìm.

| Hệ thống | cov@500w | cov@1000w | KTC 95% | cov@2000w | complete@1000w | KTC 95% |
|---|---:|---:|---|---:|---:|---|
| Naive 100 từ | 0.584 | 0.711 | [0.650; 0.771] | 0.765 | 0.500 | [0.410; 0.590] |
| StrucChunk | 0.483 | 0.722 | [0.656; 0.786] | 0.838 | 0.541 | [0.451; 0.631] |
| Legal KG | 0.708 | 0.783 | [0.726; 0.837] | 0.843 | 0.623 | [0.541; 0.713] |
| **StrucKG** | **0.826** | **0.901** | [0.852; 0.943] | **0.945** | **0.820** | [0.746; 0.885] |

**Ý nghĩa:**
- Với 1000 từ ngữ cảnh, StrucKG đưa được khoảng 90% bằng chứng cần thiết vào ngữ cảnh. Baseline mạnh nhất, Legal KG, đạt 78%.
- Chênh lệch rõ nhất ở complete@1000w: StrucKG có đủ bằng chứng cho 82% số câu, Legal KG cho 62%. Đây là thước đo sát với nhu cầu thực tế, vì một câu trả lời pháp lý thiếu một quy định (ví dụ thiếu trừ điểm hay biện pháp khắc phục) là câu trả lời sai.
- KTC của StrucKG không chồng lên KTC của bất kỳ baseline nào ở cả hai thước đo.

## 3. Độ phủ theo ngân sách ngữ cảnh (Hình 2)

![Hình 2](hinh_2_theo_ngan_sach.png)

**Hình 2** cho thấy độ phủ thay đổi khi tăng ngân sách từ 500 lên 1000 và 2000 từ (trục hoành theo thang log).

**Ý nghĩa:**
- **StrucKG dẫn đầu ở mọi mức ngân sách.** Ở 500 từ, StrucKG (0.826) đã cao hơn mọi baseline ở 1000 từ (Legal KG 0.783), và gần bằng Legal KG ở 2000 từ (0.843). Nói cách khác, với khoảng một phần tư ngân sách, StrucKG đạt độ phủ gần bằng baseline tốt nhất.
- **StrucChunk tăng mạnh nhất theo ngân sách** (0.483 → 0.838). Đơn vị của nó là cả điều luật, trung bình khoảng 370 từ, nên ở ngân sách nhỏ chỉ chứa được một hai đơn vị. Đến 2000 từ, nó bắt kịp Legal KG.
- **Naive tăng chậm nhất.** Cắt cứng 100 từ làm vỡ câu dẫn của khoản và tách điểm khỏi khoản, nên có thêm ngân sách cũng ít cải thiện.
- Thứ hạng các hệ thống ở 500 và 2000 từ giống ở 1000 từ, trừ StrucChunk: nó đứng cuối ở 500 từ và ngang Legal KG ở 2000 từ. Kết luận chính không phụ thuộc vào việc chọn mốc 1000 từ.

## 4. Kết quả theo tầng câu hỏi (Hình 3, Bảng 2)

![Hình 3](hinh_3_theo_tang.png)

**Hình 3** chia bộ test thành hai tầng. Thanh lỗi là KTC 95%.

| Hệ thống | Điều xử phạt (63): cov / complete | Quy định khác (59): cov / complete |
|---|---:|---:|
| Naive 100 từ | 0.523 / 0.238 | 0.913 / 0.780 |
| StrucChunk | 0.618 / 0.381 | 0.834 / 0.712 |
| Legal KG | 0.647 / 0.413 | 0.927 / **0.848** |
| StrucKG | **0.864 / 0.809** | **0.941** / 0.831 |

**Ý nghĩa:**
- **Câu xử phạt là nơi các baseline thất bại.** Các quy định hậu quả (hình thức bổ sung, trừ điểm, khắc phục, tạm giữ; NĐ 168 Điều 47, 48) *dẫn chiếu ngược* về hành vi: chúng nhắc tới hành vi, còn quy định hành vi không nhắc tới chúng. Truy hồi theo độ giống ngữ nghĩa và mở rộng dẫn chiếu xuôi (Legal KG) không lấy được loại quy định này. Vì vậy, ở tầng này baseline chỉ có đủ bằng chứng cho 24–41% số câu.
- **StrucKG có đủ bằng chứng cho 81% câu xử phạt,** gấp đôi Legal KG, nhờ đi ngược các cạnh dẫn chiếu có nhãn hậu quả.
- **Ở tầng quy định khác, các hệ thống gần ngang nhau** (cov 0.91–0.94; riêng StrucChunk thấp hơn). Legal KG còn nhỉnh hơn StrucKG một chút về complete@1000w (0.848 so với 0.831). Đóng góp của StrucKG tập trung đúng ở loại câu mà thiết kế nhắm tới; StrucKG không giỏi hơn ở mọi loại câu.

## 5. Hiệu số ghép cặp (Hình 4, Bảng 3)

![Hình 4](hinh_4_hieu_so.png)

**Hình 4** là biểu đồ rừng (forest plot) của hiệu số coverage@1000w giữa StrucKG và từng baseline. Mỗi đoạn ngang là KTC 95%. Chấm đặc là cả bộ test, chấm rỗng là từng tầng. Đoạn ngang nằm hoàn toàn bên phải đường 0 nghĩa là StrucKG tốt hơn có ý nghĩa thống kê.

| So sánh | Cả bộ test (122) | Điều xử phạt (63) | Quy định khác (59) |
|---|---|---|---|
| StrucKG − Naive | **+0.190** [0.131; 0.256] | +0.342 [0.249; 0.432] | +0.028 [−0.021; 0.082] |
| StrucKG − StrucChunk | **+0.179** [0.121; 0.240] | +0.246 [0.157; 0.332] | +0.108 [0.034; 0.188] |
| StrucKG − Legal KG | **+0.119** [0.072; 0.170] | +0.217 [0.140; 0.294] | +0.014 [−0.035; 0.065] |

Về complete@1000w, StrucKG − Legal KG là +0.197 [0.115; 0.279] trên cả bộ test (Bảng 3).

**Ý nghĩa:**
- **Trên cả bộ test,** StrucKG tốt hơn cả ba baseline có ý nghĩa thống kê, ở cả hai thước đo.
- **Ở tầng xử phạt,** mức hơn lớn (+0.22 đến +0.34) và KTC cách xa 0.
- **Ở tầng quy định khác,** StrucKG không khác Naive và Legal KG (KTC chứa 0), nhưng vẫn tốt hơn StrucChunk (+0.108). Truy hồi cấp điểm phù hợp hơn đơn vị cả điều khi ngân sách có hạn.

## 6. Ablation StrucKG (Hình 5, Bảng 4)

![Hình 5](hinh_5_ablation.png)

**Hình 5** cho biết mỗi thành phần của StrucKG đóng góp bao nhiêu.
- Mỗi dòng là một biến thể bỏ (hoặc thêm) một thành phần.
- Trục hoành là chênh lệch coverage@1000w so với cấu hình đầy đủ; giá trị âm nghĩa là thành phần đó có ích.
- Chấm xanh kèm KTC là bộ test. Ô vuông xám là tập dev, tập đã dùng để chọn cấu hình.

| Biến thể | dev cov@1000w | test cov@1000w | test complete@1000w | Δ test | KTC 95% |
|---|---:|---:|---:|---:|---|
| Cấu hình đầy đủ | 0.941 | 0.901 | 0.820 | | |
| Bỏ mở rộng ngược | 0.714 | 0.791 | 0.607 | −0.110 | [−0.153; −0.067] |
| Không lọc nhãn cạnh | 0.929 | 0.917 | 0.861 | +0.015 | [−0.001; 0.034] |
| Bỏ bước 2 | 0.941 | 0.901 | 0.820 | 0.000 | [0.000; 0.000] |
| Bỏ mở rộng xuôi | 0.955 | 0.920 | 0.836 | +0.019 | [0.006; 0.036] |
| Thêm mở rộng cha | 0.933 | 0.881 | 0.803 | −0.020 | [−0.047; 0.004] |
| Chỉ dense (bỏ BM25) | 0.924 | 0.908 | 0.836 | +0.006 | [−0.015; 0.029] |
| Nhúng không breadcrumb | 0.917 | 0.918 | 0.853 | +0.017 | [−0.006; 0.043] |

**Ý nghĩa:**
- **Mở rộng dẫn chiếu ngược là thành phần cốt lõi.** Bỏ nó làm giảm 0.110 coverage và 0.213 complete, với KTC cách xa 0. Đây là thành phần duy nhất có đóng góp dương rõ ràng, và nó giải thích phần lớn mức thắng ở tầng xử phạt (Hình 3).
- **Mở rộng xuôi gây hại nhẹ nhưng nhất quán:** bỏ nó làm tăng độ phủ ở cả dev và test (+0.019 trên test, có ý nghĩa). Nguyên nhân là khi truy hồi trúng sai quy định, các quy định mà nó dẫn chiếu tới chiếm mất ngân sách. Cấu hình chính vẫn giữ mở rộng xuôi vì đã được cố định trước khi chạy test. Phát hiện này được ghi thành hạn chế và hướng cải tiến, không dùng để đổi cấu hình sau khi đã thấy kết quả test.
- **Bước 2 (đi tiếp qua quy định "gây tai nạn") không có tác dụng** trên cả dev và test. Có thể bỏ để đơn giản hóa phương pháp.
- **Lọc nhãn cạnh, breadcrumb khi nhúng và kết hợp BM25** có tác dụng không ổn định: dấu của chênh lệch đổi giữa dev và test, và KTC trên test chứa 0. Không nên khẳng định chúng cải thiện kết quả.
- **Mở rộng tới quy định cha** có xu hướng gây hại, đúng như lý do không đưa nó vào cấu hình chính.

## 7. Phân tích từng câu (Hình 6)

![Hình 6](hinh_6_tung_cau.png)

**Hình 6** cho thấy kết quả trung bình được tạo thành thế nào. Mỗi cột là hiệu số coverage@1000w của một câu (StrucKG − Legal KG), xếp giảm dần. Cột xanh: StrucKG phủ nhiều hơn; cột cam: Legal KG phủ nhiều hơn. Mã câu ghi trên các cột có |Δ| ≥ 0.5.

**Ý nghĩa:**
- **Tầng xử phạt:** StrucKG hơn ở 29/63 câu, thua 3 câu, hòa 31 câu.
  - Mức thắng không đến từ vài câu ngoại lệ mà trải đều trên gần một nửa số câu.
  - Nhiều cột ở mức 0.5–0.67, tương ứng với việc lấy thêm được một hoặc hai quy định hậu quả (trừ điểm, khắc phục) mà Legal KG bỏ sót.
  - Câu thua nặng nhất là V4-044 (cá nhân kinh doanh vận tải tự lái xe quá niên hạn): StrucKG không lấy được nhãn nào, Legal KG lấy được 0.67. Bản nhúng không breadcrumb cũng lấy được 0.67, cho thấy lỗi nằm ở bước truy hồi ban đầu chứ không ở bước mở rộng.
- **Tầng quy định khác:** 49/59 câu hòa, thắng thua chia đều (5–5). Đây là bằng chứng trực tiếp rằng ngoài câu xử phạt, hai hệ thống tương đương.
- **Câu cả StrucKG lẫn Legal KG đều gần như trượt hoàn toàn** gần như không hiện trên hình vì hiệu số bằng hoặc gần 0:
  - V4-005 (tài xế quên bằng lái): cả bốn hệ thống đạt 0.
  - V4-017 và V4-041 (giấy đăng ký xe của chủ xe): StrucKG 0, Legal KG ≤ 0.05.
  
  Ở các câu này, không hệ thống nào tìm được quy định gốc ở bước truy hồi đầu tiên, nên bước mở rộng không có gì để mở rộng. Đây là hướng cải tiến tiếp theo.

## 8. Kết luận

1. **Trên bộ test 122 câu,** StrucKG đạt coverage@1000w 0.901 và complete@1000w 0.820. So với baseline tốt nhất (Legal KG), mức hơn lần lượt là 0.119 và 0.197, có ý nghĩa thống kê.
2. **Mức cải thiện đến từ một cơ chế cụ thể:** mở rộng dẫn chiếu ngược có phân loại cạnh. Nó có tác dụng ở câu hỏi xử lý vi phạm, nơi hậu quả pháp lý nằm ở quy định khác và dẫn chiếu ngược về hành vi. Với các loại câu khác, StrucKG ngang các baseline.
3. **Một số thành phần nên được báo cáo trung thực là không có ích hoặc gây hại:**
   - bước 2: không có tác dụng;
   - mở rộng xuôi: gây hại nhẹ nhưng nhất quán;
   - breadcrumb khi nhúng và lọc nhãn cạnh: không ổn định.

## 9. Hạn chế

- **Bộ test được chốt sau khi đã chạy đánh giá.** Câu hỏi được soạn qua hai đợt với cách chọn quy định gốc khác nhau:
  - Đợt đầu chọn từ ứng viên của bộ phân giải dẫn chiếu, nên có tỉ lệ câu cần dẫn chiếu ngược cao hơn tự nhiên.
  - Đợt sau chọn ngẫu nhiên theo tầng.
  
  Vì vậy, kết quả được báo cáo theo tầng (Hình 3, 4) để không phụ thuộc vào tỉ lệ câu xử phạt trong bộ test. Chi tiết quy trình ở `data/evaluation/scenario_v4/preregistration.md`.
- **Nhãn là đáp án theo corpus** (bản văn bản đang dùng). Một số quy định đã được sửa đổi sau đó (NĐ 238/2026, TT 105/2026, TT 09/2025). Mọi hệ thống được chấm trên cùng corpus nên phép so sánh không bị ảnh hưởng.
- **Thước đo chỉ đánh giá bước truy hồi** (bằng chứng có trong ngữ cảnh hay không), chưa đánh giá câu trả lời do mô hình ngôn ngữ sinh ra.

## Tệp

| Tệp | Nội dung |
|---|---|
| `hinh_1` … `hinh_6` (`.png` 300 dpi, `.svg`) | Các hình ở trên |
| `bang_1_ket_qua_chinh.csv` | Bảng 1 |
| `bang_2_theo_tang.csv` | Kết quả theo tầng (cov và complete) |
| `bang_3_hieu_so_cap.csv` | Hiệu số ghép cặp, cả complete@1000w và P(Δ ≤ 0) |
| `bang_4_ablation.csv` | Ablation trên dev và test |
| `data/evaluation/reference_questions_test_122.json` | Bộ câu hỏi test (122 câu, có trường `stratum`) |
