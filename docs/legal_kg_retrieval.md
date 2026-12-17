# Retrieval độc lập với đồ thị cấu trúc pháp luật

Pipeline này triển khai phương pháp retrieval trong [Siddig và cộng sự (2026)](https://arxiv.org/html/2610.13695), đối chiếu với [mã nguồn chính thức](https://github.com/ibrahimssd/structure-driven-legal-kg-rag). Nó không gọi StrucChunk, không dùng chunk hoặc chỉ mục của StrucChunk, và không thay đổi pipeline cũ. Đầu vào là `document.json` từ DOCX Reader, Legal Structure Parser, Metadata Extraction và Citation Parser/Reference Resolver của dự án.

## Quy trình

1. Tạo đồ thị có hướng với các cạnh `has_*` cho cấu trúc và `cites_*` cho dẫn chiếu. ID nút chứa tên văn bản nguồn và ID đơn vị, tránh nhầm các Điều 1 của các văn bản khác nhau. Văn bản, SHA-256 của nguồn, block ID, khoảng ký tự nguồn và trích dẫn phân cấp được giữ để đối chiếu.
2. Tạo các corpus tại cấp `article` (điều), `clause` (khoản), `point` (điểm) hoặc `sentence` (câu). Nhánh không có cấp yêu cầu lùi về cấp gần nhất có nội dung. Câu thuộc điểm được kèm phần mở đầu khoản ở trước điểm; các đoạn nguồn thuộc corpus được giữ riêng với ngữ cảnh lặp lại. `naive100w` là đối chứng khoảng 100 từ liên tiếp, cắt tại ranh giới câu và không mở rộng đồ thị, theo triển khai tham khảo.
3. Mã hóa từng corpus độc lập và xếp hạng cosine bằng FAISS `IndexFlatIP`; mặc định lấy 5 kết quả. Có bốn chế độ sau truy hồi: `base`, `parent`, `cited`, `combined`. Chỉ mở rộng một cạnh từ các câu có trong chunk ban đầu; không tiếp tục đi từ đích vừa mở rộng. Các kết quả mở rộng giữ cạnh, đoạn và trích dẫn có thể kiểm tra. BM25 chỉ là đối chứng tùy chọn, không phải nhánh dense chính của bài báo.
4. Đánh giá recall trích dẫn theo cấp văn bản/điều/khoản/điểm/câu, gộp số hit và mẫu số qua câu hỏi. ToER = 1.000 × recall / số từ trung bình của một chunk trên **toàn bộ corpus**, đếm theo khoảng trắng, không phải tokenizer của model. Biến thể `charged_toer` tính thêm văn bản mở rộng và không tính đúp chunk cơ sở khi văn bản nút cha đã bao gồm nó.

Chỉ dẫn chiếu nội bộ đã được resolver đánh dấu `resolved`, có đích trong đồ thị và không bị yêu cầu rà soát/tranh chấp mới tạo cạnh. Các dẫn chiếu bên ngoài, mơ hồ, thiếu đích hoặc chưa biểu diễn được trong thân điều không trở thành cạnh; thống kê được trả về khi build. Đây là giới hạn của dữ liệu đầu vào, không phải phép xác minh tính đúng đắn pháp lý. Phần đầu, phần ký và phụ lục không được index, giống phạm vi thân điều đang dùng trong dự án.

## Cài đặt và chạy

Chạy tại thư mục gốc; cài `requirements-retrieval.txt` nếu chưa có. Xây dựng không cần model hay kết nối mạng:

```powershell
python -m scripts.legal_extractor --input data/raw --output data/extracted
python -m scripts.legal_kg build --input data/extracted --output data/legal_kg --level all

# Chỉ mục dense độc lập cho cấp câu, dùng model BGE-M3 sẵn có của dự án.
# Với GPU 4 GB có thể dùng batch-size 1. Thêm --download-model nếu model chưa có trong cache.
python -m scripts.legal_kg index --dir data/legal_kg --level sentence --backend sentence-transformers --batch-size 1

python -m scripts.legal_kg search --dir data/legal_kg --level sentence --query "nhường đường tại nơi đường giao nhau" --top-k 5 --expansion combined
```

Kết quả là JSON. Mỗi kết quả có `citation`, `chunk`, `source_segments` và `expansions`; mỗi đoạn nguồn có khoảng ký tự `[start, end)` trong văn bản block gốc. Các tùy chọn `--level point`, `clause`, `article` hoặc `naive100w` cần chỉ mục dense của chính cấp đó. Có thể dùng `--mode bm25` để thử đối chứng từ vựng ngay sau `build`, không cần tạo chỉ mục dense.

Backend `kalm` được để sẵn cho môi trường đủ tài nguyên trong tương lai, dùng last-token pooling và chỉ thêm chỉ dẫn truy vấn, tương ứng mã nguồn tham khảo; chỉ dẫn được đổi sang bài toán giao thông Việt Nam. Model 12B không được tải hay chạy trong cấu hình hiện tại, nên backend này chưa được kiểm thử với model thật trên máy này. `--trust-remote-code` cho phép chạy mã model tải từ nhà cung cấp và chỉ nên bật khi người vận hành tin nguồn đó. Các lần search dùng lại backend/model/revision được lưu trong metadata chỉ mục. BGE-M3 là mặc định và là điều chỉnh thực dụng để chạy trên môi trường dự án, **không phải** tái lập số liệu KaLM-12B của bài báo. Với GPU, BGE-M3 dùng FP16; chạy CPU dùng FP32. Văn bản đưa vào model có thể bị cắt theo giới hạn token của cấp index; kết quả trả về vẫn giữ nguyên nội dung và vị trí nguồn, vì thế không nên hiểu toàn bộ đoạn dài đã được model nhìn thấy khi xếp hạng.

Không tự tải model: chỉ khi có `--download-model`. Sau khi dữ liệu trích xuất thay đổi, chạy lại `build`; nếu corpus thay đổi thì chạy `index` lại cho cấp cần dùng. Khi toàn bộ record corpus không đổi và hash chỉ mục cũ hợp lệ, `build` giữ lại chỉ mục vector và báo cấp được tái sử dụng. Mỗi corpus và chỉ mục được kiểm tra hash để tránh kết hợp với đồ thị cũ hoặc dữ liệu bị thay đổi. `data/legal_kg/` là dữ liệu sinh ra, không được Git theo dõi.

## Đánh giá

```powershell
python -m scripts.legal_kg evaluate --dir data/legal_kg --level sentence --mode dense --field question_no_quote --top-k 5 --output data/legal_kg/evaluation.json
```

Có thể đổi sang `--mode bm25`, hoặc truyền `--questions` là danh sách JSON có `question` và `gold_citations` (mỗi nhãn gồm `document`, `article`, `clause`, `point`, `sentence`; cấp không được chỉ định là `null`). Các trích dẫn ngoài tập văn bản/đích không có trong đồ thị được đếm riêng. Mẫu số ở từng cấp chỉ gồm nhãn có cấp đó. Kết quả có `null` nếu không có nhãn ở cấp đang đo.

Ví dụ nhãn tự chuẩn bị:

```json
{"questions": [{"question": "Câu hỏi cần đánh giá", "gold_citations": [
  {"document": "luat_36_2024_qh15_v1.docx", "article": "22", "clause": "1", "point": null, "sentence": null}
]}]}
```

Bộ `reference_questions_v2.json` mặc định (nay ở `data/ban_goc_20261210/evaluation/`) gồm câu hỏi theo mẫu và nhãn sinh từ chính resolver dùng để xây cạnh. Vì vậy kết quả, đặc biệt ở chế độ `cited`, **không** là đánh giá độc lập về độ đúng của resolver, không tương đương benchmark án lệ Đức của bài báo và không chứng minh cải thiện so với StrucChunk. Cần bộ câu hỏi và nhãn pháp lý độc lập được chuyên gia rà soát để so sánh thực chất.

## Ánh xạ và khác biệt so với nguồn

- Hệ thống Đức dùng Code → § → Absatz → Satz → Nummer → Buchstabe; văn bản Việt Nam hiện có dùng văn bản → điều → khoản → điểm → câu. Tách câu là heuristic và số thứ tự câu chỉ là ID kỹ thuật, không khẳng định đây là cách viện dẫn pháp lý chính thức. Bối cảnh mở đầu khoản được kèm theo các điểm để không bỏ mất điều kiện chung.
- Bài báo mô tả so khớp tiền tố linh hoạt, nhưng `src/metrics.py` của repository chính thức dùng so khớp **nghiêm ngặt tại cấp đang đo**. Mặc định pipeline theo mã đó: một trích dẫn thiếu khoản không tự tính đúng khoản; chunk lớn được ghi nhận các trích dẫn con thực sự nằm trong nội dung của nó. Có thể chọn `evaluate --matching prefix` để tính biến thể linh hoạt theo mô tả bài báo; báo cáo ghi rõ quy tắc sử dụng và hai loại kết quả không nên so trực tiếp.
- Nguồn gốc dùng KaLM-12B và luật/án lệ Đức; kết quả trên dữ liệu Việt Nam và model khác không thể coi là tái lập trực tiếp các con số trong bài báo.
- Không suy đoán hiệu lực, hợp nhất sửa đổi, OCR hoặc tạo liên kết giữa các văn bản khác nhau. Trích dẫn phải được đối chiếu văn bản gốc và bối cảnh pháp lý.
