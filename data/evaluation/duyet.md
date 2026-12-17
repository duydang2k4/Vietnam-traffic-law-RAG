# Phiếu rà soát nhãn hậu kiểm ngày 17/12/2026

Người duyệt: tác giả đồ án, ngày 17/12/2026. Tác giả đã đọc cả 24 câu và không sửa gì. Bảng kiểm tra bên dưới được chuẩn bị với sự hỗ trợ của công cụ AI.

Việc rà soát diễn ra **sau** lần chạy `comparison_122.json`. Để không chỉnh nhãn theo kết quả, chỉ xét văn bản luật: bằng chứng có đúng, đủ và còn hiệu lực trong bản 17/12 không. Không xem hệ thống nào đúng hay sai ở từng câu khi quyết định.

Phạm vi: 24 câu có nguy cơ sai sau khi đổi nguồn. 98 câu còn lại không cần đọc lại: 7 câu chỉ khác chính tả hoặc thuật ngữ trong trích đoạn, 91 câu có trích đoạn bằng chứng khớp nguyên văn với bản mới (3 câu trong số này nằm ở mục trùng lặp bên dưới). Script `refresh_122.py` đã kiểm tra mọi bằng chứng tồn tại, không phải quy định đã bãi bỏ và giữ đúng tầng.

**Kết quả: giữ nguyên nhãn của cả 24 câu.** Không sửa câu hỏi, bằng chứng hay vai trò nào so với bản do `refresh_122.py` (nay là `migrate_test_122.py`) tạo ra.

## Câu viết lại (8)

| Mã | Căn cứ trong bản mới | Kiểm tra | Quyết định |
|---|---|---|---|
| SC-020 | NĐ 151, k14 Đ11 và k10 Đ12 | K14 Đ11 có số GPLX, địa điểm sát hạch, ngày cấp/đổi. K10 Đ12 dẫn nguồn là CSDL sát hạch do Bộ Công an quản lý. Vẫn là dẫn chiếu xuôi (F). | Giữ |
| SC-026 | NĐ 168, điểm b k1 Đ44 | Giám đốc Khu QLĐB phạt tiền đến 37,5 triệu. Câu hỏi giới hạn ở "hạn mức ghi cho chức danh" nên không cần k2 Đ45. | Giữ |
| SC-055 | NĐ 168, điểm a k6, điểm b k13 Đ21, điểm c k5 Đ47 | Vượt 70% thuộc "trên 50% đến 100%": phạt 5–7 triệu, trừ 4 điểm, buộc hạ phần hàng quá tải. Đ21 không có tước GPLX cho hành vi này. | Giữ |
| SC-059 | NĐ 168, điểm d k2 Đ44 và điểm a k3 Đ3 | Giám đốc Sở Xây dựng áp dụng các biện pháp ở k3 Đ3, gồm buộc khôi phục tình trạng ban đầu. | Giữ |
| SC-070 | NĐ 168, điểm đ k2 Đ42 và điểm c k3 Đ3 | Chủ tịch UBND cấp tỉnh áp dụng các biện pháp ở k3 Đ3, gồm buộc tái xuất. | Giữ |
| V4-038 | VBHN 55, k3 Đ10 | Trẻ dưới 10 tuổi và dưới 1,35 m không ngồi cùng hàng ghế lái. Câu hỏi đã nêu rõ xe hai hàng ghế, không kinh doanh vận tải, nên cả hai ngoại lệ đều không áp dụng. | Giữ |
| V4-042 | NĐ 168, điểm a, b, c k3 Đ44 và k2 Đ45 | Điểm d k3 là biện pháp khắc phục, không phải hình thức xử phạt, nên loại là đúng. K2 Đ45 cho mức tổ chức gấp 2 (150 triệu). | Giữ |
| V4-055 | VBHN 74, điểm a k3 Đ10 | Cục Đường bộ Việt Nam đối với quốc lộ thuộc Bộ Xây dựng. Giữ cấu trúc nhãn như bản v4 đã duyệt (không thêm k2). | Giữ |

## Cập nhật mô tả bằng chứng (3)

| Mã | Thay đổi | Quyết định |
|---|---|---|
| SC-028 | K2 Đ82 VBHN 49: Bộ GTVT đổi thành Bộ Xây dựng. Câu hỏi nêu Luật 35/2024 và VBHN 49 là bản hợp nhất của luật này. | Giữ |
| SC-062 | Điểm h k5 Đ42 VBHN 55: Bộ trưởng Bộ GTVT đổi thành Bộ trưởng Bộ Xây dựng. Điểm c k5 Đ39 vẫn dẫn tới điểm h. | Giữ |
| V4-046 | Đ12 NĐ 151: điểm b k1 thêm CSDL thanh toán điện tử; điểm a k2 đổi thành CSDL đào tạo lái xe do Bộ Xây dựng quản lý. Điểm a k5 vẫn dẫn tới các điểm này. | Giữ |

## Văn bản đích có thay đổi (10)

| Mã | Thay đổi trong bản mới | Có quy định mới thuộc đáp án không | Quyết định |
|---|---|---|---|
| SC-002 | Điểm h k3 Đ47 thêm Đ20, Đ21 và k9a Đ32 | Không. K9a chỉ áp dụng cho xe đầu kéo và xe vận tải nội bộ, không phải xe cứu thương. | Giữ |
| SC-065 | Như SC-002 | Không, cùng lý do. | Giữ |
| SC-031 | Điểm l k19 Đ32 thêm k9a và các thiết bị giám sát | Không. Biện pháp cho điểm o k7 không đổi. | Giữ |
| SC-032 | Như SC-031 | Không. | Giữ |
| SC-038 | K11 và điểm d k13 Đ26 thêm điểm l k7 (camera khoang khách) | Không. Hành vi được hỏi vẫn là điểm a k7. | Giữ |
| SC-058 | Điểm a k1 Đ48 bỏ điểm g k5 Đ6 | Không. Vẫn có k12 và k14 Đ6. | Giữ |
| SC-061 | K13 Đ11 thêm "tình trạng cơ xương khớp" | Không. Nguồn ở k9 Đ12 không đổi. | Giữ |
| V4-001 | Điểm đ k8 Đ21 bỏ "phải chằng buộc mà", thêm hàng rời trên xe không thành thùng | Không. Hành vi không chằng buộc vẫn thuộc điểm đ; trừ 4 điểm và điểm h k5 Đ47 không đổi. | Giữ |
| V4-016 | Điểm c k13 Đ26 thêm điểm k k7 (camera khoang khách) | Không. Câu hỏi về camera người lái, vẫn là điểm g k7, k12 và điểm c k13. | Giữ |
| V4-020 | Điểm c k5 Đ47 bỏ "tại nơi phát hiện vi phạm" | Không. Câu hỏi không hỏi địa điểm. | Giữ |

## Bằng chứng trùng ở văn bản khác (4)

So khớp 12 từ liên tiếp cho thấy ít nhất một nửa đoạn bằng chứng xuất hiện ở văn bản khác. Bộ chấm điểm chỉ tính bằng chứng trong văn bản của câu hỏi, nên giữ nhãn một văn bản cho cả bốn câu.

| Mã | Đoạn trùng | Là đáp án thay thế? | Quyết định |
|---|---|---|---|
| SC-063 | VBHN 41 (thông tư đăng ký xe), khoản 7: người đứng tên tiếp tục chịu trách nhiệm của chủ xe khi chưa thu hồi | **Có.** Một mình đoạn này trả lời được câu hỏi. | Giữ, ghi vào hạn chế |
| SC-060 | VBHN 65, k2: nút giao đấu nối tuân thủ quy chuẩn, phù hợp cấp đường | **Một phần.** Trùng với điểm a, không có yêu cầu riêng cho cao tốc. | Giữ, ghi vào hạn chế |
| SC-048 | VBHN 58, k8: xe đưa đón học sinh thực hiện theo NĐ 151 | Không. Đây là câu dẫn chiếu, không nêu mức phạt hay trừ điểm. | Giữ |
| V4-046 | VBHN 55 và 49: danh mục "CSDL về hành trình, hình ảnh người lái" | Không. Đây là danh mục CSDL, không phải nguồn thu thập thông tin xử lý vi phạm. | Giữ |

Hệ quả: ở SC-063 và có thể cả SC-060, một hệ thống lấy đúng đoạn ở văn bản khác vẫn bị chấm 0. Hạn chế này ảnh hưởng tới mọi hệ thống, nhiều nhất là các baseline. So với bộ gốc, coverage@1000w của StrucChunk ở SC-060 giảm từ 1,0 xuống 0, Naive 100 từ giảm từ 1,0 xuống 0,31; ở SC-063, Legal KG giảm từ 1,0 xuống 0 và StrucChunk từ 0,5 xuống 0. Riêng StrucKG chỉ giảm nhẹ ở SC-060 (1,0 xuống 0,89).
