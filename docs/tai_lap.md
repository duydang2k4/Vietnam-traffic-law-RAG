# Tái lập kết quả

Dự án có hai bộ kết quả, mỗi bộ có lệnh tái lập riêng. Chạy tại thư mục gốc dự án, trong môi trường đã cài `requirements-lock.txt`.

| | Bộ chính: nguồn ngày 17/12/2026 | Bộ gốc ngày 10/12/2026 |
|---|---|---|
| Văn bản | 13 văn bản và 1 phụ lục trong `data/raw/` (văn bản hợp nhất; NĐ 151 và NĐ 168 là bản tự hợp nhất) | 7 văn bản và 1 phụ lục (bản gốc), lưu ở commit `41485fe` |
| Lệnh | `python -m scripts.evaluation.refresh_122 <bước>` | `python -m scripts.reproduce <bước>` |
| Dữ liệu dựng | `data/refresh_20261217/` (không theo dõi trong git) | `data/extracted`, `data/strucchunks` (theo dõi), `data/legal_kg`, `data/retrieval_index` |
| Kết quả | `data/evaluation/refresh_20261217/` | `data/evaluation/chunking_comparison/`, `docs/thesis_results/` |

Cả hai bộ dùng cùng mã truy hồi và cùng cấu hình (chọn trên dev v3 của bộ gốc).

## Bộ chính: nguồn ngày 17/12/2026

```text
data/raw/*.docx (14 tệp)
  │ extract    scripts.legal_extractor → scripts.strucchunk (--split-strategy length) → scripts.legal_kg build
  ▼
data/refresh_20261217/extracted, strucchunks, legal_kg (đồ thị + corpus)
  │ questions  chuyển 122 câu của bộ gốc sang nguồn mới; 8 câu viết lại và bằng chứng thay thế
  │            khai báo trong QUESTIONS, REPLACEMENTS, ROLES của refresh_122.py
  ▼
data/evaluation/refresh_20261217/reference_questions_test_122.json, cau_hoi_test_122_noi_dung.csv
  │ index      BM25 + BGE-M3 cho StrucChunk; dense Legal KG cấp point và naive100w; nhúng breadcrumb StrucKG   [GPU]
  ▼
data/refresh_20261217/retrieval_index, legal_kg/dense-*
  │ compare    4 hệ thống, các biến thể Legal KG/StrucChunk và 8 biến thể ablation StrucKG                     [GPU]
  ▼
data/evaluation/refresh_20261217/comparison_122.json   (kết quả từng câu)
  │ report     bảng tổng hợp theo toàn tập, v3, v4 và hai tầng
  ▼
data/evaluation/refresh_20261217/ket_qua.md
```

```powershell
python -m scripts.evaluation.refresh_122 extract questions   # CPU
python -m scripts.evaluation.refresh_122 index compare       # GPU; compare tự gọi report
python -m unittest discover -s tests
```

| Bước | Thời gian (GTX 1650 4 GB) | Ghi chú |
|---|---|---|
| `extract` | chưa đo | dừng nếu `data/raw` không đủ 14 DOCX |
| `questions` | vài giây | ghi SHA-256 của từng DOCX vào bộ câu hỏi; dừng nếu bằng chứng trỏ tới nội dung đã bãi bỏ, đổi tầng hoặc câu hỏi chép nguyên văn quá 8 từ |
| `index` | chưa đo | batch 1 cho StrucChunk, 4 cho các chỉ mục còn lại |
| `compare` | khoảng 3 phút | dừng nếu DOCX đã đổi kể từ bước `questions` |
| `report` | vài giây | dừng nếu kết quả thuộc bộ câu hỏi khác (so SHA-256) |

Đã kiểm tra (17/12/2026): chạy lại `questions compare` với chỉ mục hiện có cho kết quả từng câu, khoảng tin cậy và `ket_qua.md` giống hệt lần chạy trước.

Nhãn của bộ này được duyệt ngày 17/12/2026 ([phiếu duyệt](../data/evaluation/refresh_20261217/duyet.md)). Khi DOCX thay đổi, tạo một đợt mới (thư mục và script mới) thay vì ghi đè đợt này.

## Bộ gốc ngày 10/12/2026

`data/raw/` không còn chứa kho gốc. Bước `extract` của `scripts.reproduce` so SHA-256 của các DOCX đầu vào với tệp nguồn ghi trong `data/extracted/*/document.json`. Nếu khác, lệnh dừng trước khi ghi đè `data/extracted` và `data/strucchunks`. Để dựng lại kho gốc, lấy 8 DOCX ở commit `41485fe` ra thư mục riêng:

```powershell
New-Item -ItemType Directory -Force D:\tmp\goc
git archive -o D:\tmp\goc\goc.tar 41485fe data/raw
tar -xf D:\tmp\goc\goc.tar -C D:\tmp\goc
python -m scripts.reproduce extract --raw-dir D:\tmp\goc\data\raw
```

Đã kiểm tra (17/12/2026): trích xuất và chunk 8 tệp này cho `data/extracted` và `data/strucchunks` giống hệt từng byte.

Các bước khác của `scripts.reproduce` không đọc DOCX nên chạy được ngay: `questions` đọc `data/extracted` (vẫn là kho gốc), `index` và `compare` đọc chỉ mục dựng từ kho gốc.

```text
DOCX của commit 41485fe (--raw-dir)
  │ extract    scripts.legal_extractor → scripts.strucchunk (--split-strategy length) → scripts.legal_kg build
  ▼
data/extracted, data/strucchunks, data/legal_kg (đồ thị + corpus)
  │ index      BM25 + BGE-M3 cho StrucChunk; dense Legal KG 5 cấp; nhúng breadcrumb StrucKG   [GPU]
  ▼
data/retrieval_index, data/legal_kg/dense-*
  │ questions  v3 (từ questions_draft.json đã duyệt), split_v3, v4 (từ gold.json), bộ test 122 câu
  ▼
data/evaluation/reference_questions_*.json, split_*.json
  │ compare    mọi hệ thống + ablation trên v2 dev/test, v3 dev/test, v4                       [GPU]
  ▼
data/evaluation/chunking_comparison/comparison_*.json   (kết quả từng câu)
  │ report     report_v4.json, bảng/hình (docs/thesis_results), sơ đồ (docs/so_do_kien_truc), đồng bộ thesis/
  ▼
docs/thesis_results/bo_test_gop_122/, thesis/Hinh_ve/, thesis/Bang/
```

| Bước | Thời gian (GTX 1650 4 GB) | Ghi vào | Ghi chú |
|---|---|---|---|
| `extract` | vài giây | `data/extracted`, `data/strucchunks`, `data/legal_kg` | cần `--raw-dir` trỏ tới kho gốc |
| `index` | chưa đo lại (lâu nhất trong chuỗi) | `data/retrieval_index`, `data/legal_kg/dense-*` | cần BGE-M3; `--download-model` lần đầu |
| `questions` | vài giây | `data/evaluation/*.json`, `*.csv` | phiếu duyệt không bị ghi đè |
| `compare` | dev v3 3,2 phút; test v3 5,3 phút; v4 2,9 phút; v2 chưa đo lại | `data/evaluation/chunking_comparison/` | `--results-dir` để ghi chỗ khác |
| `report` | dưới 1 phút | `docs/`, `thesis/` | chỉ đọc kết quả từng câu đã lưu |
| `check` | vài giây | — | kiểm thử, `thesis/` đã đồng bộ chưa, tệp nào khác bản commit |

### Kiểm tra nhanh (không cần GPU)

```powershell
python -m scripts.reproduce all
git status
```

`all` = `questions report check`. Lệnh này dựng lại bộ câu hỏi và hình/bảng từ `data/extracted` và kết quả truy hồi từng câu đã lưu. Muốn bắt đầu từ DOCX, chạy `extract --raw-dir` như trên trước. Nếu `git status` không báo tệp nào trong `data/extracted`, `data/strucchunks`, `data/evaluation`, `docs`, `thesis` bị đổi, thì kết quả đã tái lập đúng từng byte.

Đã kiểm tra (11/12/2026): trích xuất, chunk và corpus Legal KG dựng lại giống hệt từng byte (`graph.json` chỉ khác trường đường dẫn tuyệt đối `extracted_path`). Mọi bộ câu hỏi, các tệp chia dev/test, bộ test 122 câu, tệp CSV, `report_v4.json`, các bảng CSV và hình PNG cũng giống hệt từng byte.

### Chạy lại truy hồi

Chạy lại vào thư mục riêng, rồi so từng câu với kết quả đã commit, thay vì ghi đè:

```powershell
python -m scripts.reproduce compare --results-dir D:\tmp\rerun
python -m scripts.reproduce diff --results-dir D:\tmp\rerun                          # coverage@1000w
python -m scripts.reproduce diff --results-dir D:\tmp\rerun --metric complete@1000w
```

`diff` in số cặp (cấu hình, câu) có chỉ số khác nhau và trả mã 0 khi không có khác biệt nào.

Đã kiểm tra (11/12/2026) với chỉ mục hiện có. Chạy lại `comparison_v3_dev`, `comparison_v3_test` và `comparison_v4` cho ra **0** cặp (cấu hình, câu) khác nhau ở coverage@500w/1000w/2000w và complete@1000w, trên mọi cấu hình: 4 hệ thống, các biến thể Legal KG/StrucChunk và 8 biến thể ablation của StrucKG. Ba lần chạy mất tổng cộng 11,5 phút.

Dựng lại **chỉ mục** (`index`) có thể làm vector lệch rất nhỏ, do tính toán float16 trên GPU khác nhau giữa máy/driver. Khi đó vài câu sát ngưỡng có thể đổi thứ hạng. Chỉ mục đã dùng cho kết quả luận văn được ghi trong metadata của từng tệp kết quả (`strucchunk_index_generation`, `model`, `revision`).

## Quy tắc khi chạy lại

- **Bộ test đã dùng.** Chạy lại để tái lập là được. Không được đổi cấu hình dựa trên kết quả test. Mọi thay đổi sau ngày 09/12/2026 (test v3) và 10/12/2026 (v4) phải báo cáo là hậu kiểm.
- **Mã sau khi đóng băng.** `preregistration.md` đóng băng mã truy hồi/đánh giá tại commit `8d86eb3`. Sau đó chỉ có các thay đổi không ảnh hưởng tới phép tính:
  - thêm `--dev-report` vào `compare_strucchunk_legal_kg.py`, để chạy v4 không cần đổi tên tệp;
  - sinh hình xác định và thêm bản PDF;
  - không ghi đè phiếu duyệt.

  Lần chạy lại ở trên xác nhận các kết quả không đổi.
- **Phiếu duyệt.** `review.md`, `blind_labelling.md` và `edge_labels*/review.md` là nhãn do người gán, không sinh lại được. Các script chỉ ghi phiếu mới khi được chỉ định đường dẫn khác hoặc cờ ghi đè.
- **Không dựng lại v2.** `scripts.evaluation.build_reference_questions` ghi generation hiện tại của chỉ mục vào `reference_questions_v2.json`, làm `split_v2.json` (khóa theo SHA-256) mất hiệu lực. Bước `questions` không gọi script này.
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
| Xuất CSV test v3, độ khớp nhãn mù | thủ công (`cau_hoi_test_v3*.csv`, `blind_agreement.json`) |

## Môi trường

- Python 3.13.17, Windows 11, NVIDIA GTX 1650 4 GB, PyTorch 2.15.0 + CUDA 13.2 (`requirements-lock.txt`).
- `BAAI/bge-m3`, revision `5617a9f61b028005a4858fdac845db406aefb181`; FAISS `IndexFlatIP`; BM25 `bm25s` 0.3.17 (k1 = 1.5, b = 0.75).
- Bootstrap 2000 lần, seed 20261207. Mọi bước chọn mẫu dùng thứ tự SHA-256 với seed dạng chuỗi ghi trong tệp kết quả.
