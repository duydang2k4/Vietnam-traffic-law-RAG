# Trích xuất văn bản pháp luật giao thông

Bộ công cụ đọc các tệp DOCX trong `data/raw`, lưu nội dung theo thứ tự nguồn, dựng cấu trúc văn bản và tìm dẫn chiếu nội bộ. Các lệnh riêng có thể tạo chunk theo cấu trúc, bổ sung ngữ cảnh dẫn chiếu và tìm kiếm hybrid BM25 + BGE-M3 + RRF. Dự án chưa sinh câu trả lời bằng LLM, xác định hiệu lực hay hợp nhất văn bản.

## Phân tích cấu trúc và dữ liệu

Theo [Điều 63 Nghị định 78/2025/NĐ-CP](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-78-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-luat-ban-hanh-van-ban-quy-pham-phap-luat-119250408202647634.htm), bố cục có thể gồm phần, chương, mục, tiểu mục, điều, khoản và điểm; không phải văn bản nào cũng có đủ các cấp. Cây trong công cụ vì vậy cho phép bỏ qua các cấp không xuất hiện, thay vì giả định mọi văn bản có cùng một khung. Điều và khoản bổ sung có thể có hậu tố chữ như `5a`.

Ngoài thân quy phạm còn có phần đầu, căn cứ ban hành, tên văn bản, phần ký và phụ lục. Những phần này được giữ trong các khối nguồn; phần đầu được đưa vào nút `preamble`, còn phần ký được nhận diện ở một số dạng thường gặp và đưa vào `closing`. Không suy diễn ngày hiệu lực, văn bản thay thế hay pháp luật đang áp dụng từ nội dung đó.

Khảo sát tập dữ liệu ban đầu cho thấy:

- Bộ dữ liệu hiện tại có 7 văn bản DOCX: 2 luật, 3 nghị định và 2 thông tư, cùng một tệp phụ lục riêng của Thông tư 65. Tổng số điều của bảy văn bản lần lượt là 86, 89, 39, 55, 43, 12 và 11.
- Nghị định 151 có 4 phụ lục, gồm quy định kỹ thuật và biểu mẫu; Nghị định 94 có 19 phụ lục, gồm chương trình, biểu mẫu, bảng và mẫu biển. Các tệp có hình nhúng, trong đó có WMF và PNG.
- Thông tư 38 dùng đánh số tự động Word cho khoản và điểm. Nếu chỉ nối các phần tử văn bản trong XML, số hiển thị của các đoạn này sẽ biến mất. Bộ đọc khôi phục nhãn từ `numbering.xml` và lưu nhãn riêng; nguyên văn đoạn không bị thêm số vào. Phụ lục riêng của Thông tư 65 có tiêu đề và mẫu số 01 nằm trong bảng, còn mẫu số 02 bắt đầu bằng một đoạn riêng.
- Nghị định 168 có danh sách dẫn chiếu dài: số điều có thể đứng ở cuối chuỗi `điểm … khoản …; … Điều 6` hoặc trước nhóm `Điều 13 (điểm … khoản …)`. Cùng một tệp còn chứa các đoạn sửa đổi văn bản khác, trong đó “Điều này” có thể thuộc văn bản được sửa đổi.

Các số liệu trên phản ánh các tệp đầu vào trong workspace, không phải đánh giá tính chính thức hoặc hiệu lực của chúng.

## Luồng xử lý

1. Đọc DOCX như gói OOXML, kiểm tra SHA-256 và duyệt đoạn/bảng theo thứ tự trong `word/document.xml`. Lưu văn bản, tab/ngắt dòng, định danh nguồn, nhãn số Word, các ô và hàng, `gridSpan`, `vMerge`, ảnh, chú thích chân/cuối trang. Ảnh nhúng được sao chép ra `assets/`; không chạy OCR.
2. Tạo các nút phần/chương/mục/tiểu mục/điều/khoản/điểm và phụ lục. Mỗi nút trỏ tới khối nguồn; mỗi khối và đoạn trong bảng có chủ sở hữu. Phần đánh số trong trích dẫn sửa đổi được giữ ở nút chứa nó và không tự động trở thành điều/khoản của văn bản đang đọc. Số trùng được giữ với hậu tố ID và cảnh báo, không âm thầm chọn một nút.
3. Xác định phạm vi phụ lục, tiêu đề và nhóm loại có thể cùng xuất hiện. Lưu bảng theo cấu trúc hàng/ô, cột và ô gộp; đề xuất các ô hàng đầu làm tiêu đề để người dùng kiểm tra. Với phụ lục kỹ thuật, đánh dấu các biểu thức số kèm đơn vị nguyên văn; với biểu mẫu, gom các khối theo tiêu đề mẫu và phát hiện trường có dấu điền; với danh mục/bảng phân loại, giữ các mục và bảng liên quan. Những đoạn có từ chỉ điều kiện, ngoại lệ hoặc yêu cầu được lưu làm **ứng viên điều kiện**, cùng ghi chú và vị trí nguồn. Các nhãn và ứng viên này là heuristic, không khẳng định đã hiểu chính xác mọi quy tắc kỹ thuật hay ý nghĩa bảng.
4. Regex phát hiện từng cụm dẫn chiếu, kể cả trong ô bảng; dùng cây và ngữ cảnh xung quanh để xác định chương, mục, điều, khoản, điểm hoặc phụ lục. Dẫn chiếu chương/mục được nhận diện khi viết hoa như trong văn bản quy phạm (`Chương II`, `Chương này`, `Mục 1 Chương III`; `Mục 2` hiểu là mục của chương hiện tại); tiêu đề in hoa như `CHƯƠNG I` trong phụ lục và `mục 4 của Biên bản` không được coi là dẫn chiếu. `khoản trên`, `điểm nêu trên` được giữ là ứng viên mơ hồ; `điểm trên lộ trình`, `điểm trên Trang thông tin` dùng “trên” làm giới từ nên không được tạo dẫn chiếu. Danh sách, khoảng `đến`, `Điều này`, `khoản này`, số điều chung ở cuối danh sách và nhóm trong ngoặc được xử lý bằng quy tắc. Số điều ở cuối danh sách áp dụng cho các phần tử đứng trước, ngăn bởi `;`, hoặc bởi `,`/`và`/`hoặc` khi điều đó đi kèm khoản/điểm: trong `điểm b khoản 5, điểm c khoản 9 Điều 7`, cả hai điểm thuộc Điều 7; còn `khoản 1 và Điều 5` là khoản 1 của điều hiện tại và toàn bộ Điều 5. Chỉ điều có tiêu đề dạng “Sửa đổi, bổ sung … Luật/Nghị định/…” mới được coi là điều sửa đổi văn bản khác. Đích chỉ được chấp nhận nếu nút tồn tại duy nhất. Dẫn chiếu có tên văn bản khác, số trùng, phạm vi không rõ, nội dung sửa đổi và đích bị thiếu được giữ lại với trạng thái thích hợp để rà soát.
5. Tùy chọn, chỉ gửi **một ứng viên mơ hồ** cùng đoạn ngắn và tối đa 12 nút ứng viên cho Gemini. Gemini có thể kết luận cụm đó không phải dẫn chiếu pháp lý. Với tập dữ liệu hiện tại, sau khi luật nhận diện “trên” được siết lại, không còn ứng viên nào đủ điều kiện gửi Gemini; bước này là lưới an toàn cho văn bản mới. Kết quả phải trích đúng bằng chứng có trong ngữ cảnh và chọn ID nằm trong danh sách. Kết luận do LLM đề xuất được gắn `review_required: true`: kiểm tra cấu trúc không chứng minh mô hình hiểu đúng pháp lý.

Bộ trích xuất dùng nhãn điểm có trong nguồn, kể cả nhãn bổ sung như `a1` hoặc `đ2`; không tự sửa hay suy luận lại nhãn dựa trên thứ tự chữ cái. Đích bị thiếu hoặc trùng được ghi nhận để kiểm tra nguồn.

Ví dụ: `các điểm a, b khoản 1 và khoản 2 Điều 1` được gắn vào hai điểm của khoản 1 và toàn bộ khoản 2 của Điều 1. Với `Điều 13 (điểm a khoản 4; điểm a khoản 6)`, cả hai điểm thuộc Điều 13; vị trí cụm `Điều 13` được lưu thêm trong `article_context`.

## Chạy

Yêu cầu Python 3.10 trở lên. Bộ đọc và Gemini REST dùng thư viện chuẩn Python, không cần cài thư viện hoặc tạo môi trường ảo.

```powershell
python -m scripts.legal_extractor
```

Đổi đường dẫn nguồn hoặc đích:

```powershell
python -m scripts.legal_extractor --input data/raw --output data/extracted
```

Nguồn mặc định chỉ tìm các tệp `*.docx` trực tiếp trong thư mục, bỏ qua tệp khóa `~$…`. Từng tệp được xử lý độc lập; nếu một tệp lỗi, các tệp còn lại vẫn tiếp tục và `manifest.json` ghi lại lỗi. Lệnh trả mã khác 0 khi có tệp lỗi.

Tệp có tên bằng tên văn bản gốc thêm hậu tố `_phu_luc` trước `.docx` được nhận diện là phụ lục riêng; ví dụ `thong_tu_65_2024_tt_bca.docx` và `thong_tu_65_2024_tt_bca_phu_luc.docx`. So khớp không phân biệt chữ hoa, chữ thường. Hai tệp giữ kết quả và tài nguyên riêng, liên hệ hai chiều được ghi bằng tên tệp trong `source` và `manifest.json`. Đây là liên hệ theo quy tắc đặt tên, cần đối chiếu nguồn khi cần xác nhận nội dung pháp lý. Nếu không tìm thấy tệp gốc, phụ lục vẫn được xử lý và có cảnh báo `annex_parent_file_missing`.

Nếu tệp phụ lục không có tiêu đề phụ lục đánh số ở đoạn cấp cao nhất, toàn bộ tệp được giữ dưới một nút `annex:file` không tự đặt số. Tiêu đề phụ lục không đánh số có thể được đọc từ đoạn nằm trong bảng. Các tiêu đề phụ lục đánh số ở đoạn cấp cao nhất vẫn được tách như bình thường. Một biểu mẫu bắt đầu trong bảng có thể dùng ID đoạn trong ô làm tiêu đề và ID của bảng làm khối nội dung; khi nhiều mẫu cùng nằm trong một bảng, khối bảng có thể xuất hiện trong nhiều nhóm mẫu.

Liên hệ theo tên tệp chưa tạo liên kết dẫn chiếu giữa hai tệp: `references` và `target_ids` vẫn chỉ có phạm vi trong từng kết quả `document.json`. Việc tạo liên kết từ cụm như “mẫu số 01 Phụ lục” ở văn bản gốc tới biểu mẫu trong tệp riêng cần xử lý thêm.

Kiểm thử:

```powershell
python -m unittest discover -s tests -v
```

## Gemini tùy chọn

Mặc định không có yêu cầu mạng và không cần API key. Nếu muốn xử lý các ứng viên đủ điều kiện, tạo API key cho project Gemini Free tier và kiểm tra model cùng quota thực tế trong [Google AI Studio](https://aistudio.google.com/rate-limit). Sao chép `.env.example` thành `.env`, sau đó dán key vào dòng `GEMINI_API_KEY=` trong `.env`:

```powershell
Copy-Item .env.example .env
```

Chạy lệnh sau tại thư mục gốc của dự án. Nếu đã đặt biến môi trường `GEMINI_API_KEY`, giá trị đó được ưu tiên hơn `.env`.

```powershell
python -m scripts.legal_extractor --gemini --gemini-model gemini-3.5-flash-lite --gemini-rpm 2 --gemini-max-requests 20
```

`gemini-3.5-flash-lite` là giá trị mặc định có Free tier theo [bảng giá Gemini](https://ai.google.dev/gemini-api/docs/pricing), nhưng model khả dụng và quota thực tế phụ thuộc project và có thể thay đổi. Kiểm tra lại trước khi chạy; project có bật thanh toán có thể phát sinh chi phí theo cấu hình tài khoản. `--gemini-rpm` chỉ giãn cách request của **một tiến trình**, mặc định 2 request/phút; `--gemini-max-requests` giới hạn số lần gọi của một lượt chạy, mặc định 20 và tính cả retry. Đây là giới hạn tự đặt, không phải cam kết quota Google. Google áp quota theo project với các giới hạn RPM, TPM và RPD; các ứng dụng/key khác cùng project cũng dùng chung quota. Xem [tài liệu rate limits](https://ai.google.dev/gemini-api/docs/rate-limits).

Khi gặp HTTP 429, công cụ dừng gọi Gemini trong lượt chạy vì có thể đã hết quota ngày, giữ nguyên kết quả rule-based và ghi lý do vào manifest. Với lỗi máy chủ tạm thời, retry có giới hạn, backoff và tôn trọng `Retry-After` dạng giây. Cache phản hồi theo hash model + ngữ cảnh ở `data/extracted/.gemini-cache.json` để tránh gọi lặp. Tệp cache chứa ngữ cảnh và kết quả, không chứa API key. Lệnh không sử dụng Google Search grounding.

Chỉ các ứng viên có tập đích giới hạn mới được gửi đi; các trường hợp khác vẫn giữ trạng thái chưa phân giải. Việc dùng Gemini sẽ gửi đoạn liên quan đến Google; theo [trang giá của Google](https://ai.google.dev/gemini-api/docs/pricing), nội dung Free tier có thể được dùng để cải thiện sản phẩm. Đã có một lượt kiểm thử trực tuyến trên các ứng viên của tập dữ liệu và một tình huống tổng hợp; mỗi lượt chạy tiếp theo vẫn phụ thuộc API key, model và quota thực tế. Các kiểm thử giả lập kiểm tra thêm việc chặn ID/bằng chứng không hợp lệ và dừng khi gặp 429. Trong manifest, `requests` là số request mới của lượt đó, còn `cache_hits` là số phản hồi được dùng lại từ cache.

### Kiểm tra chéo dẫn chiếu nội bộ bằng Gemini

Regex vẫn là nguồn quyết định `span` và `target_ids`. Gemini chỉ được dùng như một người chấm thứ hai cho những dẫn chiếu nội bộ mà điều phải suy ra từ ngữ cảnh. Đó là các trường hợp sau: cụm không tự ghi “Điều N” trong khi đoạn có nhắc điều khác, cụm có `article_context`, cụm chưa phân giải xong, và đoạn có ngoặc. Dẫn chiếu tới phụ lục và tới văn bản khác không được gửi.

```powershell
# Trong lúc trích xuất
python -m scripts.legal_extractor --gemini-verify --gemini-max-requests 30
# Hoặc trên kết quả đã trích xuất; --dry-run chỉ đếm đoạn và request
python -m scripts.legal_extractor.verify --input data/extracted --dry-run
python -m scripts.legal_extractor.verify --input data/extracted --gemini-max-requests 30
```

- **Chấm mù:** Gemini không được thấy đích regex đã gán, mà tự xác định đích của từng cụm theo nhãn (Điều/khoản/điểm, Chương/Mục). Ở lần thử đầu, khi cho xem đích của regex, mô hình có xu hướng đồng ý theo và bỏ sót lỗi.
- **Kiểm chứng cục bộ:** nhãn do Gemini trả về được ánh xạ sang nút có thật trong cây. Bằng chứng phải là chuỗi chép nguyên văn từ đoạn; được phép lược giữa bằng `...`, `…` hoặc `[...]`.
- **Không ghi đè:** kết quả nằm trong `references[].verification`, gồm `outcome`, `llm_target_ids` và `review_required`. Các giá trị `outcome`:
  - `confirmed`: Gemini đồng ý với regex.
  - `disputed`: Gemini đề xuất đích khác có trong cây.
  - `disputed_unmapped`: đích Gemini đề xuất không ứng với nút duy nhất nào.
  - `disputed_not_reference`: Gemini cho rằng cụm không phải dẫn chiếu nội bộ.
  - `llm_not_internal`: regex không gán được và Gemini cho rằng cụm trỏ ra ngoài văn bản.
  - `uncertain`: Gemini không đủ căn cứ để kết luận.
  - `invalid_evidence`: bằng chứng không phải chuỗi chép nguyên văn từ đoạn.
  - `not_checked`: request không thành công.
- **Gửi theo lô** khoảng 8 đoạn mỗi request, có cache theo nội dung prompt. Một phản hồi hỏng hoặc bị cắt chỉ làm bỏ qua lô đó, không dừng cả lượt chạy. Các cụm Gemini cho là bị bỏ sót được ghi vào `verification_missed`; tổng hợp nằm trong `summary.verification` và `verification_report.json`.

Đo với `gemini-3.5-flash-lite` trên tập dữ liệu này, tháng 12/2026, mỗi lượt khoảng 21–24 request:

| Kết quả regex được kiểm tra | Lỗi regex trong nhóm được gửi | Gemini gắn cờ | Gắn cờ kèm đích đúng | Báo động giả |
|---|---|---|---|---|
| Phiên bản 0.2.0, trước khi sửa quy tắc danh sách/ngoặc | 17 | 16 | 14 | 3 / 338 |
| Phiên bản hiện tại | 0 (không phát hiện thêm) | — | — | 6 / 389 |

Cả 6 ca bị phản biện trên phiên bản hiện tại đều đã được đọc lại và đều là lỗi của mô hình:
- nhầm điều trong danh sách ngăn bởi `;`;
- đọc “điểm đ” thành “điểm d”;
- gọi Điều 56 của luật khác là dẫn chiếu nội bộ.

Ngoài ra, khoảng 6% câu trả lời bị loại vì bằng chứng là cụm tự ghép, không có nguyên văn trong đoạn. Vì vậy cần hiểu kết quả theo hướng sau. Bước này phát hiện tốt lỗi gắn sai điều của regex, nên hữu ích khi thêm văn bản mới hoặc sửa quy tắc. Mọi `review_required: true` vẫn cần người đọc lại. Đây chưa phải số đo trên tập nhãn chuẩn độc lập: “đáp án” là kết quả regex đã sửa và rà tay.

## Tạo chunk theo cấu trúc và dẫn chiếu

Bước tùy chọn này vận dụng ba ý tưởng của [StrucChunk](https://arxiv.org/html/2610.26313v1) và [mã nguồn của tác giả](https://github.com/SinghSuryaDeep/legal-rag-strucchunk-1): ưu tiên giữ nguyên một điều, đặt đường dẫn cấu trúc trước nội dung, và thêm trích đoạn của đích dẫn chiếu trước khi lập chỉ mục. Đây là triển khai riêng cho dữ liệu DOCX và cấu trúc Điều/khoản/điểm của dự án; không sử dụng lại regex tiếng Anh trong repo gốc.

Sau khi đã trích xuất, chạy:

```powershell
python -m scripts.strucchunk --input data/extracted --output data/strucchunks
```

Lệnh chạy cục bộ với thư viện chuẩn, không gọi Gemini hay tải model. Kết quả gồm `manifest.json` và một `<tên_tệp>/chunks.json` cho mỗi tài liệu. Đầu ra đặt ở thư mục riêng; lệnh từ chối ghi vào chính thư mục đầu vào. Có thể điều chỉnh `--chunk-size 512`, `--overlap 0.15`, `--max-cross-refs 3` và `--excerpt-chars 200`; đặt `--max-cross-refs 0` để tạo bộ so sánh không thêm trích đoạn đích. Cờ `--context-variants` (mặc định tắt) bật các bản ngữ cảnh bổ sung mô tả bên dưới.

- Mỗi chunk lấy nội dung từ một **điều** cùng các khoản/điểm bên trong; điều nhỏ được giữ nguyên nếu không vượt 1,5 lần kích thước cấu hình. Điều dài được tách theo đoạn, câu rồi khoảng trắng nếu cần, có thể lặp một phần đơn vị nguồn giữa các chunk. Cụm dẫn chiếu và số điều chung của danh sách không bị cắt giữa chừng; vì vậy trường hợp không thể tách an toàn có thể vượt ngưỡng. `chunks_over_1_5_limit` ghi lại số trường hợp đó.
- Giới hạn là **ước lượng** `ceil(số ký tự/4)` theo cách tiếp cận trong bài báo, không phải số token của BGE-M3 hoặc model cụ thể. Đường dẫn cấu trúc hiển thị rút ngắn mỗi tiêu đề quá 80 ký tự; ID nút và nội dung gốc vẫn có thể đối chiếu trong `document.json`.
- Mỗi chunk giữ `source_segments`, `references` và `article_node_id`. Mỗi segment có `block_id`, nút sở hữu và khoảng `[start, end)` trong văn bản đoạn nguồn; `source.sha256` là hash DOCX, còn `input_document_sha256` là hash chính xác của JSON đầu vào. Chunk bắt đầu giữa điều ghi thêm khoản/điểm bắt đầu để giữ ngữ cảnh; thông tin này không có nghĩa toàn bộ chunk chỉ thuộc khoản/điểm đó. Nếu số điều chung đứng ở phần khác của đoạn nguồn sau khi chia, `article_context` lưu và hiển thị lại số điều đó kèm vị trí gốc.
- `cross_reference_context` chỉ thêm trích đoạn cho dẫn chiếu `resolved` có phạm vi nội bộ, đích tồn tại và không bị đánh dấu cần rà soát hoặc bị phản biện. Đích đã có đầy đủ trong chính chunk không bị lặp; cùng một đích chỉ thêm một lần, tối đa ba đích trên mỗi chunk theo mặc định. Như bài báo, các đích vượt giới hạn bị bỏ qua và được đếm vào `not_in_context`. Trong văn bản chunk, mỗi trích đoạn được gắn nhãn ngắn trong văn bản (ví dụ `Điều 6 khoản 3 điểm d`); đường dẫn cấu trúc đầy đủ của đích nằm trong trường `target_breadcrumb`. Khi bật `--context-variants`, công cụ tạo thêm các bản ngữ cảnh có cùng `source_chunk_id` và `source_segments`, nhưng `context_variant_index` khác nhau, để giữ các đích còn lại. Chế độ này lặp lại nội dung chunk (với Nghị định 168/2024: 359 bản bổ sung trên 248 chunk nguồn, có chunk xuất hiện tới 32 lần), nên ứng dụng tìm kiếm phải gom kết quả theo `source_chunk_id`, và thống kê BM25 sẽ khác với chế độ mặc định. Các dẫn chiếu khác vẫn nằm trong `references`, nhưng không tự động mở rộng. `invalid_evidence` nói về bằng chứng của Gemini; bản thân trạng thái này không biến đích do quy tắc xác định thành kết quả đã xác minh.
- `summary.target_occurrences` đếm các cặp dẫn chiếu–đích đủ điều kiện theo từng chunk nguồn, sau khi gộp các bản ngữ cảnh: đích đã có nguyên nội dung trong chunk, đã được thêm trích đoạn, hoặc không có trong ngữ cảnh. Con số này có thể đếm lặp khi các chunk nguồn chồng lấn, không đo độ chính xác pháp lý hay tỷ lệ tìm kiếm đúng. `source_chunks` và `extra_context_views` cho biết số chunk nguồn và số bản ngữ cảnh bổ sung.
- Trích đoạn đích tối đa 200 ký tự, là các lát nguyên văn có `source_segments` riêng, **không phải bản tóm tắt pháp lý đầy đủ**. Trường `truncated` và dấu `…` báo phần bị cắt. Nội dung bảng trong điều được lấy theo thứ tự đoạn trong ô, không diễn giải quan hệ hàng/cột. Phần đầu, phần ký và phụ lục vẫn có trong dữ liệu trích xuất, nhưng chưa tạo chunk trong bước tập trung vào các điều này.

## Tìm kiếm BM25 + BGE-M3 + RRF

Bước tìm kiếm tùy chọn dựa trên [StrucChunk](https://arxiv.org/html/2610.26313v1): BM25 bằng `bm25s`, vector BGE-M3 chuẩn hóa L2 với FAISS `IndexFlatIP`, và kết hợp hai danh sách bằng RRF với `k=60`. Khi hai kết quả có cùng điểm RRF (thường gặp khi hai nhánh chọn hạng 1 khác nhau), kết quả có hạng dense tốt hơn đứng trước, sau đó xét hạng BM25; thứ tự không phụ thuộc tên tệp. Tokenizer BM25 chuẩn hóa Unicode NFC, chuyển chữ thường và giữ dấu tiếng Việt, số điều cùng các nhãn một ký tự như điểm `a`, `đ`; không dùng danh sách stopword tiếng Anh. Cách tách này theo từ đơn giản, chưa phải bộ phân đoạn từ tiếng Việt chuyên dụng.

Cài các thư viện tùy chọn trong môi trường Python của dự án:

```powershell
python -m pip install -r requirements-retrieval.txt
```

Để dùng NVIDIA GPU cần bản PyTorch có CUDA phù hợp với driver. Ví dụ với Python 3.13 và driver hỗ trợ CUDA 13.2:

```powershell
python -m pip install "torch==2.15.0+cu132" --index-url https://download.pytorch.org/whl/cu132
```

Model mặc định là `BAAI/bge-m3` tại revision `5617a9f61b028005a4858fdac845db406aefb181`. Các lệnh chỉ đọc cache model theo mặc định và đặt `HF_HUB_OFFLINE=1` (nếu biến này chưa được đặt) để không gửi request tới Hugging Face Hub; thêm `--download-model` khi cần tải lần đầu. Bước này có thể tải model dung lượng lớn. `--device auto` chọn CUDA nếu PyTorch nhận GPU, còn lại dùng CPU; `--precision auto` dùng FP16 trên CUDA và FP32 trên CPU. Có thể chỉ định `--device cpu` hoặc `--device cuda`, `--precision float32` hoặc `--precision float16`; với GPU 4 GB nên bắt đầu bằng `--batch-size 1`. Index ghi lại revision và độ chính xác để câu hỏi được mã hóa nhất quán.

```powershell
# Toàn bộ văn bản đã chunk; các tệp phụ lục riêng được bỏ qua
python -m scripts.legal_extractor.retrieval build --input data/strucchunks --index data/retrieval_index

# Hoặc chỉ lập chỉ mục một văn bản
python -m scripts.legal_extractor.retrieval build --input data/strucchunks/luat_36_2024_qh15_v1/chunks.json --index data/retrieval_index/luat_36

# Nếu đã có index Luật 36, dùng lại các vector giống hệt khi lập index toàn bộ
python -m scripts.legal_extractor.retrieval build --input data/strucchunks --index data/retrieval_index --reuse-index data/retrieval_index/luat_36

# Tìm kiếm; dùng --mode bm25 hoặc --mode dense để so sánh từng nhánh
python -m scripts.legal_extractor.retrieval search --index data/retrieval_index/luat_36 --query "quy tắc giao thông tại nơi đường giao nhau" --top-k 5
```

`--json` trả các chunk khớp kèm `source_segments`, `references`, `cross_reference_context` và điểm/rank của từng nhánh. Mặc định mỗi nhánh xét `2 × top-k` chunk nguồn; `--candidate-k` và `--rrf-k` cho phép thay đổi. Nếu các bản ngữ cảnh có cùng `source_chunk_id`, mỗi nhánh gộp chúng trước RRF; kết quả giữ cả hai bản khớp tốt nhất nếu BM25 và dense chọn khác nhau. Tuy vậy, nếu index có các bản ngữ cảnh lặp, thống kê tần suất của BM25 vẫn chịu ảnh hưởng bởi sự lặp đó.

Trong ứng dụng Python, có thể nạp model một lần để tìm nhiều câu hỏi:

```python
from pathlib import Path
from scripts.legal_extractor.retrieval import load_encoder_for_index, load_index

index = load_index(Path("data/retrieval_index"))
encoder = load_encoder_for_index(index)
result = index.search("Nhường đường tại nơi giao nhau", encoder=encoder, top_k=5)
```

Mỗi lần lập chỉ mục tạo một generation mới và chỉ cập nhật `current.json` sau khi ghi xong. Index ghi hash của các tệp chunk đầu vào và các thành phần index; khi chunk thay đổi, tìm kiếm yêu cầu lập lại index. `--allow-stale` chỉ dành cho trường hợp chủ ý dùng bản snapshot cũ. `--reuse-index` chỉ dùng lại vector khi nguyên văn chunk, model, revision, độ chính xác và giới hạn token khớp; thống kê `reused_embeddings` ghi số vector được dùng lại. Index được lưu dưới `data/retrieval_index/` và không đưa vào Git.

BGE-M3 có giới hạn token riêng; chương trình kiểm tra tokenizer thực tế và báo lỗi nếu một chunk vượt giới hạn, thay vì âm thầm cắt. Đầu ra tìm kiếm là các đoạn và metadata để đối chiếu nguồn, chưa phải câu trả lời pháp lý hay xác nhận hiệu lực.

`--expand-references N` gắn thêm cho mỗi kết quả tối đa N chunk đầy đủ của các khoản/điểm mà chunk đó dẫn chiếu (cùng văn bản, một bước, cùng điều kiện như trích đoạn: `resolved`, nội bộ, không bị đánh dấu rà soát). Khác trích đoạn 200 ký tự, phần này trả nguyên chunk đích; đích đã nằm trong chính chunk được bỏ qua. Thứ hạng không thay đổi. Mặc định là 0 (tắt), giống bài báo.

## Đánh giá trên bộ câu hỏi dẫn chiếu

`data/evaluation/build_reference_questions.py` sinh `reference_questions_v2.json` (120 câu; `v1` được giữ nguyên). So với v1, mỗi câu có thêm:

- `question_no_quote`: cùng ý hỏi nhưng không chép nguyên văn đoạn nguồn. Đây là câu theo mẫu, không phải câu người dùng viết.
- Nhãn không phụ thuộc cách chia chunk: theo đoạn (`gold_source_block_ids`, `gold_evidence[].block_ids`) và theo điều (`gold_target_articles`, chỉ gồm điều đích, không gồm điều nguồn).
- `label_check`: đối chiếu số điều/khoản/điểm trong cụm dẫn chiếu (kể cả số điều chung `article_context`) với nhãn. Phép kiểm tra này chỉ bắt lỗi số hiệu; nhãn vẫn đến từ bộ phân giải của dự án và vẫn cần chuyên gia rà.

```powershell
python data/evaluation/build_reference_questions.py
python -m scripts.legal_extractor.evaluate --output data/evaluation/report_v2.json
```

Báo cáo tách `cross_chunk` (đích nằm ở chunk khác nguồn, 49 câu) với `same_chunk` (71 câu, tìm được nguồn là có đích). Nên dùng `cross_chunk` làm chỉ số chính. `targets_all@k` đúng khi mọi đích có ít nhất một đoạn trong top-k; `articles_all@k` là mức lỏng hơn theo điều. Mỗi chế độ được đo hai lần: `plain` và `expanded` (tính cả `--expand-references 3`). Vì phần mở rộng dùng chính các dẫn chiếu đã sinh ra nhãn, mức tăng của `expanded` là giới hạn trên khi bộ phân giải đúng, không phải số đo độc lập.

### So sánh cách chia chunk

Baseline như bài báo: cắt cố định 500 ký tự, không overlap, không breadcrumb, trên đúng các đoạn thuộc điều mà StrucChunk dùng (`scripts/legal_extractor/baseline_chunk.py`). Thêm một cấu hình StrucChunk không có trích đoạn dẫn chiếu để tách đóng góp của từng phần.

```powershell
python -m scripts.legal_extractor.baseline_chunk --output data/baselines/fixed500
python -m scripts.strucchunk --input data/extracted --output data/baselines/strucchunk_noref --max-cross-refs 0
python -m scripts.legal_extractor.retrieval build --input data/baselines/fixed500 --index data/retrieval_index/fixed500
python -m scripts.legal_extractor.retrieval build --input data/baselines/strucchunk_noref --index data/retrieval_index/strucchunk_noref
python -m scripts.legal_extractor.evaluate --index data/retrieval_index/fixed500 --expand-references 0 --output data/evaluation/chunking_comparison/fixed500.json
python -m scripts.legal_extractor.evaluate --index data/retrieval_index/strucchunk_noref --expand-references 0 --output data/evaluation/chunking_comparison/strucchunk_noref.json
python -m scripts.legal_extractor.evaluate --index data/retrieval_index --expand-references 3 --output data/evaluation/chunking_comparison/strucchunk.json
```

Kết quả hybrid trên 120 câu, dạng `question_no_quote`:

| Cấu hình | Chunk | Nguồn @1 | Đủ đích @5 | Đủ đích @10 |
|---|---|---|---|---|
| Cố định 500 ký tự | 1459 | 0,26 | 0,45 | 0,55 |
| StrucChunk, không trích đoạn | 639 | 0,78 | 0,78 | 0,88 |
| StrucChunk đầy đủ | 639 | 0,73 | 0,77 | 0,85 |
| StrucChunk đầy đủ + `--expand-references 3` | 639 | 0,83 | 0,97 | 0,97 |

Chia theo điều kèm breadcrumb cải thiện rõ so với cắt cố định. Trích đoạn 200 ký tự không cải thiện trên bộ này (chênh lệch nằm trong vài câu). Mở rộng dẫn chiếu tăng mạnh nhưng là giới hạn trên như đã nêu. Chunk cố định ngắn hơn nên top-k của baseline chứa ít văn bản hơn; đây là cách so sánh của bài báo, không cân bằng theo số ký tự. Nhãn chưa được chuyên gia rà.

## Kết quả và cách đọc

```text
data/extracted/
  manifest.json
  <ten_tep_nguon>/
    document.json
    assets/...
```

- `source`: tên tệp, SHA-256 và `role` (`document` hoặc `annex`) để đối chiếu đúng phiên bản nguồn. Tệp phụ lục được nhận diện theo tên có `recognized_by: "filename_suffix"` và `parent_filename`; tệp gốc có `annex_filenames` khi tìm thấy phụ lục riêng. Khi không có tệp gốc, `parent_filename` là `null`.
- `blocks`: đoạn và bảng theo thứ tự; bảng chứa hàng, ô, vị trí cột, ô gộp và các khối con. Mỗi đoạn có `id`, `text` và, nếu có, `numbering.label`. Thứ tự block ID có thể có khoảng trống vì một số phần tử OOXML không phải nội dung được bỏ qua.
- `structure.nodes`: cây bằng `id`/`parent_id`, số, tiêu đề, vị trí heading, `block_ids`; các nút phụ lục có thêm bảng, nhóm mẫu, ứng viên điều kiện, ghi chú và số đo kỹ thuật.
- `structure.block_owners`: ánh xạ khối/đoạn sang nút gần nhất. Một bảng thuộc về nút chứa bảng; văn bản từng ô vẫn có ID và vị trí riêng.
- `references`: `source_node_id`, `source_block_id`, `text`, `span`, `scope`, `status`, `target_ids`, lý do và phương pháp. `span` là khoảng `[start, end)` tính theo ký tự Python trong `blocks/.../text` của **đoạn nguồn**, không tính nhãn số tự động. `article_context`, nếu có, chỉ vị trí điều chung ở nơi khác trong cùng đoạn.
- `notes`, `assets`, `warnings` và `summary`: chú thích, tệp ảnh, cảnh báo và thống kê. `summary.annexes` chỉ đếm nút phụ lục trong tệp hiện tại; `related_annex_files` đếm các tệp phụ lục riêng có tên khớp. `manifest.json` tổng hợp từng tệp, các tên tệp liên quan, lỗi và việc dùng Gemini nếu có.

`resolved` là kết quả quy tắc với đích tồn tại; `resolved_by_llm` là đề xuất từ Gemini cần rà soát. `not_reference_by_llm` là cụm được Gemini đánh giá không phải dẫn chiếu và cũng cần rà soát. Khi các đích có cùng nhãn trong nguồn, kết quả Gemini chỉ được lưu trong `llm.proposed_target_ids` và trạng thái vẫn là `ambiguous`. `unresolved`, `partially_resolved`, `ambiguous` và `external` không được coi là liên kết nội bộ hoàn chỉnh. `internal_inferred` cho biết phạm vi nội bộ được suy ra từ cấu trúc thay vì được viết rõ “văn bản này”.

## Giới hạn cần biết

Các quy tắc đang tối ưu cho DOCX trong tập dữ liệu này; chúng không bảo đảm nhận diện hết mọi kiểu viện dẫn, quan hệ ngữ nghĩa hoặc phụ lục của tất cả văn bản. Điều kiện áp dụng, tiêu đề bảng, trường biểu mẫu và số đo được lưu dưới dạng ứng viên kèm bằng chứng, không phải cơ sở dữ liệu sự kiện đã xác minh. Với trích dẫn văn bản khác hoặc trích đoạn sửa đổi, công cụ chưa liên kết liên văn bản và ưu tiên để mơ hồ thay vì tự gán sang văn bản hiện tại. Bản gốc vẫn là nguồn đối chiếu; định dạng trình bày, sơ đồ trong ảnh, biểu thức toán và văn bản nằm trong thành phần OOXML không hỗ trợ có thể cần xử lý riêng. Các nội dung hiệu lực vẫn được giữ trong nguồn, nhưng không được diễn giải thành mốc hiệu lực.

Phần giải thích trong ngoặc không nêu điều/khoản/điểm, như `điểm b, điểm c (trong trường hợp …) khoản 4; khoản 5 Điều 9`, không làm đứt dẫn chiếu hay danh sách; khi nằm giữa điểm, khoản và điều của cùng một dẫn chiếu, nó thuộc `text`/`span` của dẫn chiếu đó. Trong lượt kiểm tra tập dữ liệu hiện tại, hai cụm dẫn đến Điều 56 của Luật Trật tự, an toàn giao thông đường bộ trong Nghị định 168 hiện được ghi `unresolved` thay vì nhận diện phạm vi văn bản ngoài. Các trạng thái và đích do quy tắc tạo ra vẫn cần được rà soát theo ngữ cảnh, kể cả khi đích tồn tại.
