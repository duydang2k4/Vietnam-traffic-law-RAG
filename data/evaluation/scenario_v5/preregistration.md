# Đăng ký trước: bộ câu hỏi v5 (dev 40, test 200)

Lập ngày 18/12/2026, **trước khi tác giả gán nhãn mù, trước khi duyệt và chốt nhãn, và trước khi chạy bất kỳ hệ thống nào trên câu v5**.

Văn bản này được lập **sau** khi đã lấy mẫu quy định gốc (`seeds.json`), soạn câu hỏi (`questions_draft.json`) và gán nhãn nháp (`gold.json`). Các bước đó được ghi lại ở mục 2–4 đúng như đã làm. Phạm vi đăng ký trước là các bước còn lại: duyệt nhãn, tinh chỉnh, chạy và báo cáo.

Kho văn bản: 14 DOCX ngày 17/12/2026 (`data/raw`). Bản trích xuất đã sửa lỗi khối xác thực văn bản hợp nhất.

## 1. Mục đích

- Nâng bộ test từ 122 lên 200 câu, để khoảng tin cậy hẹp hơn, nhất là ở tầng `khac`.
- Phủ 6 văn bản chưa có câu hỏi: VBHN 58 (NĐ 158), VBHN 65 (NĐ 165), TT 108/2026, VBHN 41 (TT 79), VBHN 27 (TT 14), VBHN 26 (TT 12).
- Nâng tập dev từ 30 lên 40 câu, để có câu dev trên các văn bản mới trước khi tinh chỉnh.

Bộ 122 câu đã được chạy nhiều lần, nên kết quả trên nó là hậu kiểm. 78 câu test mới là phần duy nhất chưa ai thấy kết quả.

## 2. Lấy mẫu quy định gốc (đã làm)

`python -m scripts.evaluation.scenario_v5.sample_seeds`, seed `v5-2026-12-18`. Thứ tự lấy mẫu là SHA-256(seed | phần | nhóm | văn bản | node). Không đọc dẫn chiếu hay đồ thị khi lấy mẫu.

**Đơn vị lấy mẫu.** Là đơn vị lá trong các điều: điểm, hoặc khoản không có điểm. Không lấy:

- phụ lục;
- điều hiệu lực, thi hành, tổ chức thực hiện, sửa đổi văn bản khác;
- đơn vị chỉ còn dòng "(Đã bị bãi bỏ)".

**Số câu mỗi nhóm.**

| Phần | `xu_phat` | `khac` |
|---|---:|---|
| Dev 10 | 2 | VBHN 58: 2; VBHN 65: 2; TT 108, VBHN 41, VBHN 27, VBHN 26: mỗi văn bản 1 |
| Test 78 | 30 | 6 văn bản mới: mỗi văn bản 5; VBHN 49, VBHN 55: mỗi văn bản 4; NĐ 151, NĐ 94: mỗi văn bản 3; NĐ 168 ngoài điều xử phạt: 2; VBHN 74, TT 65: mỗi văn bản 1 |

- `xu_phat`: đơn vị hành vi ("Phạt tiền…/Phạt cảnh cáo…") trong điều "Xử phạt…" của NĐ 168. Ở test, mỗi điều góp tối đa 2 quy định gốc.
- `khac`: mỗi điều góp tối đa 1 quy định gốc.
- Tầng `khac` được tăng có chủ đích (48/78), vì trên 122 câu đây là tầng có khoảng tin cậy rộng nhất.

**Quan hệ với bộ 122/30** (quyết định của tác giả ngày 18/12/2026):

- Được lấy điều và nhãn đã có trong bộ cũ.
- Chỉ không lấy đơn vị đã là quy định gốc của một câu cũ. Câu `xu_phat` dùng chung khuôn hỏi, nên lấy lại sẽ thành câu lặp.
- Dev và test tách nhau theo điều:
  - dev mới không lấy điều gốc của 122 câu test;
  - test mới không lấy điều gốc của 40 câu dev, kể cả điều của các quy định dự phòng dev.

**Thay thế.** Chỉ thay khi:

- không soạn được câu hỏi hợp lý; hoặc
- câu trả lời cần phụ lục hay văn bản khác, vì bộ chấm điểm chỉ chấm bằng chứng trong văn bản của câu hỏi.

Khi thay, lấy quy định dự phòng kế tiếp cùng nhóm, theo thứ tự (`REPLACED` trong script). Đã thay 1 câu: V5-057. Quy định gốc ban đầu là khoản 4 Điều 16 VBHN 26, nhưng câu trả lời nằm ở Luật TTATGTĐB. Dự phòng V5-R061 bị bỏ qua vì chỉ dẫn tới Phụ lục XIV. V5-057 dùng dự phòng V5-R062.

## 3. Câu hỏi (đã làm)

- Quy tắc soạn câu hỏi như v4 mục 3:
  - `xu_phat`: tình huống một người hoặc tổ chức thực hiện hành vi ở quy định gốc, hỏi theo một khuôn cố định: "… bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?".
  - `khac`: câu hỏi tự nhiên mà quy định gốc trả lời.
- Không nêu số hiệu điều, khoản, điểm. Không chép quá 7 từ liên tiếp từ quy định gốc (`check_questions`: 0 lỗi).
- Câu hỏi được cố định trước khi gán nhãn.
- Có 1 câu được sửa khi gán nhãn, trước mọi lần chạy hệ thống: D5-002 (câu dev). Tình huống cũ thuộc điểm c khoản 5 Điều 7 NĐ 168, không phải quy định gốc. Câu cũ được lưu trong trường `revised`.
- Câu hỏi và nhãn nháp được chuẩn bị với sự hỗ trợ của công cụ AI.

## 4. Nhãn

**Đã làm.** Nhãn nháp trong `gold.json` (88 câu, 112 node). Tầng được tính theo quy tắc thống nhất của bộ 122 câu.

Quy tắc phạm vi nhãn như v4 mục 4, gồm cả hai sửa đổi ngày 10/12/2026:

- `xu_phat` tính hành vi và mức phạt, hình thức bổ sung, trừ điểm, biện pháp khắc phục (kể cả Điều 47 khoản 5), và tạm giữ theo danh sách ở Điều 48 khi danh sách nêu đúng điểm hoặc khoản áp dụng.
- Không tính thẩm quyền, tình tiết không có trong câu hỏi (gây tai nạn…), câu loại trừ của hành vi khác, và quy tắc chủ xe đồng thời là người lái khi tình huống không nêu.
- Quy định chỉ dẫn chiếu: tính node đích khi cần nội dung của nó để trả lời đủ. Nếu câu hỏi chỉ hỏi "theo quy định nào" thì node nguồn là đủ.
- Nhãn chỉ gồm quy định trong văn bản của câu hỏi.

**Sẽ làm, theo đúng thứ tự:**

1. **Gán nhãn mù**: tác giả tự gán nhãn 15 câu test trong `blind_labelling.md` **trước khi** mở `gold.json` hoặc `review.md`. Có 6 câu `xu_phat` và 9 câu `khac`, chọn theo thứ tự SHA-256 của `v5-blind|<mã>` trong từng tầng: V5-002, 004, 007, 020, 024, 028, 031, 039, 046, 054, 058, 065, 068, 072, 075. Mức đồng thuận được tính theo node và theo câu (trùng khớp hoàn toàn), ghi vào `blind_agreement.json` trước khi đối chiếu.
2. **Duyệt**: tác giả duyệt toàn bộ 88 câu trong `review.md` và quyết định nhãn cuối, gồm 4 câu đánh dấu ⚠:
   - D5-002: tình huống có thuộc điểm đ khoản 1 Điều 7 NĐ 168 không.
   - V5-018: có tính thêm điểm c khoản 7 Điều 6 (dừng xe trên cao tốc) không.
   - V5-022: có tính Điều 53 khoản 4 NĐ 168 không (xử phạt về thiết bị ghi hình khoang chở khách có hiệu lực từ 01/01/2029).
   - V5-043: có tính cả Điều 23 khoản 2 và Điều 26 khoản 2 TT 108 không.
   
   Mọi sửa đổi quy tắc trong lúc duyệt được ghi thành mục "Sửa đổi" ở cuối văn bản này, kèm ngày, và áp dụng thống nhất cho cả 88 câu.
3. **Chốt nhãn**: đặt `label_status` thành đã duyệt, chạy lại `build_reference`, rồi **commit nhãn trước lần chạy test đầu tiên**. Sau đó không sửa nhãn test nữa.
4. **Gộp bộ**: gộp thành `reference_questions_dev_40.json` (30 + 10) và `reference_questions_test_200.json` (122 + 78), có `sources_sha256`. Mã câu, tầng và nhãn giữ nguyên.

Không ai xem kết quả hệ thống trên câu V5- hay D5- trước bước 3.

## 5. Tinh chỉnh trên dev và chạy test

**Các thay đổi đã có trước văn bản này.** Hai thay đổi được phát hiện khi đọc lại mã, không phải từ kết quả test, và áp dụng cho mọi lần chạy:

- sửa thứ tự luật nhãn cạnh (`scripts/struckg/edges.py`, phiên bản 4; 3 cạnh NĐ 168 đổi nhãn);
- sửa lỗi khối xác thực văn bản hợp nhất (`scripts/legal_extractor/structure.py`; cần dựng lại chỉ mục).

**Các bước:**

1. **Kiểm tra lại 122 câu.** Sau khi dựng lại chỉ mục, chạy 122 câu với cấu hình hiện tại vào thư mục riêng và so từng câu với kết quả đã lưu. Mục đích duy nhất là đo tác động của hai bản sửa ở trên, không dùng để chọn cấu hình. Báo cáo là hậu kiểm.
2. **Tinh chỉnh chỉ trên dev 40 câu**, sau khi chốt nhãn. Được thử các ứng viên dưới đây và chọn theo coverage@1000w trên dev. Dừng khi đã thử hết các ứng viên; không thêm ứng viên mới dựa trên kết quả dev mà không ghi thành mục "Sửa đổi".
   - **Giữ nguyên** cấu hình hiện tại `struckg|point|full`. Đây là mặc định nếu không ứng viên nào tốt hơn rõ rệt.
   - **Không đi cạnh ngược nhãn `other`.** Ý tưởng có một phần đến từ thống kê nhãn của bộ 122 câu: 0/59 câu `khac` cần dẫn chiếu ngược. Phải ghi rõ nguồn gốc này khi báo cáo.
   - **Mở rộng mẫu nhận diện câu hỏi thẩm quyền** (`COMPETENCE_QUERY`). Lý do: mẫu hiện tại bỏ sót kiểu câu "… có được áp dụng …", phát hiện khi rà nhãn cạnh trên dev.
   - **`no_forward`**: không đi dẫn chiếu xuôi. Biến thể này đã tốt hơn `full` trên dev v3, test v3 và v4.
3. **Đóng băng.** Commit mã và cấu hình đã chọn, ghi commit vào văn bản này.
4. **Chạy test 200 câu một lần.** Chạy tất cả hệ thống và mọi biến thể ablation bằng `compare_strucchunk_legal_kg.py`.
   - Hệ thống so sánh: Naive `legal_kg|naive100w|dense|base`; StrucChunk `strucchunk|article|hybrid|plain`; Legal KG `legal_kg|point|dense|combined`; StrucKG theo cấu hình đã đóng băng.
   - Nếu cấu hình được chọn khác `struckg|point|full`, báo cáo cả hai.

## 6. Thước đo và báo cáo

- Thước đo chính: coverage@1000w. Phụ: complete@1000w, coverage@500w và coverage@2000w.
- Bootstrap ghép cặp 2000 lần, seed 20261207, tính hiệu số StrucKG − từng baseline.
- Báo cáo đầy đủ bất kể kết quả, theo các nhóm:
  - 122 câu (hậu kiểm);
  - **78 câu mới (kết quả chính để kiểm chứng)**;
  - 200 câu;
  - từng tầng `xu_phat` / `khac`;
  - 6 văn bản mới (30 câu).
- Nếu kết luận trên 78 câu mới khác kết luận trên 122 câu, phải nêu rõ sự khác biệt.
- Báo cáo mức đồng thuận gán nhãn mù và các câu tác giả sửa nhãn khi duyệt.
- **Hạn chế đã biết**, phải nêu trong báo cáo:
  - Nhãn chỉ trong văn bản của câu hỏi; không có cạnh giữa các văn bản.
  - Đích dẫn chiếu là cả một điều thì bị bỏ qua.
  - Điều 47 khoản 3 NĐ 168 (quy tắc chủ xe đồng thời là người lái) mang nhãn `procedure`, nên không bao giờ được đi theo.
  - Luật nhãn cạnh được xây theo văn phong NĐ 168.

## Sửa đổi

### Sửa đổi 1 (18/12/2026, trước mọi lần chạy trên dev 40): cách cài đặt ứng viên và quy tắc chọn

Ghi sau khi chạy lại 122 câu (bước 1 mục 5) và trước khi chạy bất kỳ cấu hình nào trên dev 40. Không thêm ứng viên; chỉ chốt chi tiết mà mục 5 chưa ghi.

**Cài đặt.** Mỗi ứng viên là một biến thể của `struckg|point|full`, chỉ đổi đúng một yếu tố, và được thêm vào danh sách biến thể ablation (`scripts/struckg/method.py`):

- `no_other_reverse`: chính sách cạnh ngược `filtered` nhưng bỏ nhãn `other` khỏi tập luôn đi theo; các nhãn khác và bước 2 giữ nguyên.
- `wide_competence`: cạnh `competence` được đi theo khi câu hỏi khớp mẫu hiện tại **hoặc** nêu một chức danh có thẩm quyền xử phạt/áp dụng biện pháp: `Đội trưởng`, `Trưởng phòng`, `Trưởng trạm`, `Trạm trưởng`, `Chánh thanh tra`, `Thanh tra viên`, `Cục trưởng`, `Giám đốc Công an`, `Trưởng đoàn`, **hoặc** chứa `có (được )?quyền`. Mẫu này rút từ câu dev SC-016 ("Đội trưởng … có được áp dụng …") và danh sách chức danh trong các điều thẩm quyền của NĐ 168; không xem kết quả hệ thống khi lập.
- `no_forward`: biến thể có sẵn, không đi dẫn chiếu xuôi.

Không thử tổ hợp các ứng viên.

**Quy tắc chọn ("tốt hơn rõ rệt").** Trên dev 40, với mỗi ứng viên tính hiệu số ghép cặp coverage@1000w so với `full` (bootstrap 2000 lần, seed 20261207). Một ứng viên được coi là tốt hơn rõ rệt khi **cả hai** điều kiện sau đúng:

1. hiệu số ≥ +0.010;
2. cận dưới KTC 95% > 0.

Nếu không ứng viên nào đạt, giữ `full`. Nếu nhiều ứng viên đạt, chọn ứng viên có hiệu số lớn nhất; nếu bằng nhau, chọn ứng viên có complete@1000w cao hơn, rồi tới ứng viên đơn giản hơn theo thứ tự `no_forward`, `no_other_reverse`, `wide_competence`. Mọi ứng viên vẫn được chạy và báo cáo trên test 200 như các biến thể ablation khác.

### Kết quả bước 2 (18/12/2026): giữ `struckg|point|full`

Chạy mọi hệ thống và biến thể trên dev 40 (`data/evaluation/ket_qua/comparison_dev_40.json`). Hiệu số coverage@1000w so với `full` (0.943; complete@1000w 0.925), bootstrap ghép cặp 2000 lần, seed 20261207:

| Ứng viên | coverage@1000w | Δ so với `full` | KTC 95% | Câu tốt hơn / kém hơn | Đạt quy tắc chọn |
|---|---:|---:|---|---|---|
| `no_forward` | 0.927 | −0.016 | [−0.043; 0.000] | 0 / 2 | không |
| `no_other_reverse` | 0.943 | 0.000 | [0.000; 0.000] | 0 / 0 | không |
| `wide_competence` | 0.943 | 0.000 | [0.000; 0.000] | 0 / 0 | không |

Không ứng viên nào đạt, nên cấu hình đóng băng là `struckg|point|full`, không đổi so với cấu hình chọn trên dev v3 của kho gốc. Ba ứng viên vẫn chạy và báo cáo trên test 200 như biến thể ablation.

### Đóng băng và chạy test (18/12/2026)

- Bước 3: mã và cấu hình đóng băng ở commit `8e08608` (cấu hình `struckg|point|full`).
- Bước 4: chạy test 200 câu một lần từ commit đó → `data/evaluation/ket_qua/comparison_200.json`. Phần 122 câu trong lần chạy này trùng từng câu với `comparison_122.json` (0 chênh lệch ở coverage@1000w và complete@1000w).
