# Tái lập kết quả

Kết quả của luận văn đi theo một chuỗi xác định, từ 14 tệp DOCX trong `data/raw/` (13 văn bản và 1 phụ lục, kho ngày 17/12/2026) tới bảng và hình trong `thesis/`. Mỗi bước là một lệnh `python -m scripts.reproduce <bước>`; thêm `--dry-run` để chỉ in các lệnh thành phần. Chạy tại thư mục gốc dự án, trong môi trường đã cài `requirements-lock.txt`.

```text
data/raw/*.docx
  │ extract    scripts.legal_extractor → scripts.strucchunk (--split-strategy length) → scripts.legal_kg build
  ▼
data/extracted, data/strucchunks, data/legal_kg (đồ thị + corpus)
  │ index      BM25 + BGE-M3 cho StrucChunk; dense Legal KG cấp point và naive100w; nhúng breadcrumb StrucKG   [GPU]
  ▼
data/retrieval_index, data/legal_kg/dense-*
  │ questions  chuyển bộ test 122 câu và tập dev 30 câu của kho gốc sang kho mới (scripts.evaluation.migrate_test_122),
  │            rồi gộp với bộ v5 đã duyệt thành dev 40 / test 200 (scripts.evaluation.scenario_v5.merge_sets)
  ▼
data/evaluation/reference_questions_test_122.json, reference_questions_dev_30.json, reference_questions_dev_40.json,
reference_questions_test_200.json và bốn tệp CSV
  │ compare    4 hệ thống, các biến thể Legal KG/StrucChunk, 8 biến thể ablation StrucKG                   [GPU]
  ▼
data/evaluation/ket_qua/comparison_122.json   (kết quả từng câu)
  │ report     ket_qua.md, bảng/hình (docs/thesis_results/bo_test_122, bo_test_200), sơ đồ (docs/so_do_kien_truc), đồng bộ thesis/
  ▼
data/evaluation/ket_qua/ket_qua.md, docs/thesis_results/bo_test_122/, docs/thesis_results/bo_test_200/, thesis/Hinh_ve/, thesis/Bang/
```

| Bước | Thời gian (GTX 1650 4 GB) | Ghi vào | Ghi chú |
|---|---|---|---|
| `extract` | khoảng 12 giây | `data/extracted`, `data/strucchunks`, `data/legal_kg` | chỉ thư viện chuẩn |
| `index` | khoảng 2 giờ | `data/retrieval_index`, `data/legal_kg/dense-*` | cần BGE-M3; `--download-model` lần đầu; batch 1 cho StrucChunk, `--batch-size` (mặc định 4) cho phần còn lại |
| `questions` | vài giây | `data/evaluation/*.json`, `*.csv` | ghi SHA-256 của từng DOCX; dừng nếu bằng chứng trỏ tới nội dung đã bãi bỏ, đổi tầng hoặc câu hỏi chép nguyên văn quá 8 từ |
| `compare` | khoảng 3 phút | `data/evaluation/ket_qua/` | dừng nếu DOCX đã đổi kể từ bước `questions`; `--results-dir` để ghi chỗ khác |
| `report` | dưới 1 phút | `data/evaluation/ket_qua/ket_qua.md`, `docs/`, `thesis/` | dừng nếu kết quả thuộc bộ câu hỏi khác (so SHA-256); chỉ đọc kết quả từng câu đã lưu |
| `check` | vài giây | — | kiểm thử, `thesis/` đã đồng bộ chưa, tệp nào khác bản commit |

Cấu hình của Legal KG và StrucKG được chọn trên dev v3 của kho gốc (`data/ban_goc_20261210/evaluation/chunking_comparison/comparison_v3_dev.json`) và dùng lại nguyên cho kho mới. Bộ 122 câu gốc (đầu vào của bước `questions`) cũng nằm trong thư mục đó.

## Kiểm tra nhanh (không cần GPU)

```powershell
python -m scripts.reproduce all
git status
```

`all` = `extract questions report check`. Lệnh này dựng lại mọi thứ từ DOCX tới bảng/hình, dùng kết quả truy hồi từng câu đã lưu. Nếu `git status` không báo tệp nào trong `data/extracted`, `data/strucchunks`, `data/evaluation`, `docs`, `thesis` bị đổi, thì kết quả đã tái lập đúng từng byte.

Đã kiểm tra (17/12/2026), sau khi chuyển kho mới vào thư mục chính: `extract` cho `data/extracted` và `data/strucchunks` giống hệt từng byte bản dựng trước đó; corpus Legal KG giống hệt, đồ thị chỉ khác trường đường dẫn tuyệt đối `extracted_path`. Sau khi dựng lại chỉ mục (`index`, 7138 giây), `compare --results-dir` cho kết quả từng câu, các phép so sánh và bảng tổng hợp giống hệt bản đã lưu; chỉ khác siêu dữ liệu (đường dẫn bộ câu hỏi, ghi chú nhãn, thời điểm dựng chỉ mục).

## Chạy lại truy hồi

Chạy lại vào thư mục riêng, rồi so từng câu với kết quả đã commit, thay vì ghi đè:

```powershell
python -m scripts.reproduce compare --results-dir D:\tmp\rerun
python -m scripts.reproduce diff --results-dir D:\tmp\rerun                          # coverage@1000w
python -m scripts.reproduce diff --results-dir D:\tmp\rerun --metric complete@1000w
```

`diff` in số cặp (cấu hình, câu) có chỉ số khác nhau và trả mã 0 khi không có khác biệt nào.

Dựng lại **chỉ mục** (`index`) có thể làm vector lệch rất nhỏ, do tính toán float16 trên GPU khác nhau giữa máy/driver. Khi đó vài câu sát ngưỡng có thể đổi thứ hạng. Chỉ mục đã dùng cho kết quả được ghi trong metadata của tệp kết quả (`strucchunk_index_generation`, `model`, `revision`).

## Kho gốc ngày 10/12/2026

`data/ban_goc_20261210/` là ảnh chụp đóng băng của kho gốc (8 DOCX), bộ câu hỏi v2/v3/v4 và kết quả ngày 10/12/2026; xem [README](../data/ban_goc_20261210/README.md). Bảng, hình và báo cáo của nó nằm ở `docs/thesis_results/ban_goc_20261210/` và sinh lại được từ kết quả đã lưu bằng các script của kho gốc (mặc định đọc thư mục lưu trữ). Muốn chạy lại cả truy hồi của kho gốc, checkout commit `3a80802`, commit cuối dùng bố cục cũ.

## Quy tắc khi chạy lại

- **Bộ test đã dùng.** Chạy lại để tái lập là được. Không được đổi cấu hình dựa trên kết quả test. Mọi thay đổi sau ngày 09/12/2026 (test v3) và 10/12/2026 (v4) phải báo cáo là hậu kiểm, kể cả việc chuyển sang kho 17/12/2026.
- **Mã sau khi đóng băng.** `preregistration.md` đóng băng mã truy hồi/đánh giá tại commit `8d86eb3`. Sau đó chỉ có các thay đổi không ảnh hưởng tới phép tính:
  - thêm `--dev-report` vào `compare_strucchunk_legal_kg.py`, để chạy v4 không cần đổi tên tệp;
  - sinh hình xác định và thêm bản PDF;
  - không ghi đè phiếu duyệt;
  - đọc số hiệu văn bản hợp nhất ở phần cuối văn bản (`legal_extractor`), dùng cho kho 17/12/2026;
  - đổi đường dẫn mặc định khi chuyển kho mới vào thư mục chính.
- **Phiếu duyệt.** `duyet.md`, `review.md`, `blind_labelling.md` và `edge_labels*/review.md` là nhãn do người gán, không sinh lại được. Các script chỉ ghi phiếu mới khi được chỉ định đường dẫn khác hoặc cờ ghi đè.
- **Thay đổi kho văn bản.** Khi DOCX trong `data/raw` thay đổi, bước `compare` dừng vì SHA-256 khác với bộ câu hỏi. Phải chạy lại `extract questions`, rồi rà lại nhãn như ở `duyet.md`. Nên lưu kho cũ vào một thư mục `ban_goc_*` mới trước khi thay.
- **Baseline StrucChunk** phải dùng `--split-strategy length`. Bước `extract` đã truyền sẵn cờ này.

## Các bước không tự động hóa

Các bước sau cần người hoặc là quyết định một lần; kết quả của chúng đã nằm trong git:

| Bước | Lệnh hoặc tệp |
|---|---|
| Chọn ứng viên v3 | `python -m scripts.evaluation.scenario_v3.build_candidates` → `scenario_v3/candidates*.json` |
| Viết câu hỏi, duyệt nhãn v3 | `scenario_v3/questions_draft.json`, `review*.md` (người dùng duyệt 07/12/2026) |
| Chọn seed v4 | `python -m scripts.evaluation.scenario_v4.sample_seeds` (seed `v4-2026-12-10`) → `seeds.json` |
| Viết câu hỏi v4, gán nhãn mù, duyệt | `check_questions` → `blind_labelling.md`; `gold.json`, `review.md` (người dùng duyệt 10/12/2026) |
| Mẫu kiểm chứng nhãn cạnh | `python -m scripts.struckg.edge_sample sample` (mẫu 1), `… sample --output data/evaluation/edge_labels_v2 --exclude-sample data/evaluation/edge_labels/sample.json --per-label 5 --seed edges-v2` (mẫu 2); chấm: `… score [--output …] --score-name score_classifier_v3.json` |
| Chuyển bộ 122 câu sang kho mới | câu viết lại và bằng chứng thay thế khai báo trong `QUESTIONS`, `REPLACEMENTS`, `ROLES` của `migrate_test_122.py`; tác giả duyệt 24 câu rủi ro (`duyet.md`, 17/12/2026) |
| Bộ v5 (10 dev, 78 test) | `scenario_v5.sample_seeds` (seed `v5-2026-12-18`) → `seeds.json`; `check_questions` → `blind_labelling.md`; `build_reference` → `review.md`, `reference_questions_v5.json` (tác giả duyệt 18/12/2026); `blind_agreement` → `blind_agreement.json`; gộp: bước `questions` |
| Xuất CSV test v3, độ khớp nhãn mù | thủ công (`cau_hoi_test_v3*.csv`, `blind_agreement.json`) |

## Môi trường

- Python 3.13.17, Windows 11, NVIDIA GTX 1650 4 GB, PyTorch 2.15.0 + CUDA 13.2 (`requirements-lock.txt`).
- `BAAI/bge-m3`, revision `5617a9f61b028005a4858fdac845db406aefb181`; FAISS `IndexFlatIP`; BM25 `bm25s` 0.3.17 (k1 = 1.5, b = 0.75).
- Bootstrap 2000 lần, seed 20261207. Mọi bước chọn mẫu dùng thứ tự SHA-256 với seed dạng chuỗi ghi trong tệp kết quả.
