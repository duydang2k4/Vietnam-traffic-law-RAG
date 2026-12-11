# Kết quả cho luận văn

Mọi tệp ở đây được sinh lại từ kết quả từng câu trong `data/evaluation/chunking_comparison/`. Không sửa tay; sửa script rồi chạy `python -m scripts.reproduce report`.

| Thư mục | Nội dung | Sinh bởi | Vai trò |
|---|---|---|---|
| [bo_test_gop_122/](bo_test_gop_122/) | **Bộ test cuối cùng (122 câu)**: `bao_cao.md` (số liệu + nhận định), bảng 1–4 (CSV), hình 1–6 (PNG/SVG/PDF) | `scripts.evaluation.scenario_v4.make_figures` | **Chính**. Chương thực nghiệm dùng thư mục này |
| [v3_test_62/](v3_test_62/) | Test v3 riêng (62 câu, theo loại câu R/F/S), **bảng 5: hồi quy v2** và **bảng 6: kiểm chứng bộ phân loại nhãn cạnh** (`tables.md`) | `scripts.evaluation.make_thesis_figures` | Phụ. Test v3 là một thành phần của bộ gộp; bảng 5 và 6 không có ở bộ gộp |

Bảng CSV được chuyển sang LaTeX (booktabs) và hình PDF được chép vào `thesis/` bằng `python -m scripts.sync_thesis_assets`.

Quy ước màu dùng chung cho hình và sơ đồ: vàng là Naive 100 từ, xanh lục là StrucChunk, cam là Legal KG, xanh dương là StrucKG. Bảng màu đã được kiểm tra cho người mù màu.

Các tệp hình được sinh **xác định**: chạy lại script cho ra đúng từng byte (SVG không có ID ngẫu nhiên, PDF/SVG không ghi ngày tạo). Vì vậy `git diff` sau khi chạy lại chỉ hiện những thay đổi thật.
