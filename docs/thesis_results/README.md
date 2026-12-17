# Kết quả cho luận văn

Mọi bảng và hình ở đây được sinh lại từ kết quả từng câu đã lưu; không sửa tay, sửa script rồi chạy lại. `bao_cao.md` là phần nhận định viết tay đi kèm số liệu.

| Thư mục | Nội dung | Sinh bởi | Vai trò |
|---|---|---|---|
| [bo_test_122/](bo_test_122/) | **Bộ test 122 câu trên kho văn bản 17/12/2026**: `bao_cao.md`, bảng 1–4 (CSV), hình 1–6 (PNG/SVG/PDF). Nguồn: `data/evaluation/ket_qua/comparison_122.json` | `python -m scripts.reproduce report` | **Chính**. Chương thực nghiệm dùng thư mục này |
| [ban_goc_20261210/bo_test_gop_122/](ban_goc_20261210/bo_test_gop_122/) | Cùng bộ 122 câu trên kho gốc ngày 10/12/2026 (7 văn bản bản gốc) | `scripts.evaluation.scenario_v4.make_figures` (mặc định) | Đối chiếu: kết quả trước khi đổi kho văn bản |
| [ban_goc_20261210/v3_test_62/](ban_goc_20261210/v3_test_62/) | Test v3 riêng (62 câu, theo loại câu R/F/S), **bảng 5: hồi quy v2** và **bảng 6: kiểm chứng bộ phân loại nhãn cạnh** (`tables.md`), trên kho gốc | `scripts.evaluation.make_thesis_figures` | Phụ. Bảng 6 vẫn được đồng bộ vào luận văn |

Bảng CSV được chuyển sang LaTeX (booktabs) và hình PDF được chép vào `thesis/` bằng `python -m scripts.sync_thesis_assets` (bước `report` gọi sẵn).

Quy ước màu dùng chung cho hình và sơ đồ: vàng là Naive 100 từ, xanh lục là StrucChunk, cam là Legal KG, xanh dương là StrucKG. Bảng màu đã được kiểm tra cho người mù màu.

Các tệp hình được sinh **xác định**: chạy lại script cho ra đúng từng byte (SVG không có ID ngẫu nhiên, PDF/SVG không ghi ngày tạo). Vì vậy `git diff` sau khi chạy lại chỉ hiện những thay đổi thật.
