# Kết quả hậu kiểm trên 122 câu ngày 17/12/2026

Nhãn hậu kiểm trên 14 DOCX ngày 17/12/2026. Kế thừa bộ 122 câu, đổi cách hỏi 8 câu và cập nhật bằng chứng. Đã rà soát 24 câu rủi ro sau lần chạy, giữ nguyên nhãn; xem duyet.md.

Giữ cấu hình đã chọn trên dev v3. Bộ dữ liệu và nhãn đã thay đổi nên chênh lệch với lần chạy trước không đo riêng tác động của thuật toán.

Coverage là tỷ lệ số từ thu hồi trung bình theo từng bằng chứng rồi theo câu. Complete là tỷ lệ câu thu hồi ít nhất 99% số từ của từng bằng chứng. Ngân sách là 1.000 từ.

| Nhóm | Số câu | Hệ thống | Coverage | Complete | Tìm đủ |
|---|---:|---|---:|---:|---:|
| Tất cả | 122 | Naive 100 từ | 0.687 | 0.467 | 57 |
| Tất cả | 122 | StrucChunk | 0.691 | 0.516 | 63 |
| Tất cả | 122 | Legal KG | 0.752 | 0.598 | 73 |
| Tất cả | 122 | StrucKG | 0.899 | 0.828 | 101 |
| v3 | 62 | Naive 100 từ | 0.668 | 0.435 | 27 |
| v3 | 62 | StrucChunk | 0.629 | 0.403 | 25 |
| v3 | 62 | Legal KG | 0.754 | 0.565 | 35 |
| v3 | 62 | StrucKG | 0.945 | 0.855 | 53 |
| v4 | 60 | Naive 100 từ | 0.706 | 0.500 | 30 |
| v4 | 60 | StrucChunk | 0.756 | 0.633 | 38 |
| v4 | 60 | Legal KG | 0.749 | 0.633 | 38 |
| v4 | 60 | StrucKG | 0.850 | 0.800 | 48 |
| Xử phạt | 63 | Naive 100 từ | 0.514 | 0.222 | 14 |
| Xử phạt | 63 | StrucChunk | 0.597 | 0.349 | 22 |
| Xử phạt | 63 | Legal KG | 0.625 | 0.397 | 25 |
| Xử phạt | 63 | StrucKG | 0.869 | 0.825 | 52 |
| Khác | 59 | Naive 100 từ | 0.871 | 0.729 | 43 |
| Khác | 59 | StrucChunk | 0.791 | 0.695 | 41 |
| Khác | 59 | Legal KG | 0.887 | 0.814 | 48 |
| Khác | 59 | StrucKG | 0.930 | 0.831 | 49 |
