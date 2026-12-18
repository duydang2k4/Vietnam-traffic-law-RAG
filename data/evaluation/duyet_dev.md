# Phiếu rà soát tập dev 30 câu sau khi chuyển sang kho 17/12/2026

Người duyệt: tác giả đồ án. **Trạng thái: đã duyệt đủ 6/6 mục (18/12/2026).** Bảng kiểm tra và phần đối chiếu văn bản được chuẩn bị với sự hỗ trợ của công cụ AI; tác giả đã tự tra cứu lại và đồng ý với các đề xuất.

- Nguồn: 30 câu dev của `data/ban_goc_20261210/evaluation/split_v3.json`, lấy từ `reference_questions_v3.json` (đã duyệt ngày 07/12/2026 trên kho gốc).
- Bản mới: `reference_questions_dev_30.json` và `cau_hoi_dev_30_noi_dung.csv`, tạo bằng `python -m scripts.reproduce questions` (`migrate_test_122.dev_questions`).
- Tập dev chưa được chạy trên kho mới. Việc rà soát chỉ dựa vào văn bản luật, không dựa vào kết quả của hệ thống nào.

## Cách kiểm tra

1. **Đoạn trích:** với mỗi quy định nhãn, so đoạn trích ở kho gốc với nút tương ứng ở kho mới, sau khi chuẩn hóa khoảng trắng.
2. **Dẫn chiếu tới quy định nhãn:** so các quy định dẫn chiếu tới quy định nhãn (hoặc tới khoản, điều chứa nó) giữa đồ thị cũ và mới. Mục đích là phát hiện quy định hậu quả mới thêm vào mà nhãn cũ chưa có.
3. **Câu hỏi:** tìm trong câu hỏi và vai trò bằng chứng các tên cơ quan hoặc cấp hành chính đã thay đổi, như cấp huyện hoặc Bộ GTVT.
4. **Tách biệt với bộ test:** không câu dev nào dùng chung điều gốc với câu nào trong bộ test 122 câu. Một số câu có chung điều đích, chủ yếu các điều hậu quả Điều 41 và 48 của NĐ 168.
5. **Đối chiếu văn bản công bố:** với 6 mục có khác biệt, đối chiếu thay đổi ghi trong phiếu với văn bản sửa đổi hoặc văn bản hợp nhất đã công bố.

Kết quả:
- 24 câu khớp nguyên văn mọi đoạn trích và không có thay đổi về dẫn chiếu.
- 6 câu có khác biệt, liệt kê bên dưới; cả 6 đã được duyệt.

Phân bố sau khi chuyển: 14 câu tầng xử phạt và 16 câu tầng quy định khác, tổng cộng 60 bằng chứng.

## Văn bản căn cứ

| Văn bản | Nội dung liên quan |
|---|---|
| Nghị định 238/2026/NĐ-CP (ban hành 26/6/2026, hiệu lực 15/8/2026) sửa đổi NĐ 168/2024 | Điều 1 chỉ sửa điểm i và điểm l khoản 3 Điều 3 NĐ 168, nên điểm c (buộc tái xuất phương tiện khỏi Việt Nam) giữ nguyên. Điều 14 sửa toàn bộ Điều 43 (thẩm quyền xử phạt của Công an nhân dân). |
| Nghị định 236/2026/NĐ-CP (hiệu lực 01/7/2026) sửa đổi NĐ 151/2024 | Sửa khoản 1 Điều 9 và một số điểm, khoản của Điều 10 (cơ sở dữ liệu về TTATGT đường bộ và CSDL chuyên ngành). |
| VBHN Luật Đường bộ số 144/2026/VBHN-LQ-VPQH (xác thực 23/9/2026) | Hợp nhất Luật 35/2024/QH15 với Luật 118/2025/QH15 và Luật 24/2026/QH16. Điều 68 và Điều 86 không có chú thích sửa đổi. |

## Câu hỏi thay đổi nhãn (2)

| Mã | Thay đổi trong kho mới | Quyết định | Duyệt |
|---|---|---|---|
| SC-016 | Câu hỏi cũ: Trưởng phòng Cảnh sát giao thông thuộc Công an cấp tỉnh có được áp dụng biện pháp buộc tái xuất phương tiện không? Bản gốc xếp chức danh này ở khoản 4 Điều 43 NĐ 168, chỉ được áp dụng biện pháp khắc phục "trừ điểm c, điểm d khoản 3 Điều 3", nên đáp án cũ là **không**. Sau NĐ 238/2026, chức danh này thuộc khoản 5 Điều 43 (phạt tiền đến 60.000.000 đồng); điểm đ khoản 5 cho áp dụng **mọi** biện pháp ở khoản 3 Điều 3, kể cả điểm c. Trong Điều 43 mới, ngoại lệ chỉ còn "trừ điểm c khoản 3 Điều 3", áp dụng cho Thủ trưởng CSCĐ cấp đại đội, cấp tiểu đoàn, Trưởng đồn, Trưởng trạm, Đội trưởng. | **Đổi chức danh, giữ đáp án.** Câu hỏi mới: "Đội trưởng thuộc Phòng Cảnh sát giao thông Công an cấp tỉnh có được áp dụng biện pháp buộc tái xuất phương tiện khỏi Việt Nam không?" Đáp án: **không**. Bằng chứng: điểm quy định áp dụng biện pháp khắc phục hậu quả ("trừ điểm c khoản 3 Điều 3") của khoản Điều 43 có chức danh Đội trưởng + điểm c khoản 3 Điều 3 NĐ 168. Lý do: giữ kiểu suy luận về ngoại lệ mà câu gốc kiểm tra; nếu chỉ đổi đáp án thành "có", hệ thống bỏ qua ngoại lệ vẫn trả lời đúng. | [x] |
| SC-085 | Câu hỏi cũ: "Theo bản gốc Nghị định 168/2024, … Trưởng Công an cấp huyện được phạt tiền tối đa bao nhiêu?" Kho mới không còn bản gốc và cũng không còn chức danh cấp huyện. Sau NĐ 238/2026, khoản 4 Điều 43 là Trưởng Công an cấp xã; điểm b: "Phạt tiền đến 37.500.000 đồng". | **Viết lại câu hỏi.** Câu hỏi mới: "Đối với một hành vi vi phạm giao thông đường bộ của cá nhân, Trưởng Công an cấp xã được phạt tiền tối đa bao nhiêu?" Đáp án: **37.500.000 đồng**. Bằng chứng: điểm b khoản 4 Điều 43 NĐ 168. Giữ cụm "một hành vi … của cá nhân" vì mức thẩm quyền tính cho cá nhân (tổ chức gấp đôi); nếu kho có nút quy định nguyên tắc này thì thêm làm bằng chứng phụ. Giữ đúng chức danh "Trưởng Công an cấp xã" vì Chủ tịch UBND cấp xã (Điều 42 mới) cũng phạt đến 37.500.000 đồng. | [x] |

## Đoạn trích đổi nhưng không ảnh hưởng nhãn (4)

| Mã | Thay đổi | Quyết định | Duyệt | Ghi chú |
|---|---|---|---|---|
| SC-074 | Điểm a khoản 3 Điều 10 NĐ 151: danh sách cơ sở dữ liệu của Bộ Công an đổi một số mục (tách CSDL sát hạch và CSDL đào tạo, thêm CSDL xe nước ngoài, bỏ CSDL người điều khiển trong CAND). CSDL đăng ký xe cơ giới (trừ xe quân sự) mà câu hỏi nêu vẫn thuộc Bộ Công an. Khoản 2 Điều 13 không đổi. | Giữ | [x] | Thay đổi đến từ NĐ 236/2026. Danh sách mới vẫn giao Bộ Công an CSDL đăng ký, quản lý xe cơ giới, xe máy chuyên dùng (trừ xe quân sự); CSDL sát hạch, cấp GPLX và CSDL đào tạo lái xe (trong CAND) là hai mục riêng; có thêm CSDL xe cơ giới nước ngoài do người nước ngoài điều khiển. Các nguồn tin về NĐ 236 không nêu việc sửa Điều 13. |
| SC-029 | Khoản 4 Điều 68 VBHN 49: "hoá" đổi thành "hóa". | Giữ | [x] | Chỉ đổi kiểu bỏ dấu. Trong VBHN 144/2026, khoản 4 Điều 68 viết "hàng hóa", không có chú thích sửa đổi. |
| SC-088 | Khoản 5 Điều 3 VBHN 74: đoạn trích thêm số thứ tự "5." ở đầu khoản. | Giữ | [x] | Chỉ khác về định dạng, lời văn không đổi. Duyệt dựa trên phép so đoạn trích; chưa xác định được VBHN 74 trên nguồn công khai. |
| SC-071 | Khoản 2 Điều 86 VBHN 49 là khoản cuối của Luật. Bộ trích xuất gán nhầm một đoạn trống và bảng chữ ký của văn bản hợp nhất vào khoản này. Hai khối này không có chữ nên đã bị bỏ khỏi bằng chứng; nội dung khoản không đổi. | Giữ | [x] | Khớp cấu trúc Luật Đường bộ: Điều 86 là điều cuối, ngay sau là khối "Xác thực văn bản hợp nhất" của Văn phòng Quốc hội. Trong VBHN 144/2026, Điều 86 không có chú thích sửa đổi riêng. |

## Việc cần làm tiếp

1. **Đã làm (18/12/2026):** bằng chứng là điểm đ khoản 3 Điều 43 ("Trưởng đồn Công an, Thủ trưởng đơn vị Cảnh sát cơ động cấp tiểu đoàn, Trưởng trạm, Đội trưởng"; "trừ điểm c khoản 3 Điều 3") và điểm c khoản 3 Điều 3. Khoản 3 ghi "Đội trưởng" không kèm đơn vị; Điều 43 không có khoản nào khác nêu chức danh này. **SC-016:** trong kho mới, xác định đúng số khoản và chữ cái của điểm "trừ điểm c khoản 3 Điều 3" ứng với chức danh Đội trưởng trong Điều 43, rồi cập nhật bằng chứng, câu hỏi và đáp án trong `reference_questions_dev_30.json` và `cau_hoi_dev_30_noi_dung.csv`.
2. **Đã làm (18/12/2026):** thêm khoản 2 Điều 45 NĐ 168 (thẩm quyền tính cho một hành vi của cá nhân; tổ chức gấp 02 lần), cùng nút bộ test dùng cho V4-042. **SC-085:** cập nhật câu hỏi, đáp án; tìm nút quy định thẩm quyền phạt tiền tính cho cá nhân (tổ chức gấp đôi) và thêm làm bằng chứng phụ nếu có.
3. **Bộ trích xuất:** bỏ khối xác thực/chữ ký ở cuối văn bản hợp nhất (lỗi phát hiện ở SC-071), rồi kiểm tra các văn bản hợp nhất khác có cùng lỗi không. *Kiểm tra 18/12/2026:* StrucChunk không chứa chữ của khối này. Trong Legal KG, 2/6643 đơn vị cấp điểm bị nối thêm khoảng 20 từ của khối xác thực: khoản 2 Điều 86 VBHN 49 và khoản 7 Điều 89 VBHN 55; hai chunk StrucChunk tương ứng cũng chứa chữ này. **Đã sửa (18/12/2026):** bộ trích xuất nhận dòng "XÁC THỰC VĂN BẢN HỢP NHẤT" là bảng chữ ký và xếp khối này vào phần kết (`SIGNATURE` trong `scripts/legal_extractor/structure.py`). Chỉ VBHN 49 và VBHN 55 thay đổi; VBHN của các bộ ký "BỘ TRƯỞNG" đã được nhận đúng từ trước.
4. **Phiên bản VBHN Luật Đường bộ:** xác định "VBHN 49" trong kho là bản nào. *Kiểm tra 18/12/2026:* tệp `vbhn_49_vbhn_vpqh.docx` là 49/VBHN-VPQH, xác thực ngày 17/3/2026. Bản này hợp nhất Luật 35/2024 với Luật 118/2025, **chưa có Luật 24/2026**. *Quyết định của tác giả:* Luật 24/2026/QH16 có hiệu lực từ 01/03/2027, sau mốc 17/12/2026 của kho, nên giữ VBHN 49 và không dùng VBHN 144/2026. Nếu có trước VBHN 144/2026, cập nhật kho và kiểm tra lại các câu (dev và test) dùng Luật Đường bộ, nhất là các điều 8–42 có chú thích sửa đổi theo Luật 118/2025.

## Giới hạn của cách kiểm tra

- Phép kiểm tra không phát hiện được trường hợp một văn bản *khác* trong kho mới chứa quy định tương đương, như SC-060 và SC-063 của bộ test.
- Phép kiểm tra cũng không phát hiện được thay đổi ở quy định không có dẫn chiếu tới quy định nhãn.
- Nội dung NĐ 236/2026 và NĐ 238/2026 được đối chiếu qua bản sao và tin công bố trên trang công khai, chưa đối chiếu với bản Công báo.
- Chưa đối chiếu được nguyên văn khoản 4 Điều 43 bản gốc NĐ 168; phần mô tả bản gốc dựa vào nhãn đã duyệt ngày 07/12/2026.