# Kết quả thực nghiệm trên bộ test cuối cùng (122 câu)

*Cập nhật 10/12/2026. Hình và bảng sinh bởi `python -m scripts.evaluation.scenario_v4.make_figures`, chỉ đọc kết quả từng câu đã ghi, không chạy lại truy hồi.*

## 1. Bộ test và cách đánh giá

**Bộ test cuối cùng** gồm 122 câu: 62 câu test v3 và 60 câu v4.

| Thành phần | Số câu | Cách chọn quy định gốc | Cách gán nhãn |
|---|---:|---|---|
| Test v3 | 62 | Lấy từ ứng viên của bộ phân giải dẫn chiếu | Nhãn nháp từ ứng viên; người dùng duyệt 07/12/2026 |
| v4 | 60 | Ngẫu nhiên theo tầng, không đi qua cạnh dẫn chiếu (`seeds.json`) | Đọc văn bản; 15 câu gán mù; người dùng duyệt đủ 60 câu 10/12/2026 |

**Bốn hệ thống** được so sánh ở cùng ngân sách ngữ cảnh. Cấu hình của Legal KG và StrucKG được chọn trên dev v3 và giữ nguyên cho test.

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

**Tầng câu hỏi:**
- *Câu từ điều xử phạt* (63 câu): quy định gốc nằm trong một điều NĐ 168 có tiêu đề "Xử phạt…".
- *Câu từ quy định khác* (59 câu): các câu còn lại.

**Lưu ý khi trình bày:**
- Bộ gộp được chọn làm bộ test cuối cùng **sau khi** đã thấy kết quả v4. Vì vậy mọi hình chính đều tách hai thành phần (hình 3, hình 5) để người đọc tự đánh giá.
- Phần test v3 có thiên lệch chọn mẫu. 28/30 câu thuộc điều xử phạt là câu cần dẫn chiếu ngược, trong khi tỉ lệ tự nhiên trong NĐ 168 khoảng 65%. Phần này cũng đã được phân tích từng câu trong quá trình phát triển.
- v4 là phần duy nhất được đánh giá đúng một lần theo bản đăng ký trước.

## 2. Kết quả chính (Hình 1, Bảng 1)

![Hình 1](hinh_1_ket_qua_chinh.png)

**Hình 1** so sánh bốn hệ thống trên toàn bộ 122 câu. Mỗi cột là trung bình trên câu hỏi; thanh lỗi là KTC 95%. Ô trái là độ phủ bằng chứng, ô phải là tỉ lệ câu có đủ mọi quy định cần tìm.

| Hệ thống | cov@500w | cov@1000w | KTC 95% | cov@2000w | complete@1000w |
|---|---:|---:|---|---:|---:|
| Naive 100 từ | 0.584 | 0.711 | [0.650; 0.771] | 0.765 | 0.500 |
| StrucChunk | 0.483 | 0.722 | [0.656; 0.786] | 0.838 | 0.541 |
| Legal KG | 0.708 | 0.783 | [0.726; 0.837] | 0.843 | 0.623 |
| **StrucKG** | **0.826** | **0.901** | [0.852; 0.943] | **0.945** | **0.820** |

**Ý nghĩa:**
- Với 1000 từ ngữ cảnh, StrucKG đưa được khoảng 90% bằng chứng cần thiết vào ngữ cảnh. Baseline mạnh nhất, Legal KG, đạt 78%.
- Chênh lệch rõ nhất ở complete@1000w: StrucKG đủ bằng chứng cho 82% số câu, Legal KG cho 62%. Đây là thước đo sát với nhu cầu thực tế, vì một câu trả lời pháp lý thiếu một quy định (ví dụ thiếu hình thức trừ điểm) là câu trả lời sai.
- KTC của StrucKG không chồng lên KTC của bất kỳ baseline nào ở cả hai thước đo.

## 3. Độ phủ theo ngân sách ngữ cảnh (Hình 2)

![Hình 2](hinh_2_theo_ngan_sach.png)

**Hình 2** cho thấy độ phủ thay đổi thế nào khi tăng ngân sách từ 500 lên 1000 và 2000 từ (trục hoành theo thang log).

**Ý nghĩa:**
- **StrucKG dẫn đầu ở mọi mức ngân sách.** Ở 500 từ, StrucKG (0.826) đã cao hơn mọi baseline ở 1000 từ (Legal KG 0.783), và gần bằng Legal KG ở 2000 từ (0.843). Nói cách khác, với khoảng một phần tư ngân sách, StrucKG đạt độ phủ gần bằng baseline tốt nhất.
- **StrucChunk tăng mạnh nhất theo ngân sách** (0.483 → 0.838). Đơn vị của nó là cả điều luật, trung bình khoảng 370 từ, nên ở ngân sách nhỏ chỉ chứa được một hai đơn vị. Đến 2000 từ, nó bắt kịp Legal KG.
- **Naive tăng chậm nhất.** Cắt cứng 100 từ làm vỡ câu dẫn của khoản và tách điểm khỏi khoản, nên có thêm ngân sách cũng ít cải thiện.
- Kết luận ở các mức ngân sách khác không đổi so với mức 1000 từ.

## 4. Kết quả theo thành phần của bộ test (Hình 3)

![Hình 3](hinh_3_theo_thanh_phan.png)

**Hình 3** đặt cạnh nhau kết quả trên test v3, trên v4 và trên bộ gộp. Đây là hình quan trọng nhất để đánh giá độ tin cậy của kết luận.

| Hệ thống | Test v3 (62) | v4 (60) | Gộp (122) |
|---|---:|---:|---:|
| Naive 100 từ | 0.715 | 0.708 | 0.711 |
| StrucChunk | 0.681 | 0.764 | 0.722 |
| Legal KG | 0.775 | 0.790 | 0.783 |
| StrucKG | 0.951 | 0.850 | 0.901 |

**Ý nghĩa:**
- **Baseline ổn định giữa hai thành phần,** StrucKG thì không. Naive và Legal KG gần như không đổi từ v3 sang v4 (chênh ≤ 0.015). Riêng StrucKG giảm 0.10 (0.951 → 0.850).
- **Lý do:** test v3 có quá nhiều câu cần dẫn chiếu ngược, đúng loại câu StrucKG được thiết kế để giải. v4 lấy quy định gốc ngẫu nhiên nên tỉ lệ này gần với tự nhiên hơn.
- **Hệ quả:** mức thắng trên test v3 bị thổi phồng. v4 là ước lượng thận trọng hơn, và StrucKG vẫn xếp đầu trên v4.
- StrucChunk tốt hơn trên v4 (0.764 so với 0.681), vì v4 có nhiều câu chỉ cần một quy định nằm gọn trong một điều.

## 5. Kết quả theo tầng câu hỏi (Hình 4)

![Hình 4](hinh_4_theo_tang.png)

**Hình 4** chia bộ gộp thành câu từ điều xử phạt và câu từ quy định khác.

| Hệ thống | Điều xử phạt (63) | Quy định khác (59) |
|---|---:|---:|
| Naive 100 từ | 0.523 | 0.913 |
| StrucChunk | 0.618 | 0.834 |
| Legal KG | 0.647 | 0.927 |
| StrucKG | 0.864 | 0.941 |

**Ý nghĩa:**
- **Câu xử phạt là nơi các baseline thất bại.** Một câu hỏi "bị xử lý thế nào" cần mức phạt cùng các hình thức bổ sung, trừ điểm, khắc phục hậu quả, tạm giữ phương tiện. Các quy định đó thường nằm ở khoản khác, điều khác (NĐ 168 Điều 47, 48), và *dẫn chiếu ngược* về hành vi: chúng nhắc tới hành vi, còn hành vi không nhắc tới chúng. Truy hồi theo độ giống ngữ nghĩa và mở rộng dẫn chiếu xuôi (Legal KG) không lấy được loại quy định này. Vì vậy baseline chỉ đạt 0.52–0.65.
- **StrucKG đạt 0.864 ở tầng này,** cao hơn Legal KG 0.217, nhờ đi ngược các cạnh dẫn chiếu có nhãn hậu quả.
- **Ở tầng khác, các hệ thống gần ngang nhau** (0.91–0.94, trừ StrucChunk 0.834). Đóng góp của StrucKG tập trung đúng ở loại câu mà thiết kế nhắm tới. StrucKG không giỏi hơn ở mọi loại câu.

## 6. Hiệu số ghép cặp (Hình 5, Bảng 3)

![Hình 5](hinh_5_hieu_so.png)

**Hình 5** là biểu đồ rừng (forest plot) của hiệu số coverage@1000w giữa StrucKG và từng baseline. Mỗi đoạn ngang là KTC 95%. Chấm đặc là bộ gộp (kết quả chính); chấm rỗng là các phần tách ra. Đoạn ngang nằm hoàn toàn bên phải đường 0 nghĩa là StrucKG tốt hơn có ý nghĩa thống kê.

| So sánh | Gộp (122) | Test v3 | v4 | Gộp – xử phạt | Gộp – khác |
|---|---|---|---|---|---|
| − Naive | **+0.190** [0.131; 0.256] | +0.237 | +0.142 | +0.342 | +0.028 [−0.021; 0.082] |
| − StrucChunk | **+0.179** [0.121; 0.240] | +0.270 | +0.085 | +0.246 | +0.108 [0.034; 0.188] |
| − Legal KG | **+0.119** [0.072; 0.170] | +0.176 | +0.059 [−0.001; 0.124] | +0.217 | +0.014 [−0.035; 0.065] |

**Ý nghĩa:**
- **Trên bộ gộp,** StrucKG tốt hơn cả ba baseline có ý nghĩa thống kê.
- **Trên v4 riêng,** StrucKG hơn Naive và StrucChunk có ý nghĩa. So với Legal KG, hiệu số là +0.059 và KTC vừa chạm 0 (P(Δ ≤ 0) = 0.026). Đây là kết quả giáp ranh. Luận văn nên viết thận trọng: *có xu hướng tốt hơn*, không nên viết *tốt hơn rõ rệt*.
- **Ở tầng xử phạt,** StrucKG tốt hơn mọi baseline với KTC cách xa 0.
- **Ở tầng khác,** StrucKG không khác Naive và Legal KG, nhưng vẫn tốt hơn StrucChunk (+0.108). Truy hồi cấp điểm phù hợp hơn đơn vị cả điều khi ngân sách có hạn.
- **Về complete@1000w,** StrucKG hơn Legal KG +0.197 trên bộ gộp và +0.117 [0.033; 0.217] trên v4 (có ý nghĩa ngay cả trên v4).

## 7. Ablation StrucKG (Hình 6, Bảng 4)

![Hình 6](hinh_6_ablation.png)

**Hình 6** cho biết mỗi thành phần của StrucKG đóng góp bao nhiêu. Mỗi dòng là một biến thể bỏ (hoặc thêm) một thành phần. Trục hoành là chênh lệch coverage@1000w so với cấu hình đầy đủ: giá trị âm nghĩa là thành phần đó có ích. Chấm xanh kèm KTC là bộ test gộp; ô vuông xám là dev v3 (tập dùng để chọn cấu hình).

| Biến thể | dev v3 | test v3 | v4 | Gộp | Δ gộp | KTC 95% |
|---|---:|---:|---:|---:|---:|---|
| Cấu hình đầy đủ | 0.941 | 0.951 | 0.850 | 0.901 | | |
| Bỏ mở rộng ngược | 0.714 | 0.778 | 0.805 | 0.791 | −0.110 | [−0.153; −0.067] |
| Không lọc nhãn cạnh | 0.929 | 0.976 | 0.855 | 0.917 | +0.015 | [−0.001; 0.034] |
| Bỏ bước 2 | 0.941 | 0.951 | 0.850 | 0.901 | 0.000 | [0.000; 0.000] |
| Bỏ mở rộng xuôi | 0.955 | 0.964 | 0.875 | 0.920 | +0.019 | [0.006; 0.036] |
| Thêm mở rộng cha | 0.933 | 0.919 | 0.842 | 0.881 | −0.020 | [−0.047; 0.004] |
| Chỉ dense (bỏ BM25) | 0.924 | 0.951 | 0.863 | 0.908 | +0.006 | [−0.015; 0.029] |
| Nhúng không breadcrumb | 0.917 | 0.952 | 0.884 | 0.918 | +0.017 | [−0.006; 0.043] |

**Ý nghĩa:**
- **Mở rộng dẫn chiếu ngược là thành phần cốt lõi.** Bỏ nó làm giảm 0.110 với KTC cách xa 0. Đây là thành phần duy nhất có đóng góp dương rõ ràng, và nó giải thích phần lớn mức thắng ở hình 4. Mức giảm nhỏ hơn trên v4 (−0.044) so với dev/test v3 (−0.17 đến −0.23), nhất quán với việc v3 có nhiều câu loại R.
- **Mở rộng xuôi gây hại nhẹ và nhất quán:** bỏ nó làm tăng độ phủ ở cả dev, test v3 và v4 (+0.019 trên bộ gộp, có ý nghĩa). Nguyên nhân là khi truy hồi trúng sai quy định, các quy định mà nó dẫn chiếu tới chiếm mất ngân sách. Cấu hình chính vẫn giữ mở rộng xuôi theo bản đăng ký trước. Phát hiện này nên ghi thành hạn chế và hướng cải tiến, không đổi cấu hình sau khi đã thấy test.
- **Bước 2 (đi tiếp qua quy định "gây tai nạn") không có tác dụng** ở mọi bộ. Có thể bỏ để đơn giản hóa phương pháp.
- **Lọc nhãn cạnh, breadcrumb khi nhúng, và kết hợp BM25** có tác dụng không ổn định giữa các bộ. Dấu của chênh lệch đổi giữa dev và test, và KTC trên bộ gộp chứa 0. Không nên khẳng định chúng cải thiện kết quả.
- **Mở rộng tới quy định cha** có xu hướng gây hại, đúng như lý do không đưa nó vào cấu hình chính.

## 8. Phân tích từng câu (Hình 7)

![Hình 7](hinh_7_tung_cau.png)

**Hình 7** cho thấy kết quả trung bình được tạo thành thế nào. Mỗi cột là hiệu số coverage@1000w của một câu (StrucKG − Legal KG), xếp giảm dần. Cột xanh: StrucKG phủ nhiều hơn; cột cam: Legal KG phủ nhiều hơn. Mã câu ghi trên các cột có |Δ| ≥ 0.5.

**Ý nghĩa:**
- **Tầng xử phạt:** StrucKG hơn ở 29/63 câu, thua 3 câu, hòa 31 câu. Mức thắng không đến từ vài câu ngoại lệ mà trải đều trên gần một nửa số câu. Nhiều cột ở mức 0.5–0.67 tương ứng với việc lấy thêm được một hoặc hai quy định hậu quả (trừ điểm, khắc phục) mà Legal KG bỏ sót. Câu thua nặng nhất là V4-044 (cá nhân kinh doanh vận tải tự lái xe quá niên hạn): StrucKG không lấy được nhãn nào (0 so với 0.67 của Legal KG). Bản nhúng không breadcrumb lấy được 0.67, cho thấy lỗi nằm ở bước truy hồi ban đầu chứ không ở bước mở rộng.
- **Tầng khác:** 49/59 câu hòa, thắng thua chia đều (5–5). Đây là bằng chứng trực tiếp rằng ngoài câu xử phạt, hai hệ thống tương đương.
- **Có những câu cả StrucKG lẫn Legal KG đều gần như trượt hoàn toàn:** V4-005 (tài xế quên bằng lái: cả bốn hệ thống đạt 0), V4-017 và V4-041 (giấy đăng ký xe của chủ xe: StrucKG 0, Legal KG ≤ 0.05). Các câu này gần như không hiện trên hình vì hiệu số bằng hoặc gần 0. Cả hai hệ thống đều không tìm được quy định gốc ở bước truy hồi đầu tiên, nên bước mở rộng không có gì để mở rộng. Đây là hướng cải tiến tiếp theo.

## 9. Kết luận cho luận văn

1. **Trên bộ test cuối cùng (122 câu),** StrucKG đạt coverage@1000w 0.901 và complete@1000w 0.820, cao hơn baseline tốt nhất (Legal KG) lần lượt 0.119 và 0.197, có ý nghĩa thống kê.
2. **Mức cải thiện đến từ một cơ chế cụ thể:** mở rộng dẫn chiếu ngược có phân loại cạnh. Nó có tác dụng ở câu hỏi xử lý vi phạm, nơi hậu quả pháp lý nằm ở quy định khác và dẫn chiếu ngược về hành vi. Với các loại câu khác, StrucKG ngang các baseline.
3. **Kết luận cần trình bày thận trọng:** trên phần v4 (chọn ngẫu nhiên, đánh giá một lần), hiệu số với Legal KG là +0.059 và KTC vừa chạm 0. Phần test v3 phóng đại mức thắng do thiên lệch chọn mẫu.
4. **Một số thành phần nên được báo cáo trung thực là không có ích hoặc gây hại:**
   - bước 2: không có tác dụng;
   - mở rộng xuôi: gây hại nhẹ nhưng nhất quán;
   - breadcrumb khi nhúng và lọc nhãn cạnh: không ổn định.

## 10. Hạn chế

- **Bộ test cuối cùng được chọn sau khi thấy kết quả.** Bản đăng ký trước chỉ quy định báo cáo cả ba cách (v4, gộp, theo tầng), không chỉ định bộ chính.
- **Nhãn là đáp án theo corpus** (bản văn bản đang dùng). Một số quy định đã được sửa đổi sau đó (NĐ 238/2026, TT 105/2026, TT 09/2025), ảnh hưởng tới 6 câu v4. Chi tiết ở `data/evaluation/scenario_v4/review.md`. Mọi hệ thống được chấm trên cùng corpus nên phép so sánh không bị ảnh hưởng.
- **Nhãn v3 xuất phát từ ứng viên của bộ phân giải dẫn chiếu** cũng được dùng để dựng cạnh, nên các phương pháp mở rộng theo dẫn chiếu có thể được lợi. Nhãn v4 được soạn bằng cách đọc văn bản để tránh vấn đề này.
- **Thước đo chỉ đánh giá bước truy hồi** (bằng chứng có trong ngữ cảnh hay không), chưa đánh giá câu trả lời do mô hình ngôn ngữ sinh ra.

## Tệp

| Tệp | Nội dung |
|---|---|
| `hinh_1` … `hinh_7` (`.png` 300 dpi, `.svg`) | Các hình ở trên |
| `bang_1_ket_qua_chinh.csv` | Bảng 1 |
| `bang_2_theo_thanh_phan_va_tang.csv` | Số liệu hình 3, 4 |
| `bang_3_hieu_so_cap.csv` | Hiệu số ghép cặp, cả complete@1000w và P(Δ ≤ 0) |
| `bang_4_ablation.csv` | Bảng ablation |
| `data/evaluation/chunking_comparison/comparison_v4.json` | Kết quả từng câu trên v4 |
| `data/evaluation/scenario_v4/preregistration.md` | Bản đăng ký trước và các sửa đổi |
