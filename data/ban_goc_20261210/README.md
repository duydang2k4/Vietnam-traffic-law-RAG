# Kho gốc ngày 10/12/2026 (đóng băng)

Ảnh chụp kho văn bản, bộ câu hỏi và kết quả **trước** khi chuyển sang kho văn bản ngày 17/12/2026. Không sửa các tệp ở đây. Kết quả chính của luận văn dùng kho mới: xem [`data/evaluation/`](../evaluation/README.md) và [`docs/tai_lap.md`](../../docs/tai_lap.md).

Hai thứ của kho gốc vẫn được dùng trong quy trình chính:

- `evaluation/reference_questions_test_122.json`: bộ 122 câu đã duyệt, đầu vào để chuyển nhãn sang kho mới (`scripts.evaluation.migrate_test_122`).
- `evaluation/chunking_comparison/comparison_v3_dev.json`: kết quả dev v3, nơi chọn cấu hình Legal KG và StrucKG; dùng lại nguyên cấu hình cho kho mới.

## Nội dung

| Thư mục / tệp | Nội dung | Git |
|---|---|---|
| `raw/` | 7 văn bản bản gốc (Luật 35/2024, Luật 36/2024, NĐ 151/2024, NĐ 168/2024, NĐ 94/2026, TT 38/2024, TT 65/2024) và phụ lục TT 65, lấy từ commit `41485fe` | có |
| `extracted/`, `strucchunks/` | Kết quả trích xuất và chunk StrucChunk (`--split-strategy length`) của 8 tệp trên | có |
| `baselines/` | Chunk cố định 500 token và StrucChunk không trích đoạn của giai đoạn đầu; không dùng trong luận văn | có |
| `legal_kg/`, `retrieval_index/` | Đồ thị, corpus và chỉ mục của kho gốc. Các tệp này ghi đường dẫn tuyệt đối tới vị trí cũ (`data/extracted`, `data/strucchunks`) nên không tải được nếu không dựng lại | không |
| `evaluation/reference_questions_v2.json`, `split_v2.json` | 120 câu theo mẫu, nhãn tự động (chỉ kiểm tra hồi quy) và chia dev/test | có |
| `evaluation/reference_questions_v3.json`, `split_v3.json` | 92 câu v3 (duyệt 07/12/2026), dev 30 / test 62 | có |
| `evaluation/reference_questions_v4.json` | 60 câu v4 đăng ký trước (duyệt 10/12/2026) | có |
| `evaluation/reference_questions_test_122.json`, `cau_hoi_test_122_noi_dung.csv` | Bộ test 122 câu trên kho gốc | có |
| `evaluation/cau_hoi_test_v3*.csv` | Test v3 dạng bảng | có |
| `evaluation/chunking_comparison/` | Kết quả từng câu: dev/test v2, dev/test v3, v4 và `report_v4.json` | có |
| `evaluation/archive/` | Kết quả giai đoạn đầu (03–04/12/2026), không dùng trong luận văn | có |

Báo cáo, bảng và hình của kho gốc: [`docs/thesis_results/ban_goc_20261210/`](../../docs/thesis_results/ban_goc_20261210/). Các phiếu dựng bộ câu hỏi (`scenario_v3/`, `scenario_v4/`) và mẫu nhãn cạnh (`edge_labels*/`) vẫn ở `data/evaluation/`.

## Kết quả chính của kho gốc

Bộ test 122 câu, ngân sách 1000 từ: StrucKG coverage 0.901 / complete 0.820; Legal KG 0.783 / 0.623; StrucChunk 0.722 / 0.541; Naive 100 từ 0.711 / 0.500. Chi tiết trong [bao_cao.md](../../docs/thesis_results/ban_goc_20261210/bo_test_gop_122/bao_cao.md).

## Sinh lại

Các script chỉ phục vụ kho gốc mặc định đọc và ghi thư mục này: `scenario_v3.*`, `scenario_v4.{sample_seeds,build_reference,build_test_set,report,make_figures}`, `make_split`, `make_thesis_figures`, `build_reference_questions`, `struckg.edge_sample`, `legal_extractor.{evaluate,baseline_chunk}`. Đã kiểm tra (17/12/2026): chạy lại `scenario_v4.make_figures`, `make_thesis_figures` và `scenario_v4.report` từ đây cho bảng, hình, `report_v4.json` giống hệt từng byte.

Muốn chạy lại cả truy hồi của kho gốc (dựng chỉ mục, so sánh v2/v3/v4), checkout commit `3a80802`. Đó là commit cuối dùng bố cục cũ. Ở commit đó, `python -m scripts.reproduce extract --raw-dir <thư mục chứa raw/ ở đây>` rồi `index compare`. Đã kiểm tra (17/12/2026): trích xuất lại `raw/` cho `extracted/` và `strucchunks/` giống hệt từng byte.
