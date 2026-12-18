# Bộ câu hỏi v5: thêm 10 câu dev và 78 câu test (18/12/2026)

Mục tiêu là nâng tập dev từ 30 lên 40 câu và bộ test từ 122 lên 200 câu trên kho 14 DOCX ngày 17/12/2026. Lý do:

- phủ 6 văn bản chưa có câu hỏi nào: VBHN 58 (NĐ 158), VBHN 65 (NĐ 165), TT 108/2026, VBHN 41 (TT 79), VBHN 27 (TT 14), VBHN 26 (TT 12);
- thu hẹp khoảng tin cậy, nhất là ở tầng `khac`.

Kế hoạch các bước còn lại (duyệt nhãn, tinh chỉnh, chạy, báo cáo) được đăng ký trước trong [`preregistration.md`](preregistration.md), lập ngày 18/12/2026 sau khi đã soạn câu hỏi và nhãn nháp.

Bộ 122 và tập 30 giữ nguyên. 78 câu test mới là phần duy nhất chưa ai thấy kết quả hệ thống. Vì vậy khi báo cáo cần tách riêng ba nhóm: 122 câu, 78 câu mới, và 200 câu.

## Quy trình

| Bước | Lệnh / tệp | Ghi chú |
|---|---|---|
| 1. Lấy mẫu quy định gốc | `python -m scripts.evaluation.scenario_v5.sample_seeds` → `seeds.json` | seed `v5-2026-12-18`. Không đọc dẫn chiếu hay đồ thị. Thay thế ghi trong `REPLACED` của script |
| 2. Soạn câu hỏi | `questions_draft.json` | cố định trước khi gán nhãn |
| 3. Kiểm tra câu hỏi, phiếu mù | `python -m scripts.evaluation.scenario_v5.check_questions` → `blind_labelling.md` | không nêu số hiệu; không chép quá 7 từ liên tiếp |
| 4. Nhãn nháp | `gold.json` | quy tắc nhãn như bộ 122 câu |
| 5. Kiểm tra nhãn, phiếu duyệt | `python -m scripts.evaluation.scenario_v5.build_reference` → `review.md`, `reference_questions_v5.json` | |
| 6. Tác giả gán nhãn mù 15 câu, rồi duyệt 88 câu | `blind_labelling.md`, `review.md` | xong 18/12/2026 |
| 7. Áp quyết định duyệt, độ đồng thuận mù | `gold.json`, `questions_draft.json`; `python -m scripts.evaluation.scenario_v5.blind_agreement` → `blind_agreement.json` | `label_status` = `author_reviewed_2026-12-18` |
| 8. Gộp vào dev 40 / test 200 | `python -m scripts.evaluation.scenario_v5.merge_sets` (cũng chạy trong `reproduce questions`) → `../reference_questions_dev_40.json`, `../reference_questions_test_200.json` | xong 18/12/2026 |

### Lấy mẫu

Đơn vị lấy mẫu là đơn vị lá trong các điều (điểm, hoặc khoản không có điểm). Không lấy:

- phụ lục;
- điều hiệu lực, thi hành, tổ chức thực hiện, sửa đổi văn bản khác;
- đơn vị chỉ còn dòng "(Đã bị bãi bỏ)".

Mỗi điều góp tối đa 1 quy định gốc. Riêng tầng `xu_phat` ở test được góp tối đa 2.

| Phần | `xu_phat` | `khac` |
|---|---:|---|
| Dev 10 | 2 | VBHN 58: 2; VBHN 65: 2; TT 108, VBHN 41, VBHN 27, VBHN 26: mỗi văn bản 1 |
| Test 78 | 30 | 6 văn bản mới: mỗi văn bản 5; VBHN 49, VBHN 55: mỗi văn bản 4; NĐ 151, NĐ 94: mỗi văn bản 3; NĐ 168 ngoài điều xử phạt: 2; VBHN 74, TT 65: mỗi văn bản 1 |

Tầng `xu_phat` gồm các đơn vị hành vi ("Phạt tiền…/Phạt cảnh cáo…") trong điều "Xử phạt…" của NĐ 168. Phần còn lại thuộc tầng `khac`.

Ràng buộc với bộ cũ:

- Được phép lấy những điều và nhãn đã có trong bộ 122/30.
- Không lấy đơn vị đã là quy định gốc của một câu cũ. Câu `xu_phat` dùng chung khuôn hỏi, nên nếu lấy thì sẽ trùng câu cũ.
- Giữ dev và test tách nhau theo điều: dev mới không lấy điều gốc của 122 câu test; test mới không lấy điều gốc của 40 câu dev, kể cả điều của các quy định dự phòng dev.

Thay thế: V5-057 ban đầu là khoản 4 Điều 16 VBHN 26, nhưng câu trả lời nằm ở Luật TTATGTĐB, một văn bản khác. Quy định dự phòng V5-R061 bị bỏ qua vì chỉ dẫn tới Phụ lục XIV. Cuối cùng V5-057 dùng V5-R062. Bộ chấm điểm chỉ chấm bằng chứng trong văn bản của câu hỏi, nên câu cần văn bản khác hoặc cần phụ lục phải thay.

### Câu hỏi và nhãn

- Khuôn câu hỏi `xu_phat` giống v4: "… bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?".
- Đã sửa D5-002 (câu dev) khi gán nhãn, trước mọi lần chạy hệ thống. Lý do: tình huống cũ thuộc điểm c khoản 5 Điều 7, không phải quy định gốc. Câu cũ vẫn ghi trong trường `revised`.
- Câu hỏi và nhãn nháp được chuẩn bị với sự hỗ trợ của công cụ AI. Tác giả duyệt và quyết định nhãn cuối.
- Nhãn nháp: 88 câu, 112 node. Sau khi tác giả duyệt: 114 node.
- 4 câu cần tác giả quyết, quyết định ghi trong trường `decision` của `gold.json`:
  - D5-002: Điều 22 Luật TTATGTĐB chỉ có ba quy tắc nhường đường tại nơi giao nhau, đều thuộc điểm c, d khoản 6 Điều 7. Nhãn đổi từ điểm đ khoản 1 sang điểm d khoản 6 + điểm a khoản 13; câu hỏi sửa lời cho rõ xe đến từ bên phải. Quy định gốc của mẫu (7.1.đ) giữ nguyên trong `seeds.json`.
  - V5-018: thêm điểm c khoản 7 và điểm c khoản 16 Điều 6 (dừng xe sai nơi trên cao tốc là hành vi thứ hai).
  - V5-022: giữ cả hai nhãn; câu hỏi thêm mốc "tháng 12/2026".
  - V5-043: chỉ tính khoản 2 Điều 23 TT 108; khoản 2 Điều 26 (hồ sơ lưu trữ) chuyển sang loại trừ.
- Theo góp ý khi duyệt, sửa lời V5-008, V5-015, V5-034 (nhãn không đổi). Mọi câu sửa đều ghi câu cũ, ngày và lý do trong trường `revised`; không câu nào thuộc phiếu mù.
- Phiếu mù gồm 15 câu test (6 `xu_phat`, 9 `khac`), chọn theo thứ tự SHA-256 của `v5-blind|<mã>`. Phải làm phiếu mù trước khi đọc `gold.json` hoặc `review.md`.
- Độ đồng thuận mù (đơn vị so là quy định lá, `blind_agreement.json`): 12/15 câu khớp hoàn toàn; 26/29 đơn vị nhãn trùng, độ chính xác 1,00, độ phủ 0,90 (0,97 nếu tính cả hai nhãn tác giả ghi là phân vân). Ba đơn vị thiếu đều là nhãn hệ quả: tạm giữ phương tiện ở khoản 1 Điều 48 (V5-002, V5-007; tác giả đã ghi phân vân) và buộc dỡ phần hàng vượt kích thước ở điểm c khoản 5 Điều 47 (V5-020). Khi duyệt, tác giả giữ cả ba nhãn theo quy tắc sửa đổi ngày 10/12/2026; nhãn 15 câu này không đổi.

### Sau khi duyệt

1. Gộp câu đã duyệt vào bộ dev 40 câu và test 200 câu.
2. Tinh chỉnh chỉ trên dev 40 câu.
3. Đóng băng mã, rồi chạy test 200 câu **một lần**.
4. Báo cáo kết quả trên 122 câu, 78 câu, 200 câu, theo từng tầng, và trên 6 văn bản mới.

Không ai xem kết quả hệ thống trên các câu V5- trước khi chốt nhãn.
