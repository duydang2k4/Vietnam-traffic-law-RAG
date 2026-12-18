# StrucKG: truy hồi văn bản pháp luật giao thông theo cấu trúc và dẫn chiếu hai chiều

Mã nguồn, dữ liệu và kết quả của đồ án tốt nghiệp. Bài toán: với một câu hỏi tình huống về pháp luật giao thông đường bộ, đưa **đủ** các quy định cần thiết vào một ngữ cảnh giới hạn (1000 từ). Đủ ở đây gồm mức phạt cùng các hình thức bổ sung, trừ điểm, biện pháp khắc phục và tạm giữ phương tiện, kể cả khi chúng nằm ở điều khoản khác. Dự án chỉ làm bước truy hồi: **không** sinh câu trả lời bằng LLM, không xác định hiệu lực và không hợp nhất văn bản.

Bốn hệ thống được so sánh với cùng mô hình nhúng (BGE-M3), cùng BM25 và cùng cách ghép ngữ cảnh:

| Hệ thống | Vai trò | Mã nguồn |
|---|---|---|
| Naive 100 từ | Mức sàn, không dùng cấu trúc | `scripts/legal_kg` (cấp `naive100w`) |
| StrucChunk | Baseline: chunk theo điều + trích đoạn dẫn chiếu | `scripts/strucchunk`, `scripts/legal_extractor/retrieval.py` |
| Legal KG | Baseline: đồ thị cấu trúc, mở rộng dẫn chiếu xuôi | `scripts/legal_kg` |
| **StrucKG** | **Phương pháp đề xuất**: đơn vị điểm + breadcrumb, hybrid, mở rộng **ngược** theo nhãn cạnh | `scripts/struckg` |

Kho văn bản gồm 13 văn bản và 1 phụ lục đang có hiệu lực ngày 17/12/2026 (văn bản hợp nhất; NĐ 151 và NĐ 168 là bản tự hợp nhất), xem [data/README.md](data/README.md).

**Kết quả chính** trên bộ test 200 câu, với ngữ cảnh 1000 từ. Bộ này gồm 78 câu mới (kết quả kiểm chứng: chưa ai xem kết quả hệ thống trước khi chốt nhãn, chạy test một lần theo kế hoạch đăng ký trước) và 122 câu cũ (hậu kiểm):

| Hệ thống | 78 câu mới: coverage / complete | 200 câu: coverage / complete |
|---|---:|---:|
| Naive 100 từ | 0.679 / 0.551 | 0.684 / 0.500 |
| StrucChunk | 0.684 / 0.603 | 0.688 / 0.550 |
| Legal KG | 0.836 / 0.769 | 0.784 / 0.665 |
| **StrucKG** | **0.911 / 0.897** | **0.904 / 0.855** |

Chi tiết, khoảng tin cậy, các nhóm câu hỏi, ablation và các lưu ý phương pháp nằm trong [docs/thesis_results/bo_test_200/bao_cao.md](docs/thesis_results/bo_test_200/bao_cao.md); kế hoạch đăng ký trước ở [data/evaluation/scenario_v5/preregistration.md](data/evaluation/scenario_v5/preregistration.md). Báo cáo riêng cho 122 câu: [docs/thesis_results/bo_test_122/bao_cao.md](docs/thesis_results/bo_test_122/bao_cao.md). Kết quả trên kho văn bản gốc ngày 10/12/2026 (7 văn bản bản gốc) được lưu trong [data/ban_goc_20261210/](data/ban_goc_20261210/README.md).

## Cấu trúc thư mục

```text
README.md                 tệp này
requirements-retrieval.txt  thư viện cần cho truy hồi và vẽ hình (phiên bản chính)
requirements-lock.txt     toàn bộ môi trường đã chạy ra kết quả (pip freeze)
scripts/                  mã nguồn, chạy bằng `python -m scripts.<gói>`
  legal_extractor/        đọc DOCX, dựng cây Điều/Khoản/Điểm, phân giải dẫn chiếu; chỉ mục StrucChunk
  strucchunk/             chunk theo cấu trúc (baseline StrucChunk)
  legal_kg/               đồ thị pháp luật, corpus theo cấp, chỉ mục dense (baseline Legal KG, Naive)
  struckg/                phương pháp đề xuất: nhãn cạnh, mở rộng ngược, mẫu kiểm chứng nhãn cạnh
  evaluation/             bộ câu hỏi, so sánh hệ thống, hình/bảng luận văn
    migrate_test_122.py   chuyển bộ test 122 câu sang kho văn bản 17/12/2026
    scenario_v3/          bộ câu hỏi tình huống v3 (92 câu, trên kho gốc)
    scenario_v4/          bộ v4 (60 câu, đăng ký trước), bộ test gộp 122 câu, hình/bảng
  reproduce.py            chạy lại toàn bộ pipeline theo bước
  sync_thesis_assets.py   chép sơ đồ/hình/bảng từ docs/ sang thesis/
tests/                    kiểm thử đơn vị (python -m unittest discover -s tests)
data/                     xem data/README.md
  raw/                    13 văn bản DOCX + 1 phụ lục (kho 17/12/2026)
  extracted/, strucchunks/  kết quả trích xuất và chunk (được theo dõi trong git)
  legal_kg/, retrieval_index/  đồ thị, corpus, chỉ mục (sinh lại được, không theo dõi)
  evaluation/             bộ test 122 câu, phiếu duyệt, kết quả so sánh; xem data/evaluation/README.md
  ban_goc_20261210/       kho gốc 10/12/2026 và kết quả của nó (đóng băng)
docs/
  tai_lap.md              hướng dẫn tái lập từng bước
  thesis_results/         bảng, hình và báo cáo kết quả (bản chính: bo_test_200/; 122 câu: bo_test_122/; kho gốc: ban_goc_20261210/)
  so_do_kien_truc/        sơ đồ kiến trúc bốn hệ thống (TikZ cho LaTeX, PNG/SVG/PDF để xem)
  trich_xuat_va_strucchunk.md, legal_kg_retrieval.md  hướng dẫn kỹ thuật từng pipeline
thesis/                   mã nguồn LaTeX của báo cáo đồ án (mẫu SOICT), xem thesis/README.md
```

## Cài đặt

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-lock.txt   # đúng môi trường đã chạy; hoặc requirements-retrieval.txt
```

Trích xuất và chunk chỉ cần thư viện chuẩn. Truy hồi cần model `BAAI/bge-m3` (revision `5617a9f6…`, cố định trong mã). Lần đầu chạy, thêm `--download-model` để tải model. Kết quả trong luận văn được chạy trên GPU GTX 1650 4 GB.

## Tái lập kết quả

```powershell
python -m scripts.reproduce all                 # trích xuất -> bộ câu hỏi -> bảng/hình -> kiểm tra (CPU, khoảng 1 phút)
python -m scripts.reproduce index compare       # dựng chỉ mục và chạy lại mọi hệ thống (GPU)
```

`all` không chạy lại truy hồi: nó dựng lại mọi thứ từ DOCX tới bảng/hình, dùng kết quả từng câu đã lưu. Chạy xong mà `git status` không báo thay đổi nghĩa là kết quả đã tái lập đúng từng byte. Các bước, thời gian chạy và cách chạy lại truy hồi vào thư mục riêng để so với kết quả đã commit được mô tả trong [docs/tai_lap.md](docs/tai_lap.md).

## Viết báo cáo

- Số liệu và nhận định: [bao_cao.md](docs/thesis_results/bo_test_200/bao_cao.md) (bộ 200 câu, bản chính). Bảng CSV và hình PNG/SVG/PDF nằm cùng thư mục.
- Mô tả kiến trúc: [docs/so_do_kien_truc/README.md](docs/so_do_kien_truc/README.md).
- Cách xây bộ câu hỏi và quy tắc gán nhãn: `data/evaluation/scenario_v4/preregistration.md` (122 câu), `data/evaluation/scenario_v5/preregistration.md` (78 câu mới, dev 40), `data/evaluation/README.md`.
- Chèn vào LaTeX: `python -m scripts.sync_thesis_assets` chép sơ đồ TikZ, hình PDF và bảng booktabs vào `thesis/Hinh_ve/` và `thesis/Bang/`. Cách dùng: [thesis/README.md](thesis/README.md).

## Nguyên tắc đánh giá (không phá vỡ khi sửa tiếp)

- Cấu hình chính `struckg|point|full` và cấu hình Legal KG được chốt trên **dev v3** (30 câu). Bộ test chỉ dùng để báo cáo. Mọi thay đổi sau khi đã xem kết quả test phải ghi rõ là hậu kiểm (post-hoc).
- Bộ test cuối cùng (122 câu = test v3 + v4) được chọn **sau khi** đã thấy kết quả v4. Vì vậy luôn trình bày kèm hai thành phần và hai tầng (`xu_phat` / `khac`).
- Nhãn v3/v4 đã được người dùng duyệt (`review.md`) và không sửa nữa. Các script dựng bộ câu hỏi không ghi đè phiếu duyệt đã có.
- Việc chuyển sang kho văn bản 17/12/2026 diễn ra **sau khi** đã có kết quả trên kho gốc. Cấu hình giữ nguyên; nhãn được chuyển theo mã nút, 8 câu viết lại và 24 câu rủi ro được tác giả duyệt (`data/evaluation/duyet.md`). Khi trình bày, nêu rõ đây là đánh giá trên kho mới và giữ kết quả kho gốc để đối chiếu.
- Baseline StrucChunk dùng `--split-strategy length`. Mặc định `structural` của CLI không phải baseline.
