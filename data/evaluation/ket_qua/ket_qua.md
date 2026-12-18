# Kết quả trên bộ test 122 câu (văn bản ngày 17/12/2026)

Bộ 122 câu chuyển sang 14 DOCX ngày 17/12/2026: giữ mã, loại và tầng của từng câu, viết lại 8 câu và cập nhật bằng chứng. Tác giả đã duyệt 24 câu có nguy cơ sai và giữ nguyên nhãn; xem duyet.md.

Giữ cấu hình đã chọn trên dev v3 của kho gốc. Kho văn bản và nhãn khác bộ gốc ngày 10/12/2026 nên chênh lệch giữa hai bộ không đo riêng tác động của thuật toán.

Coverage là tỷ lệ số từ thu hồi trung bình theo từng bằng chứng rồi theo câu. Complete là tỷ lệ câu thu hồi ít nhất 99% số từ của từng bằng chứng. Ngân sách là 1.000 từ.

| Nhóm | Số câu | Hệ thống | Coverage | Complete | Tìm đủ |
|---|---:|---|---:|---:|---:|
| Tất cả | 122 | Naive 100 từ | 0.687 | 0.467 | 57 |
| Tất cả | 122 | StrucChunk | 0.691 | 0.516 | 63 |
| Tất cả | 122 | Legal KG | 0.752 | 0.598 | 73 |
| Tất cả | 122 | StrucKG | 0.900 | 0.828 | 101 |
| v3 | 62 | Naive 100 từ | 0.668 | 0.435 | 27 |
| v3 | 62 | StrucChunk | 0.629 | 0.403 | 25 |
| v3 | 62 | Legal KG | 0.754 | 0.565 | 35 |
| v3 | 62 | StrucKG | 0.945 | 0.855 | 53 |
| v4 | 60 | Naive 100 từ | 0.706 | 0.500 | 30 |
| v4 | 60 | StrucChunk | 0.756 | 0.633 | 38 |
| v4 | 60 | Legal KG | 0.749 | 0.633 | 38 |
| v4 | 60 | StrucKG | 0.852 | 0.800 | 48 |
| Xử phạt | 63 | Naive 100 từ | 0.514 | 0.222 | 14 |
| Xử phạt | 63 | StrucChunk | 0.597 | 0.349 | 22 |
| Xử phạt | 63 | Legal KG | 0.625 | 0.397 | 25 |
| Xử phạt | 63 | StrucKG | 0.871 | 0.825 | 52 |
| Khác | 59 | Naive 100 từ | 0.871 | 0.729 | 43 |
| Khác | 59 | StrucChunk | 0.791 | 0.695 | 41 |
| Khác | 59 | Legal KG | 0.887 | 0.814 | 48 |
| Khác | 59 | StrucKG | 0.930 | 0.831 | 49 |
