# Bảng kết quả chương thực nghiệm

Sinh tự động bởi `scripts/evaluation/make_thesis_figures.py`; mô hình nhúng BAAI/bge-m3 (revision 5617a9f61b…).

### Bảng 1. Kết quả chính trên tập test v3 (n = 62)

| Hệ thống | Cấu hình | cov@500w | cov@1000w | KTC 95% | cov@2000w | complete@1000w | KTC 95% |
|---|---|---:|---:|---:|---:|---:|---:|
| Naive 100 từ | `legal_kg\|naive100w\|dense\|base` | 0.585 | 0.715 | [0.635; 0.791] | 0.761 | 0.452 | [0.323; 0.581] |
| StrucChunk | `strucchunk\|article\|hybrid\|plain` | 0.522 | 0.681 | [0.587; 0.766] | 0.832 | 0.452 | [0.339; 0.581] |
| Legal KG | `legal_kg\|point\|dense\|combined` | 0.699 | 0.775 | [0.702; 0.845] | 0.821 | 0.581 | [0.452; 0.694] |
| StrucKG (đề xuất) | `struckg\|point\|full` | 0.881 | 0.951 | [0.918; 0.981] | 0.980 | 0.855 | [0.758; 0.935] |

*Cấu hình Legal KG được chọn trên dev; KTC: khoảng tin cậy bootstrap 2000 lần, seed 20261207.*
Tệp: `bang_1_ket_qua_chinh.csv`

### Bảng 2. Kết quả theo loại câu hỏi trên test v3 (coverage@1000w / complete@1000w)

| Hệ thống | R: dẫn chiếu ngược (n = 29) | F: dẫn chiếu xuôi (n = 16) | S: một quy định (n = 17) |
|---|---:|---:|---:|
| Naive 100 từ | 0.494 / 0.138 | 0.811 / 0.438 | 1.000 / 1.000 |
| StrucChunk | 0.564 / 0.276 | 0.681 / 0.312 | 0.882 / 0.882 |
| Legal KG | 0.606 / 0.276 | 0.844 / 0.688 | 1.000 / 1.000 |
| StrucKG (đề xuất) | 0.981 / 0.931 | 0.846 / 0.562 | 1.000 / 1.000 |


Tệp: `bang_2_theo_loai_cau.csv`

### Bảng 3. Hiệu số ghép cặp trên test v3

| So sánh | Δ coverage@1000w | KTC 95% | Δ complete@1000w | KTC 95% |
|---|---:|---:|---:|---:|
| StrucKG − Naive 100 từ | +0.237 | [+0.155; +0.324] | +0.403 | [+0.258; +0.532] |
| StrucKG − StrucChunk | +0.270 | [+0.177; +0.364] | +0.403 | [+0.258; +0.548] |
| StrucKG − Legal KG | +0.176 | [+0.104; +0.252] | +0.274 | [+0.129; +0.419] |

*Bootstrap ghép cặp trên cùng tập câu hỏi; KTC không chứa 0 nghĩa là khác biệt có ý nghĩa ở mức 5%.*
Tệp: `bang_3_hieu_so_cap.csv`

### Bảng 4. Ablation StrucKG trên dev v3 (n = 30) và test v3 (n = 62)

| Biến thể | Mã | cov@1000w dev | cov@1000w test | complete@1000w dev | complete@1000w test |
|---|---|---:|---:|---:|---:|
| Cấu hình đầy đủ | `full` | 0.941 | 0.951 | 0.933 | 0.855 |
| Bỏ mở rộng ngược | `no_reverse` | 0.714 | 0.778 | 0.467 | 0.532 |
| Không lọc nhãn cạnh | `no_filter` | 0.929 | 0.976 | 0.900 | 0.935 |
| Bỏ bước 2 | `no_second_hop` | 0.941 | 0.951 | 0.933 | 0.855 |
| Bỏ mở rộng xuôi | `no_forward` | 0.955 | 0.964 | 0.900 | 0.871 |
| Thêm mở rộng cha | `with_parent` | 0.933 | 0.919 | 0.900 | 0.823 |
| Chỉ dense (bỏ BM25) | `dense_only` | 0.924 | 0.951 | 0.900 | 0.887 |
| Nhúng không breadcrumb | `no_breadcrumb_embedding` | 0.917 | 0.952 | 0.900 | 0.887 |

*Mọi biến thể dùng cùng corpus cấp point và ngân sách 1000 từ.*
Tệp: `bang_4_ablation.csv`

### Bảng 5. Kiểm tra hồi quy trên test v2 (n = 80)

| Hệ thống | Cấu hình | cov@1000w | KTC 95% | complete@1000w |
|---|---|---:|---:|---:|
| Naive 100 từ | `legal_kg\|naive100w\|dense\|base` | 0.474 | [0.372; 0.573] | 0.388 |
| StrucChunk | `strucchunk\|article\|hybrid\|plain` | 0.711 | [0.617; 0.805] | 0.688 |
| Legal KG | `legal_kg\|sentence\|dense\|combined` | 0.910 | [0.846; 0.969] | 0.900 |
| StrucKG (đề xuất) | `struckg\|point\|full` | 0.875 | [0.800; 0.950] | 0.875 |

*Hiệu số legal_kg - struckg về coverage@1000w: +0.035, KTC 95% [-0.015; +0.096] (không có ý nghĩa thống kê). Nhãn v2 sinh tự động từ chính resolver dẫn chiếu.*
Tệp: `bang_5_hoi_quy_v2.csv`

### Bảng 6. Kiểm chứng bộ phân loại cạnh so với nhãn người gán

| Mẫu | Bộ phân loại | Số cạnh | Đúng nhãn | Đúng quyết định | Đi theo nhầm | Bỏ nhầm | Ghi chú |
|---|---|---:|---:|---:|---:|---:|---|
| Mẫu 1 | v1 | 104 | 0.798 | 0.817 | 1 | 18 | độc lập |
| Mẫu 1 | v2 | 88 | 0.966 | 0.977 | 1 | 1 | lạc quan: luật sửa sau khi đọc mẫu 1 |
| Mẫu 1 | v3 | 88 | 0.955 | 0.966 | 1 | 2 | lạc quan; E005, E011 được gán theo hướng dẫn cũ (exception hẹp) |
| Mẫu 2 | v2 | 40 | 0.900 | 0.925 | 2 | 1 | độc lập |
| Mẫu 2 | v3 | 40 | 0.975 | 1.000 | 0 | 0 | lạc quan: luật sửa sau khi đọc mẫu 2 |

*Mẫu phân tầng theo nhãn dự đoán; số cạnh mẫu 1 giảm từ 104 xuống 88 vì các cạnh trỏ tới phụ lục, chương bị loại từ v2. Bộ dùng cho test là v3.*
Tệp: `bang_6_kiem_chung_nhan_canh.csv`
