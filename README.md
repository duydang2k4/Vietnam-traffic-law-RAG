# Trích xuất văn bản pháp luật giao thông

Bộ công cụ đọc các tệp DOCX trong `data/raw`, lưu nội dung theo thứ tự nguồn, dựng cấu trúc văn bản và tìm dẫn chiếu nội bộ. Phần này kết thúc ở dữ liệu trích xuất: **không chia chunk, không embedding, không xây dựng hệ thống RAG, không xác định hiệu lực hay hợp nhất văn bản**.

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
python -m legal_extractor
```

Đổi đường dẫn nguồn hoặc đích:

```powershell
python -m legal_extractor --input data/raw --output data/extracted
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
python -m legal_extractor --gemini --gemini-model gemini-3.5-flash-lite --gemini-rpm 2 --gemini-max-requests 20
```

`gemini-3.5-flash-lite` là giá trị mặc định có Free tier theo [bảng giá Gemini](https://ai.google.dev/gemini-api/docs/pricing), nhưng model khả dụng và quota thực tế phụ thuộc project và có thể thay đổi. Kiểm tra lại trước khi chạy; project có bật thanh toán có thể phát sinh chi phí theo cấu hình tài khoản. `--gemini-rpm` chỉ giãn cách request của **một tiến trình**, mặc định 2 request/phút; `--gemini-max-requests` giới hạn số lần gọi của một lượt chạy, mặc định 20 và tính cả retry. Đây là giới hạn tự đặt, không phải cam kết quota Google. Google áp quota theo project với các giới hạn RPM, TPM và RPD; các ứng dụng/key khác cùng project cũng dùng chung quota. Xem [tài liệu rate limits](https://ai.google.dev/gemini-api/docs/rate-limits).

Khi gặp HTTP 429, công cụ dừng gọi Gemini trong lượt chạy vì có thể đã hết quota ngày, giữ nguyên kết quả rule-based và ghi lý do vào manifest. Với lỗi máy chủ tạm thời, retry có giới hạn, backoff và tôn trọng `Retry-After` dạng giây. Cache phản hồi theo hash model + ngữ cảnh ở `data/extracted/.gemini-cache.json` để tránh gọi lặp. Tệp cache chứa ngữ cảnh và kết quả, không chứa API key. Lệnh không sử dụng Google Search grounding.

Chỉ các ứng viên có tập đích giới hạn mới được gửi đi; các trường hợp khác vẫn giữ trạng thái chưa phân giải. Việc dùng Gemini sẽ gửi đoạn liên quan đến Google; theo [trang giá của Google](https://ai.google.dev/gemini-api/docs/pricing), nội dung Free tier có thể được dùng để cải thiện sản phẩm. Đã có một lượt kiểm thử trực tuyến trên các ứng viên của tập dữ liệu và một tình huống tổng hợp; mỗi lượt chạy tiếp theo vẫn phụ thuộc API key, model và quota thực tế. Các kiểm thử giả lập kiểm tra thêm việc chặn ID/bằng chứng không hợp lệ và dừng khi gặp 429. Trong manifest, `requests` là số request mới của lượt đó, còn `cache_hits` là số phản hồi được dùng lại từ cache.

### Kiểm tra chéo dẫn chiếu nội bộ bằng Gemini

Regex vẫn là nguồn quyết định `span` và `target_ids`. Gemini chỉ được dùng như một người chấm thứ hai cho những dẫn chiếu nội bộ mà điều phải suy ra từ ngữ cảnh. Đó là các trường hợp sau: cụm không tự ghi “Điều N” trong khi đoạn có nhắc điều khác, cụm có `article_context`, cụm chưa phân giải xong, và đoạn có ngoặc. Dẫn chiếu tới phụ lục và tới văn bản khác không được gửi.

```powershell
# Trong lúc trích xuất
python -m legal_extractor --gemini-verify --gemini-max-requests 30
# Hoặc trên kết quả đã trích xuất; --dry-run chỉ đếm đoạn và request
python -m legal_extractor.verify --input data/extracted --dry-run
python -m legal_extractor.verify --input data/extracted --gemini-max-requests 30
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
