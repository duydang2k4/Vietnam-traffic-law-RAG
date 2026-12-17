# Bộ 122 câu trên nguồn ngày 17/12/2026

Dùng [JSON](reference_questions_test_122.json) để đánh giá và [CSV](cau_hoi_test_122_noi_dung.csv) để đọc câu hỏi kèm trích đoạn. Bản này là hậu kiểm sau khi đổi nguồn. 24 câu có nguy cơ sai đã được rà soát sau lần chạy và giữ nguyên nhãn, xem [phiếu rà soát](duyet.md). Bộ đã duyệt ngày 10/12 và các phiếu v3, v4 ở thư mục cha được giữ nguyên.

## Thay đổi

Giữ mã câu, thứ tự, loại và tầng của toàn bộ 122 câu (62 v3, 60 v4, 63 xử phạt và 59 khác). Giữ cách hỏi của 114 câu. Trong 28 câu có đoạn trích khác, 8 câu đổi cách hỏi, 3 câu cập nhật mô tả căn cứ, 10 câu được rà lại phạm vi và 7 câu chỉ thay thuật ngữ hoặc chính tả trong trích đoạn. Xem [đối chiếu trước khi sửa](../../../docs/doi_chieu_122_raw_20261217.md).

| Mã | Quyết định | Căn cứ trong bộ mới |
|---|---|---|
| SC-020 | Hỏi nhóm thông tin sát hạch và nguồn cung cấp dữ liệu. Bỏ sáu mục cũ và dùng hai mục mới. | NĐ 151, khoản 14 Điều 11 và khoản 10 Điều 12 |
| SC-026 | Hỏi hạn mức phạt tiền ghi cho Giám đốc Khu Quản lý đường bộ. | NĐ 168, điểm b khoản 1 Điều 44 |
| SC-055 | Bỏ yêu cầu xác định nơi hạ tải. | NĐ 168, Điều 21 và điểm c khoản 5 Điều 47 |
| SC-059 | Đổi chủ thể sang Giám đốc Sở Xây dựng và đổi điểm đ thành điểm d. | NĐ 168, điểm d khoản 2 Điều 44 và điểm a khoản 3 Điều 3 |
| SC-070 | Bỏ mốc bản gốc, hỏi về cấp tỉnh và cập nhật căn cứ khắc phục hậu quả. | NĐ 168, điểm đ khoản 2 Điều 42 và điểm c khoản 3 Điều 3 |
| V4-038 | Chỉ rõ xe gia đình hai hàng ghế, không kinh doanh vận tải. | VBHN 55, khoản 3 Điều 10 |
| V4-042 | Hỏi về Cục trưởng Cục Đường bộ Việt Nam. Bỏ mục tịch thu và nêu rõ cần mức trần cho cá nhân lẫn tổ chức. Điểm d mới thuộc nhóm biện pháp khắc phục ngoài phạm vi câu hỏi. | NĐ 168, điểm a, b, c khoản 3 Điều 44 và khoản 2 Điều 45 |
| V4-055 | Hỏi về quốc lộ do Bộ Xây dựng quản lý. | VBHN 74, điểm a khoản 3 Điều 10 |
| SC-028, SC-062 | Cập nhật vai trò Bộ Xây dựng và Bộ trưởng Bộ Xây dựng trong bằng chứng. | VBHN 49, khoản 2 Điều 82 và VBHN 55, điểm h khoản 5 Điều 42 |
| V4-046 | Bổ sung mô tả dữ liệu thanh toán điện tử, cập nhật cơ quan và phạm vi dữ liệu đào tạo. | NĐ 151, Điều 12 |

Tổng số mục bằng chứng từ 251 còn 246. Mỗi điểm bao gồm cả câu dẫn của khoản. Các câu SC-002, SC-065, SC-031, SC-032, SC-038 và V4-016 giữ các căn cứ cho loại xe hoặc thiết bị được hỏi. SC-058 vẫn dùng khoản 12 và 14 Điều 6. SC-061 vẫn hỏi nguồn dữ liệu sức khỏe. V4-001 vẫn hỏi hành vi không chằng buộc. V4-020 vẫn hỏi biện pháp hạ tải, không yêu cầu địa điểm. Hai cảnh báo trùng từ đã có ở V4-029 và V4-035 được giữ theo quy tắc của v4. Cả tám câu viết lại đều trùng tối đa tám từ liên tiếp với mỗi bằng chứng.

Đây là đánh giá truy hồi theo tài liệu cung cấp. NĐ 151 và 168 là bản tự hợp nhất. Chưa xác minh hiệu lực từng quy định hay tính đầy đủ của hai bản này. Số bằng chứng và độ khó thay đổi, cần trình bày riêng kết quả hậu kiểm.

## Tái lập

Chạy từ thư mục gốc với môi trường của dự án và BGE-M3 đã lưu cục bộ.

```powershell
.\.venv\Scripts\python.exe -m scripts.evaluation.refresh_122 extract questions
.\.venv\Scripts\python.exe -m scripts.evaluation.refresh_122 index compare
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

Bước đầu dùng 14 DOCX, gồm 13 văn bản và một tệp phụ lục. Đồ thị loại tệp phụ lục riêng theo quy tắc sẵn có. Thư mục dựng là `data/refresh_20261217/`. JSON ghi SHA-256 cho từng tệp nguồn. Khi dữ liệu thay đổi, tạo phiên bản khác trước khi chạy lại để giữ lịch sử.

Bước thứ hai dùng StrucChunk với cách chia theo độ dài, Legal KG cấp điểm, StrucKG đầy đủ và Naive 100 từ. Cấu hình lấy từ `chunking_comparison/comparison_v3_dev.json` của bộ gốc. Chỉ dựng chỉ mục cho các cấp dùng trong bốn hệ thống chính. Kích thước lô là 1 cho StrucChunk và 4 cho các chỉ mục còn lại. Kết quả từng câu ghi ở `comparison_122.json`. Dùng `python -m scripts.evaluation.refresh_122 report` để xuất lại [bảng tổng hợp](ket_qua.md) cho toàn bộ tập, hai thành phần và hai tầng.
