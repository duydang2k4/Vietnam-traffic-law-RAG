# Báo cáo đồ án (LaTeX, mẫu SOICT)

Tệp chính: `DoAn.tex` (biên dịch bằng pdfLaTeX; các chương trong `Chuong/` là `subfiles`). Thư mục này tự chứa đủ mọi tệp nên có thể tải nguyên lên Overleaf.

## Hình và bảng sinh tự động

Các tệp sau được **chép từ `docs/`** bằng `python -m scripts.sync_thesis_assets` (chạy tại thư mục gốc dự án). Đừng sửa tay các tệp này. Muốn sửa thì sửa nguồn trong `docs/` hoặc script sinh, rồi đồng bộ lại. Script bỏ qua kèm cảnh báo những tệp đã bị sửa tay (so với mã băm trong `.dong_bo.json`).

| Thư mục | Nguồn | Cách dùng |
|---|---|---|
| `Hinh_ve/kien_truc/*.tex` | `docs/so_do_kien_truc/latex/` (TikZ) | `\input{Hinh_ve/kien_truc/so_do_4_struckg}` trong `figure`; `kieu_so_do.tex` đã nạp trong preamble |
| `Hinh_ve/ket_qua/hinh_*.pdf` | `docs/thesis_results/bo_test_200/` | `\includegraphics[width=\linewidth]{Hinh_ve/ket_qua/hinh_1_ket_qua_chinh.pdf}` |
| `Bang/ket_qua/bang_*.tex` | CSV trong `docs/thesis_results/` | chỉ có `tabular` (booktabs); tự viết `table`, `\caption`, `\label` trong chương |

Ví dụ chèn bảng kết quả chính:

```latex
\begin{table}[htbp]
  \centering
  \caption{Kết quả trên bộ test 122 câu, ngân sách 1000 từ}
  \label{tab:ket-qua-chinh}
  \small
  \resizebox{\linewidth}{!}{\input{Bang/ket_qua/bang_1_ket_qua_chinh}}
\end{table}
```

Bảng rộng như bảng 1 cần `\resizebox` (gói `graphicx`, đã nạp) hoặc bỏ bớt cột trong bản sao riêng. Số liệu và cách diễn giải từng hình/bảng nằm trong `docs/thesis_results/bo_test_200/bao_cao.md` (bộ 200 câu: 78 câu mới là kết quả kiểm chứng, 122 câu là hậu kiểm). Báo cáo riêng cho 122 câu: `docs/thesis_results/bo_test_122/bao_cao.md`.

Tệp sinh khi biên dịch (`*.aux`, `*.log`, `DoAn.pdf`, …) bị bỏ qua trong git.
