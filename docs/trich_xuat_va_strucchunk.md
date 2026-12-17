# Trích xuất văn bản và StrucChunk: hướng dẫn kỹ thuật

*Tài liệu tham khảo chi tiết cho `scripts/legal_extractor` và `scripts/strucchunk` (trước đây là README của dự án). Tổng quan đồ án và cách tái lập kết quả: [README](../README.md), [tai_lap.md](tai_lap.md).*

Bộ công cụ đọc DOCX, dựng cấu trúc phần/chương/mục/điều/khoản/điểm, phát hiện dẫn chiếu và tạo chunk có thể đối chiếu nguồn. Tìm kiếm tùy chọn kết hợp BM25, BGE-M3 và RRF. Dự án **chưa sinh câu trả lời bằng LLM, xác định hiệu lực hoặc hợp nhất văn bản**.

## Yêu cầu

- Python 3.10 trở lên. Trích xuất và tạo chunk chỉ dùng thư viện chuẩn.
- Đặt các tệp DOCX trực tiếp trong `data/raw/` (tệp khóa Word `~$…` được bỏ qua).
- Tìm kiếm cần cài thêm `requirements-retrieval.txt` và model BGE-M3. Gemini là tùy chọn và cần API key.

## Sử dụng

Chạy các lệnh tại thư mục gốc dự án:

```powershell
# Trích xuất DOCX và dẫn chiếu
python -m scripts.legal_extractor --input data/raw --output data/extracted

# Tạo chunk theo cấu trúc và dẫn chiếu nội bộ.
# Baseline StrucChunk trong luận văn dùng --split-strategy length (cách tách của bài gốc);
# mặc định của CLI (structural) cho chunk khác và KHÔNG phải baseline đã đánh giá.
python -m scripts.strucchunk --input data/extracted --output data/strucchunks --split-strategy length

# Kiểm thử
python -m unittest discover -s tests -v
```

Các đường dẫn trên cũng là mặc định. Mỗi tài liệu được xử lý độc lập; lỗi được ghi vào `manifest.json` và lệnh trả mã khác 0 nếu có tệp lỗi. Xem các tùy chọn bằng `python -m scripts.legal_extractor --help` hoặc `python -m scripts.strucchunk --help`.

Tệp có hậu tố `_phu_luc.docx` được liên hệ với tệp gốc cùng tên. Hai tệp vẫn có kết quả riêng; liên hệ theo tên **không tạo dẫn chiếu liên văn bản**.

### Tìm kiếm

```powershell
python -m pip install -r requirements-retrieval.txt

# Thêm --download-model nếu model chưa có trong cache
python -m scripts.legal_extractor.retrieval build --input data/strucchunks --index data/retrieval_index --download-model

python -m scripts.legal_extractor.retrieval search --index data/retrieval_index --query "quy tắc giao thông tại nơi đường giao nhau" --top-k 5
```

Model mặc định là `BAAI/bge-m3` với revision cố định; tải lần đầu có thể cần dung lượng lớn. Mặc định công cụ dùng cache và không tải model. `--device auto` chọn CUDA nếu khả dụng, nếu không dùng CPU; `--precision auto` chọn FP16 trên CUDA và FP32 trên CPU. Với GPU 4 GB, có thể bắt đầu bằng `--batch-size 1`; cần cài PyTorch có CUDA phù hợp nếu dùng GPU.

Dùng `--mode bm25` hoặc `--mode dense` để so sánh từng nhánh, `--json` để lấy metadata, và `--expand-references N` để bổ sung tối đa N chunk đích đủ điều kiện cho mỗi kết quả. Nếu dữ liệu chunk thay đổi, cần xây dựng lại index; `--reuse-index` có thể tái sử dụng vector tương thích.

### Retrieval độc lập bằng đồ thị pháp luật

Dự án còn có pipeline retrieval theo [Verifiable Retrieval for Legal Reasoning through Structure-driven Knowledge Graph](https://arxiv.org/html/2610.13695). Pipeline này dùng lại kết quả trích xuất nhưng tự dựng đồ thị, corpus và chỉ mục riêng, không dùng chunk hay chỉ mục StrucChunk. Xem [hướng dẫn Legal KG](legal_kg_retrieval.md) để xây dựng, tìm kiếm và đánh giá.

### Gemini tùy chọn

Mặc định không gọi mạng. Để dùng Gemini, sao chép cấu hình và đặt `GEMINI_API_KEY` trong `.env` hoặc biến môi trường:

```powershell
Copy-Item .env.example .env
python -m scripts.legal_extractor --gemini --gemini-max-requests 20
```

Chỉ các ứng viên đủ điều kiện và ngữ cảnh liên quan được gửi tới Google. Kiểm tra model, quota và chi phí trong [Google AI Studio](https://aistudio.google.com/rate-limit) trước khi chạy. Gemini chỉ đề xuất đích cho dẫn chiếu mà quy tắc chưa phân giải được; đề xuất được đánh dấu `review_required` và không ghi đè quyết định của quy tắc. StrucChunk và Legal KG chỉ dùng dẫn chiếu nội bộ do quy tắc phân giải. Cache lưu ngữ cảnh và kết quả, không lưu API key.

## Dữ liệu và cách hoạt động

1. Bộ đọc duyệt đoạn và bảng theo thứ tự DOCX, lưu nhãn đánh số Word, chú thích và ảnh nhúng; không chạy OCR.
2. Cây cấu trúc liên kết các nút với khối nguồn. Dẫn chiếu được nhận diện bằng quy tắc; các trường hợp thiếu đích, trùng nhãn, mơ hồ hoặc trỏ ra ngoài được giữ lại để kiểm tra.
3. Chunk ưu tiên giữ nguyên từng điều, thêm breadcrumb và tối đa ba trích đoạn đích nội bộ đủ điều kiện. Đoạn dài có thể được tách và chồng lấn; cụm dẫn chiếu không bị cắt.
4. Tìm kiếm dùng BM25 và vector BGE-M3, kết hợp thứ hạng bằng RRF. Kết quả là đoạn nguồn và metadata, không phải kết luận pháp lý.

```text
data/
  raw/                          DOCX đầu vào
  extracted/manifest.json       tổng hợp trích xuất
  extracted/<ten_tep>/document.json
  extracted/<ten_tep>/assets/   ảnh nhúng
  strucchunks/manifest.json
  strucchunks/<ten_tep>/chunks.json
  retrieval_index/              chỉ mục tìm kiếm
```

Trong `document.json`, `source` chứa tên và SHA-256; `blocks` lưu đoạn/bảng; `structure.nodes` và `block_owners` lưu cây và vị trí; `references` lưu dẫn chiếu, trạng thái, đích và khoảng ký tự `[start, end)` trong đoạn nguồn. `warnings` và `summary` hỗ trợ rà soát. Chunk giữ `source_segments`, `references` và hash đầu vào để đối chiếu.

Cỡ chunk mặc định là 512 token **ước lượng** theo số ký tự chia 4, không phải tokenizer của model; cấu hình bằng `--chunk-size`, `--overlap`, `--max-cross-refs` và `--excerpt-chars`. `--max-cross-refs 0` tắt trích đoạn; `--context-variants` tạo thêm bản ngữ cảnh và lặp nội dung, có thể ảnh hưởng thống kê BM25. Bước tạo chunk hiện tập trung vào điều, chưa tạo chunk cho phần đầu, phần ký hoặc phụ lục.

## Đánh giá (giai đoạn đầu, đã lưu trữ)

*Phần này mô tả bộ đánh giá đầu tiên của StrucChunk. Kết quả của luận văn dùng bộ so sánh chung `scripts/evaluation/compare_strucchunk_legal_kg.py`, xem [tai_lap.md](tai_lap.md). Báo cáo cũ được chuyển vào `data/evaluation/archive/`.*

Sau khi xây dựng index:

```powershell
python -m scripts.evaluation.build_reference_questions   # ghi đè data/ban_goc_20261210/evaluation/reference_questions_v2.json: chỉ chạy khi cần dựng lại v2
python -m scripts.legal_extractor.evaluate --output data/evaluation/archive/report_v2.json
```

Bộ câu hỏi gồm 120 câu theo mẫu; báo cáo phân biệt câu có đích nằm cùng chunk và khác chunk. Nhãn được tạo từ chính bộ phân giải của dự án, chưa được chuyên gia rà độc lập. Do đó, kết quả mở rộng dẫn chiếu không phải phép đo độc lập độ chính xác của bộ phân giải.

## Giới hạn

Các quy tắc được xây dựng cho tập DOCX hiện có và không bảo đảm nhận diện đầy đủ mọi dạng văn bản, dẫn chiếu, bảng hay phụ lục. Các nhãn biểu mẫu, điều kiện và dữ liệu kỹ thuật chỉ là ứng viên heuristic. Dẫn chiếu được phân giải vẫn cần đối chiếu ngữ cảnh và văn bản gốc; trích đoạn có thể bị cắt. Công cụ không diễn giải hiệu lực, không liên kết các văn bản khác nhau và không xử lý OCR cho hình ảnh.
