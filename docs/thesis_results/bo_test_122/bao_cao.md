# Kết quả thực nghiệm trên bộ test (122 câu, văn bản ngày 17/12/2026)

*Cập nhật 18/12/2026. Đây là bộ kết quả chính của đồ án.*

*Ngày 18/12/2026 kết quả được chạy lại sau khi sửa hai lỗi tìm thấy khi đọc lại mã, không phải từ kết quả test: thứ tự luật gán nhãn cạnh (3 cạnh NĐ 168 đổi sang nhãn ngoại lệ) và lỗi trích xuất khối xác thực văn bản hợp nhất (VBHN 49, 55). Cấu hình không đổi. Đối chiếu từng câu với lần chạy trước: complete@1000w không đổi ở mọi cấu hình; coverage@1000w chỉ đổi ở một câu (V4-044, StrucKG đầy đủ và biến thể bỏ bước 2: 0 → 0.115). Đây là lần chạy lại hậu kiểm.*

- Bộ câu hỏi: `data/evaluation/reference_questions_test_122.json`.
- Kết quả từng câu: `data/evaluation/ket_qua/comparison_122.json`. Tạo bằng `python -m scripts.reproduce compare`; lệnh này cần chỉ mục đã dựng (`reproduce index`).
- Bảng và hình: `python -m scripts.reproduce report`. Lệnh này chỉ đọc kết quả từng câu đã lưu và không chạy lại truy hồi.
- Bản trước, trên kho văn bản gốc ngày 10/12/2026, nằm ở `docs/thesis_results/ban_goc_20261210/bo_test_gop_122/bao_cao.md`. Mục 8 so sánh hai bản.

## 1. Bộ test và cách đánh giá

**Kho văn bản** gồm 13 văn bản và phụ lục của TT 65/2024, tất cả còn hiệu lực ngày 17/12/2026 (xem `data/README.md`).
- Phần lớn là văn bản hợp nhất (VBHN) chính thức.
- NĐ 151/2024 và NĐ 168/2024 do tác giả tự hợp nhất.

**Bộ test** gồm 122 câu hỏi tình huống về pháp luật giao thông đường bộ. Quy định gốc của các câu nằm trong 7 văn bản của kho; 81 câu thuộc hai nghị định tự hợp nhất (NĐ 168: 72 câu, NĐ 151: 9 câu).
- Mỗi câu có một tập **quy định nhãn**: mọi quy định cần để trả lời đầy đủ, đúng phạm vi câu hỏi. Tổng cộng có 246 quy định nhãn.
- Câu hỏi không nêu số hiệu điều, khoản, điểm, và không chép quá 7–8 từ liên tiếp từ văn bản.

Bộ test được chuyển từ bộ 122 câu trên kho văn bản gốc sang kho mới. Khi chuyển:
- vị trí quy định nhãn được cập nhật theo văn bản mới;
- 8 câu được đổi cách hỏi vì nội dung quy định đã thay đổi;
- 24 câu có nguy cơ sai nhãn được tác giả rà soát lại, và giữ nguyên nhãn.

Chi tiết ở `data/evaluation/README.md` và `data/evaluation/duyet.md`.

Bộ test được chia thành **hai tầng**:
- **Câu từ điều xử phạt** (63 câu): quy định gốc nằm trong một điều NĐ 168 có tiêu đề "Xử phạt…". Đây là câu hỏi dạng "bị xử lý thế nào". Câu trả lời đầy đủ cần mức phạt cùng các hình thức bổ sung, trừ điểm, biện pháp khắc phục hoặc tạm giữ phương tiện. Các quy định này thường nằm ở khoản hoặc điều khác.
- **Câu từ quy định khác** (59 câu): thủ tục, thẩm quyền, điều kiện, quy tắc giao thông…

**Bốn hệ thống** được so sánh ở cùng ngân sách ngữ cảnh.
- Cấu hình được chọn trên tập dev (30 câu, kho gốc, tách riêng khỏi bộ test) và giữ nguyên khi chạy trên kho mới.
- Không cấu hình nào được chỉnh lại sau khi thấy kết quả test.

| Hệ thống | Cấu hình |
|---|---|
| Naive 100 từ | `legal_kg\|naive100w\|dense\|base` |
| StrucChunk | `strucchunk\|article\|hybrid\|plain` |
| Legal KG | `legal_kg\|point\|dense\|combined` |
| StrucKG (đề xuất) | `struckg\|point\|full` |

**Thước đo:**
- **coverage@1000w** (chính): tỉ lệ số từ của các quy định nhãn có mặt trong 1000 từ ngữ cảnh đầu tiên, lấy trung bình theo câu.
- **complete@1000w**: tỉ lệ câu có đủ mọi quy định nhãn, mỗi quy định phải có ít nhất 99% số từ trong ngữ cảnh.
- **Khoảng tin cậy 95%** (KTC): bootstrap 2000 lần, seed 20261207.
- **Hiệu số**: luôn là StrucKG − baseline, bootstrap ghép cặp trên cùng câu hỏi. KTC không chứa 0 nghĩa là khác biệt có ý nghĩa ở mức 5%.

## 2. Kết quả chính (Hình 1, Bảng 1)

![Hình 1](hinh_1_ket_qua_chinh.png)

**Hình 1** so sánh bốn hệ thống trên toàn bộ 122 câu.
- Mỗi cột là trung bình trên các câu hỏi; thanh lỗi là KTC 95%.
- Ô trái là độ phủ bằng chứng.
- Ô phải là tỉ lệ câu có đủ mọi quy định cần tìm.

| Hệ thống | cov@500w | cov@1000w | KTC 95% | cov@2000w | complete@1000w | KTC 95% | Số câu đủ |
|---|---:|---:|---|---:|---:|---|---:|
| Naive 100 từ | 0.527 | 0.687 | [0.623; 0.747] | 0.744 | 0.467 | [0.385; 0.557] | 57 |
| StrucChunk | 0.469 | 0.691 | [0.618; 0.759] | 0.803 | 0.516 | [0.426; 0.607] | 63 |
| Legal KG | 0.694 | 0.752 | [0.689; 0.814] | 0.824 | 0.598 | [0.508; 0.689] | 73 |
| **StrucKG** | **0.797** | **0.899** | [0.851; 0.942] | **0.927** | **0.828** | [0.762; 0.893] | **101** |

**Ý nghĩa:**
- **Độ phủ:** với 1000 từ ngữ cảnh, StrucKG đưa được khoảng 90% bằng chứng cần thiết vào ngữ cảnh. Baseline mạnh nhất, Legal KG, đạt 75%.
- **Câu có đủ bằng chứng:** đây là chỗ chênh lệch rõ nhất.
  - StrucKG có đủ bằng chứng cho 101/122 câu (83%); Legal KG có đủ cho 73 câu (60%).
  - Đây là thước đo sát với nhu cầu thực tế. Câu trả lời pháp lý thiếu một quy định, chẳng hạn thiếu trừ điểm hay biện pháp khắc phục, là câu trả lời sai.
- **Khoảng tin cậy:** ở cả hai thước đo, KTC của StrucKG không chồng lên KTC của bất kỳ baseline nào.

## 3. Độ phủ theo ngân sách ngữ cảnh (Hình 2)

![Hình 2](hinh_2_theo_ngan_sach.png)

**Hình 2** cho thấy độ phủ thay đổi khi tăng ngân sách từ 500 lên 1000 và 2000 từ. Trục hoành theo thang log.

**Ý nghĩa:**
- **StrucKG dẫn đầu ở mọi mức ngân sách.**
  - Ở 500 từ, StrucKG (0.797) đã cao hơn mọi baseline ở 1000 từ; baseline cao nhất là Legal KG với 0.752.
  - Mức này gần bằng Legal KG ở 2000 từ (0.824). Nói cách khác, chỉ với khoảng một phần tư ngân sách, StrucKG đạt độ phủ gần bằng baseline tốt nhất.
- **StrucChunk tăng mạnh nhất theo ngân sách (0.469 → 0.803).** Đơn vị của nó là cả điều luật, nên ở ngân sách nhỏ chỉ chứa được một hai đơn vị. Ở 2000 từ, nó gần bắt kịp Legal KG.
- **Từ 1000 lên 2000 từ, Naive chỉ tăng 0.057 (0.687 → 0.744) và vẫn thấp nhất.** Cắt cứng 100 từ làm vỡ câu dẫn của khoản và tách điểm khỏi khoản, nên có thêm ngân sách cũng ít cải thiện. StrucKG tăng ít hơn nữa (+0.028), nhưng lý do là nó đã gần trần.
- **Thứ hạng các hệ thống ở 2000 từ giống ở 1000 từ.**
  - Ở 500 từ, StrucChunk đứng cuối; ở 1000 từ nó ngang Naive.
  - Kết luận chính không phụ thuộc vào việc chọn mốc 1000 từ.

Ngữ cảnh được xếp đầy theo kiểu tham lam: đơn vị nào không vừa phần ngân sách còn lại thì bị bỏ qua, và hệ thống xét tiếp đơn vị sau. Vì vậy, tăng ngân sách có thể làm độ phủ của một câu giảm nhẹ. Một đơn vị dài trước đó bị bỏ qua giờ vừa ngân sách, và nó chiếm chỗ của vài đơn vị ngắn mà trước đó vẫn được đưa vào. Đây là tính chất của cách xếp, không phải lỗi. Các con số trung bình trong Hình 2 vẫn tăng đều.

## 4. Kết quả theo tầng câu hỏi (Hình 3, Bảng 2)

![Hình 3](hinh_3_theo_tang.png)

**Hình 3** chia bộ test thành hai tầng. Thanh lỗi là KTC 95%.

| Hệ thống | Điều xử phạt (63): cov / complete | Quy định khác (59): cov / complete |
|---|---:|---:|
| Naive 100 từ | 0.514 / 0.222 | 0.871 / 0.729 |
| StrucChunk | 0.597 / 0.349 | 0.791 / 0.695 |
| Legal KG | 0.625 / 0.397 | 0.887 / 0.814 |
| StrucKG | **0.871 / 0.825** | **0.930 / 0.831** |

**Ý nghĩa:**
- **Câu xử phạt là nơi các baseline thất bại.**
  - Các quy định hậu quả (hình thức bổ sung, trừ điểm, khắc phục, tạm giữ) *dẫn chiếu ngược* về hành vi. Chúng nhắc tới hành vi, còn quy định hành vi không nhắc tới chúng.
  - Truy hồi theo độ giống ngữ nghĩa và mở rộng dẫn chiếu xuôi (Legal KG) không lấy được loại quy định này.
  - Vì vậy, ở tầng này, các baseline chỉ có đủ bằng chứng cho 22–40% số câu.
- **StrucKG có đủ bằng chứng cho 52/63 câu xử phạt (83%),** gấp đôi Legal KG (25 câu). Có được điều này là nhờ StrucKG đi ngược các cạnh dẫn chiếu có nhãn hậu quả.
- **Ở tầng quy định khác, StrucKG chỉ nhỉnh hơn một chút.**
  - Độ phủ của các hệ thống nằm trong khoảng 0.79–0.93.
  - Về complete@1000w, StrucKG và Legal KG gần như bằng nhau: 49 và 48 câu.
  - Đóng góp của StrucKG tập trung đúng ở loại câu mà thiết kế nhắm tới; không phải loại câu nào StrucKG cũng tốt hơn.

## 5. Hiệu số ghép cặp (Hình 4, Bảng 3)

![Hình 4](hinh_4_hieu_so.png)

**Hình 4** là biểu đồ rừng (forest plot) của hiệu số coverage@1000w giữa StrucKG và từng baseline.
- Mỗi đoạn ngang là KTC 95%.
- Chấm đặc là cả bộ test, chấm rỗng là từng tầng.
- Đoạn ngang nằm hoàn toàn bên phải đường 0 nghĩa là StrucKG tốt hơn có ý nghĩa thống kê.

| So sánh | Cả bộ test (122) | Điều xử phạt (63) | Quy định khác (59) |
|---|---|---|---|
| StrucKG − Naive | **+0.213** [0.146; 0.280] | +0.357 [0.263; 0.451] | +0.059 [−0.017; 0.136] |
| StrucKG − StrucChunk | **+0.208** [0.149; 0.273] | +0.274 [0.191; 0.357] | +0.139 [0.051; 0.237] |
| StrucKG − Legal KG | **+0.148** [0.092; 0.205] | +0.246 [0.172; 0.322] | +0.043 [−0.034; 0.121] |

Về complete@1000w (Bảng 3):
- Trên cả bộ test, StrucKG − Legal KG là +0.230 [0.139; 0.320].
- Ở tầng xử phạt, hiệu số này là +0.429 [0.318; 0.540].
- Ở tầng quy định khác, hiệu số này là +0.017 [−0.102; 0.119].

**Ý nghĩa:**
- **Trên cả bộ test,** StrucKG tốt hơn cả ba baseline có ý nghĩa thống kê, ở cả hai thước đo.
- **Ở tầng xử phạt,** mức hơn lớn (+0.25 đến +0.36) và KTC cách xa 0.
- **Ở tầng quy định khác,** StrucKG không khác Naive và Legal KG một cách có ý nghĩa, vì KTC chứa 0. StrucKG vẫn tốt hơn StrucChunk (+0.139): khi ngân sách có hạn, truy hồi cấp điểm phù hợp hơn dùng cả điều làm đơn vị.

## 6. Ablation StrucKG (Hình 5, Bảng 4)

![Hình 5](hinh_5_ablation.png)

**Hình 5** cho biết mỗi thành phần của StrucKG đóng góp bao nhiêu.
- Mỗi dòng là một biến thể bỏ (hoặc thêm) một thành phần.
- Trục hoành là chênh lệch coverage@1000w so với cấu hình đầy đủ. Giá trị âm nghĩa là thành phần bị bỏ có ích.
- Chấm xanh kèm KTC là bộ test.
- Ô vuông xám là tập dev (kho gốc), tập đã dùng để chọn cấu hình.

| Biến thể | dev cov@1000w | test cov@1000w | test complete@1000w | Δ test | KTC 95% |
|---|---:|---:|---:|---:|---|
| Cấu hình đầy đủ | 0.941 | 0.899 | 0.828 | | |
| Bỏ mở rộng ngược | 0.714 | 0.770 | 0.582 | −0.129 | [−0.171; −0.088] |
| Không lọc nhãn cạnh | 0.929 | 0.901 | 0.853 | +0.002 | [−0.024; 0.024] |
| Bỏ bước 2 | 0.941 | 0.901 | 0.828 | +0.002 | [0.000; 0.006] |
| Bỏ mở rộng xuôi | 0.955 | 0.894 | 0.820 | −0.005 | [−0.021; 0.009] |
| Thêm mở rộng cha | 0.933 | 0.862 | 0.779 | −0.038 | [−0.072; −0.009] |
| Chỉ dense (bỏ BM25) | 0.924 | 0.904 | 0.820 | +0.004 | [−0.019; 0.031] |
| Nhúng không breadcrumb | 0.917 | 0.897 | 0.828 | −0.003 | [−0.014; 0.005] |

**Ý nghĩa:**
- **Mở rộng dẫn chiếu ngược là thành phần cốt lõi.**
  - Bỏ nó làm giảm 0.129 coverage và 0.246 complete, và KTC cách xa 0.
  - Trong số các thành phần của cấu hình chính, đây là thành phần duy nhất có đóng góp dương rõ ràng.
  - Nó giải thích phần lớn mức thắng ở tầng xử phạt (Hình 3).
- **Mở rộng tới quy định cha gây hại** (−0.038, KTC không chứa 0). Kết quả này xác nhận lựa chọn không đưa nó vào cấu hình chính. Biến thể này kém cấu hình đầy đủ ở 10 câu và tốt hơn ở 3 câu.
- **Các thành phần còn lại không có tác dụng đo được trên bộ test:**
  - mở rộng xuôi,
  - lọc nhãn cạnh,
  - bước 2 (đi tiếp qua quy định "gây tai nạn"),
  - kết hợp BM25,
  - breadcrumb khi nhúng.

  Với các thành phần này, chênh lệch nằm trong ±0.005 và KTC chứa 0, hoặc chạm 0 với bước 2. Trên kho gốc, bỏ mở rộng xuôi làm tăng độ phủ có ý nghĩa (+0.019), nhưng kết quả này không lặp lại trên kho mới. Vì vậy, không nên khẳng định các thành phần này cải thiện hay làm giảm kết quả. Có thể bỏ bước 2 để đơn giản hóa phương pháp.

## 7. Phân tích từng câu (Hình 6)

![Hình 6](hinh_6_tung_cau.png)

**Hình 6** cho thấy kết quả trung bình được tạo thành thế nào.
- Mỗi cột là hiệu số coverage@1000w của một câu (StrucKG − Legal KG), xếp giảm dần.
- Cột xanh: StrucKG phủ nhiều hơn. Cột cam: Legal KG phủ nhiều hơn.
- Mã câu được ghi trên các cột có |Δ| ≥ 0.5.

**Ý nghĩa:**
- **Tầng xử phạt: StrucKG hơn ở 31/63 câu, thua 3 câu, hòa 29 câu.**
  - Mức thắng không đến từ vài câu ngoại lệ mà trải đều trên khoảng một nửa số câu.
  - Nhiều cột ở mức 0.5–0.67. Mức này tương ứng với việc lấy thêm được một hoặc hai quy định hậu quả (trừ điểm, khắc phục) mà Legal KG bỏ sót.
- **Tầng quy định khác: 45/59 câu hòa, StrucKG thắng 8 và thua 6.** Ngoài câu xử phạt, hai hệ thống gần như tương đương.
- **Các câu StrucKG thua nặng nhất bắt nguồn từ bước truy hồi ban đầu, không từ bước mở rộng.**
  - SC-075 (xe tương tự ô tô, mô tô có phải xe cơ giới không): StrucKG đạt 0, Legal KG đạt 1.0. Biến thể chỉ dense của StrucKG cũng đạt 1.0, nên ở câu này phần BM25 của truy hồi lai đã kéo sai quy định lên đầu.
  - V4-044 (cá nhân kinh doanh vận tải tự lái xe quá niên hạn): StrucKG đạt 0.115, Legal KG đạt 0.54. Biến thể chỉ dense đạt 0.67, biến thể nhúng không breadcrumb đạt 0.33. Trước khi sửa thứ tự luật nhãn cạnh, StrucKG đạt 0 ở câu này.
- **Có năm câu xử phạt cả StrucKG lẫn Legal KG đều gần như trượt hoàn toàn** (độ phủ ≤ 0.05). Các câu này gần như không hiện trên hình vì hiệu số bằng hoặc gần 0.
  - V4-005 (tài xế taxi quên bằng lái): cả bốn hệ thống đạt 0.
  - V4-011 (bán xe làm phế liệu không thu hồi đăng ký), V4-014 (người ngồi sau kéo xe đạp), V4-017 và V4-041 (giấy đăng ký xe bị tẩy xóa hoặc làm giả).
  - Ở các câu này, StrucKG và Legal KG không tìm được quy định gốc ở bước truy hồi đầu tiên, nên bước mở rộng không có gì để mở rộng.
  - Naive lấy được một phần nhãn ở ba câu (0.38–0.44), cho thấy đoạn cắt ngắn đôi khi khớp tốt hơn với cách diễn đạt đời thường.
  - Cải thiện bước truy hồi ban đầu là hướng phát triển tiếp theo.

## 8. So sánh với kho văn bản gốc

Bộ kết quả trên kho văn bản gốc ngày 10/12/2026 được giữ ở `docs/thesis_results/ban_goc_20261210/`.

| Hệ thống | cov@1000w gốc → mới | complete@1000w gốc → mới |
|---|---|---|
| Naive 100 từ | 0.711 → 0.687 | 0.500 → 0.467 |
| StrucChunk | 0.722 → 0.691 | 0.541 → 0.516 |
| Legal KG | 0.783 → 0.752 | 0.623 → 0.598 |
| StrucKG | 0.901 → 0.899 | 0.820 → 0.828 |
| StrucKG − Legal KG | +0.119 → +0.148 | +0.197 → +0.230 |

**Ý nghĩa:**
- **Kết luận chính giữ nguyên:**
  - StrucKG tốt hơn cả ba baseline có ý nghĩa thống kê.
  - Mức hơn tập trung ở tầng xử phạt.
  - Ở tầng quy định khác, StrucKG và Legal KG ngang nhau.
  - Mở rộng dẫn chiếu ngược là thành phần cốt lõi.
- **Biến động giữa hai kho:**
  - Độ phủ của StrucKG gần như không đổi, còn ba baseline giảm khoảng 0.03.
  - Hai kho khác nhau ở cả văn bản lẫn nhãn. Kho mới có 14 tệp, kho gốc có 8, và nhiều quy định đã được sửa đổi. Vì vậy, không thể tách riêng nguyên nhân của biến động này.
- **Kết luận phụ về ablation thay đổi giữa hai kho:**
  - Tác hại nhỏ của mở rộng xuôi không lặp lại trên kho mới.
  - Tác hại của mở rộng cha trở nên có ý nghĩa thống kê.
  - Chỉ các kết quả lặp lại trên cả hai kho mới nên được trình bày như kết luận.

## 9. Kết luận

1. **Kết quả chính:** trên bộ test 122 câu và kho văn bản còn hiệu lực ngày 17/12/2026, StrucKG đạt coverage@1000w 0.899 và complete@1000w 0.828. So với baseline tốt nhất (Legal KG), mức hơn lần lượt là 0.148 và 0.230, đều có ý nghĩa thống kê.
2. **Mức cải thiện đến từ một cơ chế cụ thể:** mở rộng dẫn chiếu ngược có phân loại cạnh.
   - Cơ chế này có tác dụng ở câu hỏi xử lý vi phạm, nơi hậu quả pháp lý nằm ở quy định khác và dẫn chiếu ngược về hành vi.
   - Với các loại câu khác, StrucKG ngang các baseline.
3. **Các thành phần còn lại cần được báo cáo trung thực:**
   - Bước 2, mở rộng xuôi, lọc nhãn cạnh, BM25 và breadcrumb khi nhúng không có tác dụng đo được trên bộ test.
   - Mở rộng tới quy định cha gây hại.

## 10. Hạn chế

- **Bộ test được chốt sau khi đã chạy đánh giá trên kho gốc.**
  - Câu hỏi được soạn qua hai đợt với cách chọn quy định gốc khác nhau. Đợt đầu chọn từ ứng viên của bộ phân giải dẫn chiếu, nên tỉ lệ câu cần dẫn chiếu ngược cao hơn tự nhiên. Đợt sau chọn ngẫu nhiên theo tầng.
  - Vì vậy, kết quả được báo cáo theo tầng (Hình 3, 4), để không phụ thuộc vào tỉ lệ câu xử phạt trong bộ test.
  - Chi tiết ở `data/evaluation/scenario_v4/preregistration.md`.
- **Nhãn trên kho mới được chuyển hậu kiểm,** khi đã có kết quả trên kho gốc.
  - Việc chuyển nhãn theo quy tắc cố định, ghi trong `scripts/evaluation/migrate_test_122.py`.
  - 24 câu có nguy cơ sai đã được tác giả rà soát lại và giữ nguyên nhãn.
- **NĐ 151/2024 và NĐ 168/2024 là bản tác giả tự hợp nhất, không phải VBHN chính thức.** Hai văn bản này chứa quy định gốc của 81/122 câu. Sai sót khi hợp nhất, nếu có, ảnh hưởng đến nhãn của các câu này.
- **Một số câu có quy định tương đương ở văn bản khác ngoài văn bản chứa nhãn.**
  - Hai trường hợp thực chất là SC-060 (có quy định tương đương ở NĐ 165/2024) và SC-063 (có quy định tương đương ở TT 79/2024).
  - Bỏ hai câu này, StrucKG − Legal KG trên 120 câu còn lại vẫn là +0.143 [0.084; 0.200] về coverage và +0.233 [0.142; 0.325] về complete.
- **Những bước sau được làm trên kho gốc và không làm lại trên kho mới:**
  - chọn cấu hình trên tập dev;
  - kiểm chứng nhãn cạnh dẫn chiếu.

  Đây là lựa chọn thận trọng, vì không cấu hình nào được chỉnh theo kho mới. Tuy vậy, các con số dev trong Hình 5 thuộc kho gốc.
- **Mọi hệ thống được chấm trên cùng kho và cùng nhãn,** nên phép so sánh giữa các hệ thống không bị ảnh hưởng bởi việc nhãn có thể chưa hoàn hảo.
- **Thước đo chỉ đánh giá bước truy hồi,** tức là bằng chứng có trong ngữ cảnh hay không. Câu trả lời do mô hình ngôn ngữ sinh ra chưa được đánh giá.

## Tệp

| Tệp | Nội dung |
|---|---|
| `hinh_1` … `hinh_6` (`.png` 300 dpi, `.svg`, `.pdf`) | Các hình ở trên |
| `bang_1_ket_qua_chinh.csv` | Bảng 1 |
| `bang_2_theo_tang.csv` | Kết quả theo tầng (cov và complete) |
| `bang_3_hieu_so_cap.csv` | Hiệu số ghép cặp, cả complete@1000w và P(Δ ≤ 0) |
| `bang_4_ablation.csv` | Ablation trên dev (kho gốc) và test |
| `data/evaluation/ket_qua/ket_qua.md` | Bảng tóm tắt theo nhóm câu (v3/v4, tầng), kèm số câu tìm đủ |
| `data/evaluation/reference_questions_test_122.json` | Bộ câu hỏi test (122 câu, có trường `stratum`) |
