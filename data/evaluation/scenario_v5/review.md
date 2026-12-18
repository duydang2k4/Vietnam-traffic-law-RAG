# Duyệt nhãn bộ câu hỏi v5 (10 dev, 78 test)

Câu hỏi và nhãn nháp được chuẩn bị với sự hỗ trợ của công cụ AI; tác giả duyệt và quyết định nhãn cuối. Quy tắc nhãn như bộ 122 câu (`scenario_v4/preregistration.md` mục 4 và hai sửa đổi ngày 10/12/2026). **Làm phiếu mù `blind_labelling.md` (15 câu) trước khi đọc phiếu này.** Với mỗi câu: tick nhãn đúng và cần; ghi nhãn thiếu, nhãn thừa, hoặc node bị loại nhưng thực ra cần. Các câu có ⚠ cần tác giả quyết.

---
### D5-001 · dev · xu_phat · NĐ168

**Câu hỏi:** Một người đi xe đạp không dừng lại theo hiệu lệnh của cảnh sát đang điều khiển giao thông tại ngã tư. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:9/clause:2/point:b` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 150.000 đồng đến 250.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / b) Không chấp hành hiệu lệnh, chỉ dẫn của người điều khiển giao thông hoặc người kiểm soát giao thông;

- ~~`NĐ168 article:41/clause:3/point:d`~~ không tính: thẩm quyền xử phạt, câu hỏi không hỏi
- ~~`NĐ168 article:41/clause:4/point:d`~~ không tính: thẩm quyền xử phạt, câu hỏi không hỏi

**Nhận xét:** Đạt. Điều 9 không có hình thức bổ sung, biện pháp khắc phục hay trừ điểm cho hành vi này, nên một nhãn là đủ. Đồng ý loại hai node thẩm quyền.

---

### D5-002 · dev · xu_phat · NĐ168 · ⚠ cần tác giả quyết

**Câu hỏi:** Một người đi xe máy vào ngã tư không có đèn tín hiệu nhưng không nhường đường cho chiếc xe đã đi vào giao lộ trước mình. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

> ⚠ Tác giả xác nhận tình huống thuộc điểm đ khoản 1 (nhường đường chung tại nơi giao nhau), không thuộc các điểm loại trừ c, d khoản 6 hay điểm c khoản 5.

- [x] `article:7/clause:1/point:đ` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 200.000 đồng đến 400.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / đ) Không tuân thủ các quy định về nhường đường tại nơi đường giao nhau, trừ các hành vi vi phạm quy định tại điểm c, điểm d khoản 6 Điều này;

- ~~`NĐ168 article:7/clause:10/point:b`~~ không tính: tình tiết gây tai nạn không có trong câu hỏi
- ~~`NĐ168 article:7/clause:6/point:c`~~ không tính: loại trừ: nhường đường từ đường nhánh ra đường chính
- ~~`NĐ168 article:7/clause:6/point:d`~~ không tính: loại trừ: nhường đường xe đến từ bên phải/vòng xuyến
- ~~`NĐ168 article:7/clause:5/point:c`~~ không tính: chuyển hướng không nhường xe đi ngược chiều: tình huống không có

**Nhận xét:** Nhãn và mức phạt 200.000–400.000 đồng đúng chữ, nhưng **nên sửa câu hỏi**. Điều 22 Luật TTATGTĐB 2024 chỉ có ba quy tắc nhường đường tại nơi giao nhau: đường nhánh nhường đường chính, nơi không có vòng xuyến nhường xe đến từ bên phải, nơi có vòng xuyến nhường xe đến từ bên trái. Luật không có quy tắc "nhường xe đã vào giao lộ trước". Ở ngã tư không đèn, không vòng xuyến, nghĩa vụ thực tế là nhường xe đến từ bên phải, tức **điểm d khoản 6**. Đây chính là node đang bị loại, và nó cần nếu giữ tình huống ngã tư không có báo hiệu: khi đó nhãn phải là `7/6/d` (2–3 triệu đồng) + `7/13/a` (trừ 2 điểm). Nếu muốn giữ đáp án 7.1.đ, hãy đổi tình huống sang một nghĩa vụ nhường đường không thuộc điểm c, d khoản 6.

---

### D5-003 · dev · khac · VBHN58

**Câu hỏi:** Một doanh nghiệp nộp bản sao giấy tờ không khớp với bản chính để xin giấy phép vận tải quốc tế đường bộ Việt – Trung. Giấy phép đã cấp cho doanh nghiệp có thể bị thu hồi không?

- [x] `article:48/clause:1/point:d` — *trường hợp thu hồi*

  > 1. Cơ quan có thẩm quyền cấp giấy phép thu hồi Giấy phép vận tải đường bộ quốc tế giữa Việt Nam và Trung Quốc khi có vi phạm một trong các trường hợp sau: / d) Cung cấp bản sao không đúng với bản chính hoặc thông tin sai lệch trong hồ sơ đề nghị cấp Giấy phép vận tải đường bộ quốc tế giữa Việt Nam và Trung Quốc hoặc có hành vi gian dối để được cấp Giấy phép vận tải đường bộ quốc tế giữa Việt Nam và Trung Quốc.


**Nhận xét:** Đạt.

---

### D5-004 · dev · khac · VBHN58

**Câu hỏi:** Vận tải trung chuyển hành khách là gì: ai được thực hiện, có thu tiền của khách không và đưa khách đi đâu?

- [x] `article:3/clause:2` — *định nghĩa*

  > 2. Vận tải trung chuyển hành khách là hoạt động vận tải không thu tiền của hành khách do đơn vị kinh doanh vận tải hành khách theo tuyến cố định hoặc bến xe khách sử dụng xe ô tô chở người để đón, trả khách đi các tuyến vận tải khách cố định đến bến xe khách hoặc điểm dừng đón, trả khách của tuyến cố định trên địa bàn địa phương hai đầu tuyến.


**Nhận xét:** Đạt. Định nghĩa trả lời đủ cả ba ý của câu hỏi.

---

### D5-005 · dev · khac · VBHN65

**Câu hỏi:** Đơn vị quản lý, sử dụng đường bộ phải làm gì đối với các hành vi xâm phạm kết cấu hạ tầng đường bộ trên tuyến mình quản lý?

- [x] `article:9/clause:3/point:c` — *trách nhiệm*

  > 3. Người quản lý, sử dụng đường bộ có trách nhiệm trực tiếp tổ chức thực hiện quản lý, vận hành, khai thác, bảo trì kết cấu hạ tầng đường bộ thuộc phạm vi quản lý và các công việc sau: / c) Tổ chức thực hiện công tác bảo vệ kết cấu hạ tầng đường bộ theo quy định tại Điều 21 Luật Đường bộ, Điều 20 của Nghị định này; phát hiện, ngăn chặn, xử lý các hành vi bị nghiêm cấm đối với kết cấu hạ tầng đường bộ quy định tại khoản 1, khoản 2 và khoản 3 Điều 7 Luật Đường bộ, các hành vi vi phạm hành chính đối với kết cấu hạ tầng đường bộ;

- ~~`VBHN65 article:20`~~ không tính: chỉ dẫn chung về công tác bảo vệ; câu hỏi hỏi việc phải làm với hành vi xâm phạm, điểm gốc đã trả lời

**Nhận xét:** Đạt. Đồng ý loại Điều 20.

---

### D5-006 · dev · khac · VBHN65

**Câu hỏi:** Để thẩm tra an toàn giao thông trước khi đưa một công trình đường bộ vào khai thác, cần chuẩn bị những hồ sơ, tài liệu gì?

- [x] `article:33/clause:2` — *thành phần hồ sơ (cả khoản)*

  > 2. Hồ sơ, tài liệu phục vụ thẩm tra, thẩm định an toàn giao thông trước khi đưa công trình đường bộ vào khai thác quy định tại khoản 2 Điều 32 của Nghị định này, bao gồm: / a) Hồ sơ thiết kế công trình (bao gồm cả thiết kế điều chỉnh, bổ sung) được phê duyệt; / b) Hồ sơ, tài liệu liên quan đến kết quả thực hiện đầu tư xây dựng; / c) Hồ sơ, tài liệu thu thập được từ hiện trường; ý kiến các cơ quan chức năng về tổ chức giao thông, việc bảo đảm trật tự, an toàn giao thông trong giai đoạn khai thác tạm (nếu có).


**Nhận xét:** Đạt. Lấy cả khoản là hợp lý.

---

### D5-007 · dev · khac · TT108

**Câu hỏi:** Danh sách những quốc gia là thành viên Công ước Viên về giao thông đường bộ, dùng khi cấp giấy phép lái xe quốc tế, do cơ quan nào công bố, cập nhật và đăng ở đâu?

- [x] `article:36/clause:3/point:c` — *trách nhiệm*

  > 3. Công tác cấp giấy phép lái xe quốc tế / c) Công bố, cập nhật danh sách các nước tham gia Công ước Viên hàng năm theo thông báo chính thức của Liên hợp quốc trên trang thông tin điện tử của Cục Cảnh sát giao thông;


**Nhận xét:** Đạt.

---

### D5-008 · dev · khac · VBHN41

**Câu hỏi:** Chứng nhận đăng ký xe tạm thời được lập theo mẫu nào?

- [x] `article:34/clause:2/point:đ` — *mẫu biểu*

  > 		2. Ban hành kèm theo Thông tư này các biểu mẫu: / 		đ) Chứng nhận đăng ký xe tạm thời (Mẫu ĐKX05/79);


**Nhận xét:** Đạt.

---

### D5-009 · dev · khac · VBHN27

**Câu hỏi:** Hệ thống thông tin quản lý chứng chỉ bồi dưỡng về pháp luật giao thông đặt tại Sở Xây dựng có phải kết nối, chia sẻ dữ liệu với hệ thống khác không?

- [x] `article:25/clause:5/point:đ` — *yêu cầu hệ thống*

  > 	5. Hệ thống thông tin chứng chỉ bồi dưỡng kiến thức pháp luật về giao thông đường bộ tại Sở Xây dựng: / đ) Có chức năng kết nối, chia sẻ dữ liệu với các hệ thống thông tin liên quan.


**Nhận xét:** Đạt.

---

### D5-010 · dev · khac · VBHN26

**Câu hỏi:** Sau khi cấp giấy phép lưu hành cho xe quá khổ, quá tải, cơ quan cấp phép phải thông báo cho cơ quan nào và bằng cách nào?

- [x] `article:25/clause:6` — *trách nhiệm thông báo*

  > 6. Thông báo ngay giấy phép lưu hành xe đã cấp cho cơ quan Cảnh sát giao thông theo quy định tại khoản 7 Điều 52, khoản 5 Điều 53 Luật Trật tự, an toàn giao thông đường bộ qua hệ thống bưu chính hoặc kết nối, chia sẻ dữ liệu đến Cục Cảnh sát giao thông và Phòng Cảnh sát giao thông thuộc Công an cấp tỉnh có tuyến đường, đoạn đường mà phương tiện đi qua.


**Nhận xét:** Đạt. Nhãn trả lời đủ "thông báo cho ai" và "bằng cách nào".

---

### V5-001 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế ô tô con buộc dây kéo theo một chiếc xe ba gác chở hàng phía sau khi chạy trên đường. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:6/clause:3/point:h` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / h) Điều khiển xe ô tô kéo theo xe khác, vật khác (trừ trường hợp kéo theo một rơ moóc, sơ mi rơ moóc hoặc một xe ô tô, xe máy chuyên dùng khác khi xe này không tự chạy được); điều khiển xe ô tô đẩy xe khác, vật khác; điều khiển xe kéo rơ moóc, sơ mi rơ moóc kéo thêm rơ moóc hoặc xe khác, vật khác; không nối chắc chắn, an toàn giữa xe kéo và xe được kéo khi kéo nhau, trừ hành vi vi phạm quy định tại điểm b khoản 3a Điều 29 của Nghị định này;

- [x] `article:6/clause:16/point:a` — *trừ điểm 02*

  > 16. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm h, điểm i khoản 3; điểm a, điểm b, điểm c, điểm d, điểm đ, điểm g khoản 4; điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g, điểm i, điểm k, điểm n, điểm o khoản 5 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- ~~`NĐ168 article:6/clause:10/point:b`~~ không tính: tình tiết gây tai nạn không có trong câu hỏi

**Nhận xét:** Đạt. Điểm h khoản 3 khớp với bản đã sửa bởi NĐ 238/2026 (có dẫn chiếu khoản 3a Điều 29 mới).

---

### V5-002 · test · xu_phat · NĐ168

**Câu hỏi:** Một người lái ô tô con trên đường dù chưa từng được cấp giấy phép lái xe. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:18/clause:9/point:b` — *hành vi + mức phạt*

  > 9. Phạt tiền từ 18.000.000 đồng đến 20.000.000 đồng đối với người điều khiển xe ô tô và các loại xe tương tự xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ vi phạm một trong các hành vi sau đây: / b) Không có giấy phép lái xe hoặc sử dụng giấy phép lái xe đã bị trừ hết điểm hoặc sử dụng giấy phép lái xe không do cơ quan có thẩm quyền cấp, giấy phép lái xe bị tẩy xóa, giấy phép lái xe không còn hiệu lực.

- [x] `article:48/clause:1/point:i` — *tạm giữ phương tiện (khoản 9 Điều 18)*

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / i) Khoản 1; điểm a khoản 4; khoản 5; khoản 6; khoản 7; khoản 8; khoản 9 Điều 18;

- ~~`NĐ168 article:18/clause:10`~~ không tính: buộc nộp lại GPLX bị tẩy xóa: tình huống không có
- ~~`NĐ168 article:18/clause:11`~~ không tính: thu hồi GPLX không hợp lệ: tình huống không có

**Nhận xét:** Đạt. Đồng ý loại khoản 10 và khoản 11, vì người này chưa từng được cấp giấy phép lái xe. Điều 18 không có trừ điểm cho điểm b khoản 9.

---

### V5-003 · test · xu_phat · NĐ168

**Câu hỏi:** Một người lái máy xúc bánh lốp trên đường bộ trong khi hệ thống phanh của máy không đạt tiêu chuẩn kỹ thuật. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:16/clause:1/point:b` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Điều khiển xe không có hệ thống hãm hoặc có hệ thống hãm nhưng không bảo đảm tiêu chuẩn kỹ thuật; điều khiển xe có hệ thống chuyển hướng không bảo đảm tiêu chuẩn kỹ thuật;

- [x] `article:16/clause:5/point:a` — *biện pháp khắc phục*

  > 5. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị áp dụng biện pháp khắc phục hậu quả sau đây: / a) Thực hiện hành vi vi phạm quy định tại điểm b, điểm c, điểm d khoản 1 Điều này buộc lắp đầy đủ thiết bị hoặc thay thế thiết bị đủ tiêu chuẩn, quy chuẩn an toàn kỹ thuật hoặc khôi phục lại tính năng kỹ thuật của thiết bị theo quy định;

- ~~`NĐ168 article:48/clause:1/point:h`~~ không tính: danh sách tạm giữ không nêu điểm/khoản áp dụng

**Nhận xét:** Đạt. Điểm h khoản 1 Điều 48 chỉ liệt kê điểm a, đ khoản 1, các điểm b, c, d, đ khoản 2 và khoản 3 Điều 16, nên loại là đúng. Điều 16 không có trừ điểm.

---

### V5-004 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế lái xe ô tô kinh doanh vận tải đưa đón học sinh, trên xe không lắp camera ghi hình người lái theo quy định. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:27/clause:1/point:c` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với người điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh, xe ô tô kinh doanh vận tải kết hợp với hoạt động đưa đón trẻ em mầm non, học sinh thực hiện một trong các hành vi vi phạm sau đây: / c) Điều khiển xe không lắp thiết bị ghi nhận hình ảnh người lái xe hoặc có lắp thiết bị ghi nhận hình ảnh người lái xe nhưng không có tác dụng trong quá trình xe tham gia giao thông theo quy định hoặc làm sai lệch dữ liệu của thiết bị ghi nhận hình ảnh người lái xe lắp trên xe ô tô.

- ~~`NĐ168 article:47/clause:3/point:g`~~ không tính: quy tắc khi người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải: tình huống không nêu
- ~~`NĐ168 article:27/clause:4`~~ không tính: trừ điểm chỉ áp dụng khoản 2, 3

**Nhận xét:** Đạt. Điều 27 không có biện pháp khắc phục. Khoản 3 Điều 53 (sau NĐ 238) lùi xử phạt thiết bị ghi hình người lái đến 01/01/2028, nhưng chỉ áp dụng cho điểm l khoản 5 Điều 20, điểm b khoản 3 Điều 21 và điểm b khoản 9a Điều 32, không có Điều 27. Vì vậy không cần thêm nhãn Điều 53.

---

### V5-005 · test · xu_phat · NĐ168

**Câu hỏi:** Một người lái xe lu đang chạy trên đường không nhường đường cho xe cứu thương đang bật còi, đèn ưu tiên đi làm nhiệm vụ. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:8/clause:6/point:g` — *hành vi + mức phạt*

  > 6. Phạt tiền từ 3.000.000 đồng đến 5.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / g) Không nhường đường hoặc gây cản trở xe được quyền ưu tiên đang phát tín hiệu ưu tiên đi làm nhiệm vụ;

- ~~`NĐ168 article:8/clause:8/point:d`~~ không tính: tình tiết gây tai nạn không có trong câu hỏi
- ~~`NĐ168 article:48/clause:1/point:c`~~ không tính: danh sách tạm giữ không nêu điểm/khoản áp dụng
- ~~`NĐ168 article:41/clause:3/point:c`~~ không tính: thẩm quyền xử phạt, câu hỏi không hỏi

**Nhận xét:** Đạt. Điều 8 chỉ có khoản 1–9, không có trừ điểm hay hình thức bổ sung.

---

### V5-006 · test · xu_phat · NĐ168

**Câu hỏi:** Một công ty là chủ xe tải không kẻ chữ, số biển số và thông tin bắt buộc lên thành xe, cửa xe theo quy định. Công ty này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:32/clause:9/point:e` — *hành vi + mức phạt*

  > 9. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức là chủ xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / e) Không thực hiện đúng quy định về biển số, quy định về kẻ hoặc dán chữ, số biển số, thông tin trên thành xe, cửa xe (kể cả rơ moóc và sơ mi rơ moóc), trừ các hành vi vi phạm quy định tại điểm b, điểm c khoản 12; điểm d khoản 13 Điều này và các hành vi vi phạm quy định tại điểm b khoản 3 Điều 39 của Nghị định này.

- [x] `article:32/clause:19/point:c` — *biện pháp khắc phục*

  > 19. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / c) Thực hiện hành vi quy định tại khoản 4, điểm e khoản 9 Điều này buộc thực hiện đúng quy định về biển số xe, quy định về kẻ hoặc dán chữ, số biển số, thông tin trên thành xe, cửa xe;

- ~~`NĐ168 article:47/clause:3`~~ không tính: quy tắc khi người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải: tình huống không nêu

**Nhận xét:** Đạt. Không có hình thức bổ sung cho điểm e khoản 9.

---

### V5-007 · test · xu_phat · NĐ168

**Câu hỏi:** Một người lái xe cẩu bánh lốp (xe máy chuyên dùng) trên đường, bị kiểm tra có nồng độ cồn 0,5 miligam/1 lít khí thở. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:8/clause:9/point:a` — *hành vi + mức phạt*

  > 9. Phạt tiền từ 18.000.000 đồng đến 20.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / a) Điều khiển xe trên đường mà trong máu hoặc hơi thở có nồng độ cồn vượt quá 80 miligam/100 mililít máu hoặc vượt quá 0,4 miligam/1 lít khí thở;

- [x] `article:48/clause:1/point:c` — *tạm giữ phương tiện (điểm a khoản 9 Điều 8)*

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / c) Điểm c khoản 6; điểm a khoản 7; điểm b khoản 8; điểm a, điểm b, điểm c, điểm d khoản 9 Điều 8;


**Nhận xét:** Đạt. Mình đã kiểm tra: Điều 8 không có khoản tước hay trừ điểm, nên không thiếu nhãn.

---

### V5-008 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế ô tô 5 chỗ cho con 7 tuổi, cao 1,2 mét ngồi ở ghế phụ phía trước cạnh mình. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:6/clause:3/point:m` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / m) Chở trẻ em dưới 10 tuổi và chiều cao dưới 1,35 mét trên xe ô tô ngồi cùng hàng ghế với người lái xe (trừ xe ô tô chỉ có một hàng ghế);

- ~~`NĐ168 article:6/clause:16/point:a`~~ không tính: trừ điểm không liệt kê điểm m khoản 3

**Nhận xét:** Đạt. Nội dung điểm m khớp với bản đã sửa bởi NĐ 238/2026. Không nên gắn khoản 1a mới (cảnh cáo khi không dùng thiết bị an toàn cho trẻ), vì tình huống không nêu việc thiếu thiết bị. Nếu muốn tránh tranh cãi, có thể thêm vào câu hỏi "trẻ có ngồi ghế an toàn phù hợp".

---

### V5-009 · test · xu_phat · NĐ168

**Câu hỏi:** Một người lái ô tô mang biển số nước ngoài đi ra ngoài phạm vi tuyến đường được phép hoạt động tại Việt Nam. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:37/clause:5` — *hành vi + mức phạt*

  > 5. Phạt tiền từ 10.000.000 đồng đến 12.000.000 đồng đối với hành vi hoạt động quá phạm vi, tuyến đường, đoạn đường được phép hoạt động.

- ~~`NĐ168 article:37/clause:3/point:c`~~ không tính: câu loại trừ của hành vi khác
- ~~`NĐ168 article:37/clause:7`~~ không tính: buộc tái xuất không áp dụng khoản 5

**Nhận xét:** Đạt. Khoản 7 chỉ áp dụng cho khoản 2, điểm b, c khoản 3, điểm a khoản 4 và khoản 6.

---

### V5-010 · test · xu_phat · NĐ168

**Câu hỏi:** Một doanh nghiệp vận tải hành khách đưa vào khai thác xe khách giường nằm mà một số giường không có dây đai an toàn. Doanh nghiệp này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:26/clause:4/point:đ` — *hành vi + mức phạt*

  > 4. Phạt tiền từ 3.000.000 đồng đến 4.000.000 đồng đối với cá nhân, từ 6.000.000 đồng đến 8.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải thực hiện một trong các hành vi vi phạm sau đây: / đ) Sử dụng xe ô tô kinh doanh vận tải hành khách không có dây đai an toàn tại các vị trí ghế ngồi, giường nằm theo quy định (trừ xe buýt nội tỉnh);

- [x] `article:26/clause:12` — *tước phù hiệu*

  > 12. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm quy định tại điểm c khoản 2; điểm a, điểm b, điểm đ, điểm g khoản 4; điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g khoản 7; điểm c khoản 8 Điều này còn bị áp dụng các hình thức xử phạt bổ sung tước quyền sử dụng phù hiệu từ 01 tháng đến 03 tháng (nếu có hoặc đã được cấp) đối với xe vi phạm.

- [x] `article:26/clause:13/point:c` — *biện pháp khắc phục*

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / c) Thực hiện hành vi quy định tại điểm đ, điểm e khoản 4; điểm c, điểm g, điểm k khoản 7 Điều này buộc lắp đặt thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe, thiết bị ghi nhận hình ảnh khoang chở khách, dây đai an toàn, ghế ngồi cho trẻ em mầm non, học sinh tiểu học trên xe theo đúng quy định;

- ~~`NĐ168 article:13/clause:2/point:a`~~ không tính: câu loại trừ của hành vi khác
- ~~`NĐ168 article:47/clause:3/point:i`~~ không tính: quy tắc khi người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải: tình huống không nêu

**Nhận xét:** Đạt. Điểm c khoản 13 khớp với bản đã sửa bởi NĐ 238/2026. Khoản 14 (trừ điểm) chỉ áp dụng khi cá nhân kinh doanh vận tải trực tiếp lái xe, còn ở đây là doanh nghiệp.

---

### V5-011 · test · xu_phat · NĐ168

**Câu hỏi:** Một cá nhân là chủ xe máy cho người khác mượn xe, trên biển số có dán đề can làm thay đổi màu nền của biển. Chủ xe này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:32/clause:4` — *hành vi + mức phạt*

  > 4. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với cá nhân, từ 1.600.000 đồng đến 2.000.000 đồng đối với tổ chức là chủ xe mô tô, xe gắn máy và các loại xe tương tự xe mô tô, các loại xe tương tự xe gắn máy không thực hiện đúng quy định về biển số, trừ các hành vi vi phạm quy định tại điểm g, điểm h khoản 8 Điều này.

- [x] `article:32/clause:19/point:c` — *biện pháp khắc phục*

  > 19. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / c) Thực hiện hành vi quy định tại khoản 4, điểm e khoản 9 Điều này buộc thực hiện đúng quy định về biển số xe, quy định về kẻ hoặc dán chữ, số biển số, thông tin trên thành xe, cửa xe;

- ~~`NĐ168 article:47/clause:3/point:a`~~ không tính: quy tắc khi người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải: tình huống không nêu

**Nhận xét:** Đạt. Điểm b khoản 3 Điều 14 (đã mở rộng bởi NĐ 238) là hành vi của người điều khiển. Câu hỏi về chủ xe, nên không gắn.

---

### V5-012 · test · xu_phat · NĐ168

**Câu hỏi:** Một người điều khiển máy đào bánh xích chạy thẳng trên mặt đường nhựa, không có giấy phép lưu hành và không có biện pháp bảo vệ mặt đường. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:34/clause:3/point:b` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 8.000.000 đồng đến 10.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Điều khiển xe bánh xích tham gia giao thông không có giấy phép lưu hành hoặc có giấy phép lưu hành nhưng không còn giá trị sử dụng theo quy định hoặc lưu thông trực tiếp trên đường mà không thực hiện biện pháp bảo vệ đường theo quy định;

- [x] `article:34/clause:7/point:a` — *trừ điểm 02*

  > 7. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại khoản 1, khoản 3, điểm a khoản 4 Điều này còn bị trừ điểm giấy phép lái xe 02 điểm;

- ~~`NĐ168 article:34/clause:1`~~ không tính: câu loại trừ của hành vi khác
- ~~`NĐ168 article:21/clause:6/point:đ`~~ không tính: câu loại trừ của hành vi khác
- ~~`NĐ168 article:34/clause:6`~~ không tính: chỉ khi gây hư hại cầu, đường
- ~~`NĐ168 article:32/clause:13/point:c`~~ không tính: hành vi của chủ xe giao xe, chủ thể khác

**Nhận xét:** Đạt. Điểm e khoản 5 Điều 47 chỉ nêu điểm a, c, d khoản 3 Điều 34, không có điểm b, nên không gắn là đúng.

---

### V5-013 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế xe tải chở hàng làm tổng trọng lượng xe vượt khoảng 30% tải trọng cho phép của tuyến đường, không có giấy phép lưu hành. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:34/clause:4/point:a` — *hành vi + mức phạt*

  > 4. Phạt tiền từ 13.000.000 đồng đến 15.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển xe mà tổng trọng lượng (khối lượng toàn bộ) của xe hoặc tải trọng trục xe (bao gồm cả hàng hóa xếp trên xe, người được chở trên xe) vượt quá tải trọng cho phép của đường bộ trên 20% đến 50%, trừ trường hợp có giấy phép lưu hành còn giá trị sử dụng;

- [x] `article:34/clause:7/point:a` — *trừ điểm 02*

  > 7. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại khoản 1, khoản 3, điểm a khoản 4 Điều này còn bị trừ điểm giấy phép lái xe 02 điểm;

- [x] `article:47/clause:5/point:e` — *buộc hạ phần hàng quá tải*

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / e) Thực hiện hành vi vi phạm quy định tại khoản 1; khoản 2; điểm a, điểm c, điểm d khoản 3; khoản 4; khoản 5 Điều 34 thì buộc hạ phần hàng quá tải, dỡ phần hàng quá khổ theo hướng dẫn của lực lượng chức năng tại nơi phát hiện vi phạm;

- ~~`NĐ168 article:34/clause:6`~~ không tính: chỉ khi gây hư hại cầu, đường
- ~~`NĐ168 article:47/clause:4`~~ không tính: chỉ khi vừa vượt tổng trọng lượng vừa vượt tải trọng trục
- ~~`NĐ168 article:32/clause:14/point:đ`~~ không tính: hành vi của chủ xe giao xe, chủ thể khác

**Nhận xét:** Đạt.

---

### V5-014 · test · xu_phat · NĐ168

**Câu hỏi:** Một công ty vận tải cho xe chở hàng nguy hiểm thuộc diện bắt buộc có người áp tải chạy mà không bố trí người áp tải đi cùng. Công ty này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:26/clause:2/point:d` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với cá nhân, từ 2.000.000 đồng đến 4.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải thực hiện một trong các hành vi vi phạm sau đây: / d) Không bố trí người áp tải trên xe vận chuyển hàng hóa nguy hiểm đối với những trường hợp quy định phải có người áp tải;

- ~~`NĐ168 article:26/clause:12`~~ không tính: tước phù hiệu không liệt kê điểm d khoản 2

**Nhận xét:** Đạt. Khoản 13 (khắc phục) cũng không nêu điểm d khoản 2, nên câu trả lời đúng là chỉ phạt tiền.

---

### V5-015 · test · xu_phat · NĐ168

**Câu hỏi:** Một du khách nước ngoài lái mô tô 150 cm3 ở Việt Nam, chỉ mang giấy phép lái xe quốc tế do nước mình cấp mà không mang giấy phép lái xe quốc gia. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:18/clause:7/point:c` — *hành vi + mức phạt*

  > 7. Phạt tiền từ 6.000.000 đồng đến 8.000.000 đồng đối với người điều khiển xe mô tô hai bánh có dung tích xi-lanh trên 125 cm3 trở lên hoặc có công suất động cơ điện trên 11 kW, xe mô tô ba bánh thực hiện một trong các hành vi vi phạm sau đây: / c) Có giấy phép lái xe quốc tế do các nước tham gia Công ước của Liên hợp quốc về Giao thông đường bộ năm 1968 cấp (trừ giấy phép lái xe quốc tế do Việt Nam cấp) nhưng không mang theo giấy phép lái xe quốc gia phù hợp với loại xe được phép điều khiển;

- [x] `article:48/clause:1/point:i` — *tạm giữ phương tiện (khoản 7 Điều 18)*

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / i) Khoản 1; điểm a khoản 4; khoản 5; khoản 6; khoản 7; khoản 8; khoản 9 Điều 18;

- ~~`NĐ168 article:18/clause:2/point:d`~~ không tính: câu loại trừ của hành vi khác

**Nhận xét:** Đạt. Góp ý nhỏ: điểm c chỉ áp dụng với giấy phép quốc tế do nước tham gia Công ước 1968 cấp, nên ghi rõ điều kiện này trong câu hỏi.

---

### V5-016 · test · xu_phat · NĐ168

**Câu hỏi:** Một cơ sở thử nghiệm, chứng nhận chất lượng xe cơ giới nhập khẩu lưu giữ hồ sơ và dữ liệu chứng nhận sai quy định. Cơ sở này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:40/clause:3/point:e` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 10.000.000 đồng đến 15.000.000 đồng đối với cơ sở thử nghiệm, chứng nhận xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới trong sản xuất, lắp ráp và nhập khẩu thực hiện một trong các hành vi vi phạm sau đây: / e) Lưu trữ hồ sơ, tài liệu, dữ liệu chứng nhận không đúng quy định.

- ~~`NĐ168 article:40/clause:6`~~ không tính: hình thức bổ sung không áp dụng khoản 3

**Nhận xét:** Đạt. Mình chưa đọc được nguyên văn danh sách điểm áp dụng của khoản 6 Điều 40, nên phần loại khoản 6 giữ theo nhận định của kho.

---

### V5-017 · test · xu_phat · NĐ168

**Câu hỏi:** Một hành khách trên xe khách đe dọa đánh tài xế khi bị nhắc nhở. Hành khách này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:33/clause:3` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với hành vi đe dọa, xâm phạm sức khỏe của người khác đi trên xe, lái xe, nhân viên phục vụ trên xe.


**Nhận xét:** Đạt.

---

### V5-018 · test · xu_phat · NĐ168 · ⚠ cần tác giả quyết

**Câu hỏi:** Một tài xế xe tải dừng xe trên đường cao tốc để giao hàng cho khách. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

> ⚠ Tình huống có thể bị coi là vi phạm thêm điểm c khoản 7 Điều 6 (dừng xe trên cao tốc không đúng nơi quy định, kèm trừ điểm ở điểm c khoản 16 Điều 6). Đề xuất chỉ tính quy định riêng ở Điều 21; tác giả quyết.

- [x] `article:21/clause:9` — *hành vi + mức phạt*

  > 9. Phạt tiền từ 10.000.000 đồng đến 12.000.000 đồng đối với người điều khiển xe thực hiện hành vi nhận, trả hàng trên đường cao tốc.

- [x] `article:21/clause:13/point:c` — *trừ điểm 06*

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / c) Thực hiện hành vi quy định tại khoản 9 Điều này bị trừ điểm giấy phép lái xe 06 điểm;

- ~~`NĐ168 article:47/clause:3/point:k`~~ không tính: quy tắc khi người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải: tình huống không nêu
- ~~`NĐ168 article:6/clause:7/point:c`~~ không tính: hành vi chung dừng, đỗ xe trên cao tốc; khoản 9 Điều 21 là quy định riêng cho xe tải nhận, trả hàng trên cao tốc

**Nhận xét:** **Không đồng ý với đề xuất. Node bị loại `article:6/clause:7/point:c` thực ra cần, và thiếu nhãn `article:6/clause:16/point:c` (trừ 06 điểm).** Có ba lý do:
1. Điểm c khoản 7 Điều 6 không có câu loại trừ nào dẫn chiếu khoản 9 Điều 21.
2. Điều 6 áp dụng cho mọi xe ô tô, kể cả xe tải.
3. Dừng xe sai nơi trên cao tốc (quy tắc giao thông) và nhận, trả hàng (hoạt động vận tải) là hai hành vi khác nhau. Theo Luật Xử lý vi phạm hành chính, người thực hiện nhiều hành vi thì bị xử phạt về từng hành vi.

Ngoài ra, mức phạt dừng đỗ (12–14 triệu đồng) còn **cao hơn** mức phạt nhận, trả hàng (10–12 triệu đồng); bỏ nhãn này thì câu trả lời thiếu phần nặng hơn. Phương án thay thế: nếu muốn câu chỉ có một đáp án, hãy thu hẹp câu hỏi về riêng hành vi nhận, trả hàng trên cao tốc. Đồng ý loại 47.3.k.

---

### V5-019 · test · xu_phat · NĐ168

**Câu hỏi:** Một người đi bộ vác một tấm tôn lớn đi dọc đường, làm cản trở các xe đang lưu thông. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:10/clause:2/point:b` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với người đi bộ thực hiện một trong các hành vi vi phạm sau đây: / b) Mang, vác vật cồng kềnh gây cản trở giao thông;


**Nhận xét:** Đạt.

---

### V5-020 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế xe tải xếp hàng tràn ra hai bên, rộng hơn thùng xe, rồi chạy trên đường. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:21/clause:2/point:b` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Chở hàng trên nóc thùng xe; chở hàng vượt quá bề rộng thùng xe (kể cả bề rộng rơ moóc và sơ mi rơ moóc); chở hàng vượt phía trước, phía sau thùng xe (kể cả rơ moóc và sơ mi rơ moóc) trên 10% chiều dài toàn bộ của xe theo thiết kế được ghi trong chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường của xe, trừ hành vi vi phạm quy định tại điểm d khoản 8 Điều 21 Nghị định này

- [x] `article:21/clause:13/point:a` — *trừ điểm 02*

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm b, điểm c, điểm đ khoản 2; điểm a khoản 3; khoản 4; khoản 5; điểm c, điểm d, điểm đ khoản 6 Điều này bị trừ điểm giấy phép lái xe (khi điều khiển xe ô tô) 02 điểm;

- [x] `article:47/clause:5/point:c` — *buộc dỡ phần hàng vượt kích thước*

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / c) Thực hiện hành vi vi phạm quy định tại điểm a, điểm b, điểm d khoản 2; điểm a, điểm d khoản 5; điểm a, điểm b khoản 6; khoản 7; điểm a, điểm b khoản 8 Điều 21 thì buộc hạ phần hàng quá tải, dỡ phần hàng vượt quá kích thước quy định theo hướng dẫn của lực lượng chức năng;

- ~~`NĐ168 article:32/clause:7/point:g`~~ không tính: hành vi của chủ xe giao xe, chủ thể khác

**Nhận xét:** Đạt. Điểm b khoản 2 Điều 21 và điểm c khoản 5 Điều 47 đều khớp với bản đã sửa bởi NĐ 238/2026 (điểm c đã bỏ cụm "tại nơi phát hiện vi phạm").

---

### V5-021 · test · xu_phat · NĐ168

**Câu hỏi:** Một người điều khiển xe gắn máy mà giấy chứng nhận đăng ký của xe đã quá thời hạn sử dụng. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:14/clause:2/point:a` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển xe không có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) hoặc sử dụng chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) đã hết hạn sử dụng, hết hiệu lực;

- [x] `article:14/clause:8/point:a` — *trừ điểm 02*

  > 8. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm a, điểm b, điểm c khoản 2 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- [x] `article:48/clause:1/point:g` — *tạm giữ phương tiện (điểm a khoản 2 Điều 14)*

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / g) Điểm a, điểm b khoản 2; điểm a khoản 3; khoản 4 Điều 14;

- ~~`NĐ168 article:14/clause:5/point:b`~~ không tính: tịch thu chỉ khi không có giấy đăng ký hợp lệ và không chứng minh được nguồn gốc
- ~~`NĐ168 article:47/clause:3/point:a`~~ không tính: quy tắc khi người vi phạm đồng thời là chủ xe/cá nhân kinh doanh vận tải: tình huống không nêu

**Nhận xét:** Đạt. Góp ý nhỏ: người lái xe gắn máy có thể không có giấy phép lái xe, nên câu trả lời mẫu nên ghi trừ điểm là "nếu có giấy phép lái xe".

---

### V5-022 · test · xu_phat · NĐ168 · ⚠ cần tác giả quyết

**Câu hỏi:** Một tài xế lái xe khách 16 chỗ kinh doanh vận tải, xe không lắp thiết bị ghi hình khoang hành khách. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

> ⚠ Điều 53 khoản 4: xử phạt về thiết bị ghi hình khoang chở khách chỉ có hiệu lực từ 01/01/2029, nên ở thời điểm của kho (17/12/2026) chưa xử phạt được. Đề xuất tính nhãn vì nó quyết định câu trả lời; tác giả quyết.

- [x] `article:20/clause:5/point:n` — *hành vi + mức phạt*

  > 5. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / n) Điều khiển xe ô tô kinh doanh vận tải hành khách từ 08 chỗ trở lên (không kể chỗ của người lái xe) không lắp thiết bị ghi nhận hình ảnh khoang chở khách hoặc có lắp thiết bị ghi nhận hình ảnh khoang chở khách nhưng không có tác dụng trong quá trình xe tham gia giao thông theo quy định hoặc làm sai lệch dữ liệu của thiết bị ghi nhận hình ảnh khoang chở khách lắp trên xe ô tô.

- [x] `article:53/clause:4` — *quy định xử phạt này có hiệu lực từ 01/01/2029*

  > 4. Quy định xử phạt vi phạm hành chính liên quan đến thiết bị ghi nhận hình ảnh khoang chở khách tại điểm n khoản 5 Điều 20; điểm k, điểm l khoản 7 Điều 26 của Nghị định này có hiệu lực thi hành từ ngày 01 tháng 01 năm 2029 và theo quy định của pháp luật về thiết bị ghi nhận hình ảnh khoang chở khách trên phương tiện giao thông đường bộ.

- ~~`NĐ168 article:20/clause:10/point:a`~~ không tính: trừ điểm không liệt kê điểm n khoản 5

**Nhận xét:** Đồng ý với đề xuất: giữ cả hai nhãn. Đã đối chiếu NĐ 238/2026: điểm n khoản 5 Điều 20 do NĐ 238 bổ sung, và khoản 4 Điều 53 có hiệu lực từ 01/01/2029. Câu trả lời đúng ở thời điểm của kho là: chưa xử phạt được hành vi này. Đề xuất thêm mốc thời gian vào câu hỏi (ví dụ "vào tháng 12/2026") để đáp án không phụ thuộc vào ngày chạy đánh giá.

---

### V5-023 · test · xu_phat · NĐ168

**Câu hỏi:** Một người nước ngoài lái ô tô tay lái nghịch mang biển số nước ngoài vào Việt Nam, đi một mình, không có xe dẫn đường hỗ trợ. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:37/clause:4/point:b` — *hành vi + mức phạt*

  > 4. Phạt tiền từ 8.000.000 đồng đến 10.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Điều khiển xe ô tô có tay lái bên phải tham gia giao thông mà không đi theo đoàn, không có người, phương tiện hỗ trợ, hướng dẫn giao thông theo quy định.

- ~~`NĐ168 article:37/clause:3/point:c`~~ không tính: câu loại trừ của hành vi khác
- ~~`NĐ168 article:37/clause:7`~~ không tính: buộc tái xuất chỉ áp dụng điểm a khoản 4

**Nhận xét:** Đạt.

---

### V5-024 · test · xu_phat · NĐ168

**Câu hỏi:** Một người đi xe máy có phanh trước và phanh sau đều không ăn. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:14/clause:1/point:d` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với một trong các hành vi vi phạm sau đây: / d) Điều khiển xe không có hệ thống hãm hoặc có nhưng không có tác dụng, không bảo đảm tiêu chuẩn kỹ thuật;

- [x] `article:14/clause:6/point:a` — *biện pháp khắc phục*

  > 6. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / a) Thực hiện hành vi quy định tại khoản 1; điểm d, điểm đ khoản 2 Điều này buộc thay thế thiết bị đủ tiêu chuẩn an toàn kỹ thuật hoặc khôi phục tính năng kỹ thuật của thiết bị theo quy định;

- ~~`NĐ168 article:48/clause:1/point:g`~~ không tính: danh sách tạm giữ không nêu điểm/khoản áp dụng

**Nhận xét:** Đạt.

---

### V5-025 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế xe khách để hành khách ngồi nguyên trên xe trong lúc xe xuống phà và qua sông. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:20/clause:3/point:b` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 600.000 đồng đến 800.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Để người ngồi trên xe khi xe xuống phà, đang trên phà và khi lên bến (trừ người lái xe, trẻ em, phụ nữ mang thai, người già yếu, người bệnh, người khuyết tật);

- ~~`NĐ168 article:20/clause:10/point:a`~~ không tính: trừ điểm không liệt kê điểm b khoản 3

**Nhận xét:** Đạt. Trừ điểm ở khoản 3 chỉ áp dụng cho các điểm c, d, e.

---

### V5-026 · test · xu_phat · NĐ168

**Câu hỏi:** Một doanh nghiệp từ chối để lực lượng chức năng kiểm tra về an toàn giao thông tại bãi xe của mình. Doanh nghiệp này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:12/clause:10` — *hành vi + mức phạt*

  > 10. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức thực hiện hành vi không chấp hành yêu cầu kiểm tra, kiểm soát của người thi hành công vụ về bảo đảm trật tự, an toàn giao thông đường bộ, trừ các hành vi vi phạm quy định tại điểm b, điểm d khoản 11 Điều 6; điểm đ, điểm g khoản 9 Điều 7; điểm b, điểm d khoản 9 Điều 8; điểm c khoản 4 Điều 9; điểm b khoản 5 Điều 34 của Nghị định này.

- ~~`NĐ168 article:48/clause:1/point:đ`~~ không tính: tạm giữ chỉ khi người vi phạm là người điều khiển phương tiện

**Nhận xét:** Đạt. Doanh nghiệp là tổ chức, nên áp mức 8–12 triệu đồng.

---

### V5-027 · test · xu_phat · NĐ168

**Câu hỏi:** Một người đứng bên đường ném đá vào ô tô đang chạy. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:12/clause:6/point:c` — *hành vi + mức phạt*

  > 6. Phạt tiền từ 500.000 đồng đến 1.000.000 đồng đối với cá nhân, từ 1.000.000 đồng đến 2.000.000 đồng đối với tổ chức thực hiện một trong các hành vi vi phạm sau đây: / c) Cản trở người, phương tiện tham gia giao thông trên đường bộ; ném gạch, đất, đá, cát hoặc vật thể khác vào người, phương tiện đang tham gia giao thông trên đường bộ;


**Nhận xét:** Đạt. Điều 12 không có hình thức bổ sung hay biện pháp khắc phục cho hành vi này.

---

### V5-028 · test · xu_phat · NĐ168

**Câu hỏi:** Một cơ sở thử nghiệm, chứng nhận phụ tùng xe cơ giới nhập khẩu không công khai trình tự, thủ tục thử nghiệm tại trụ sở. Cơ sở này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:40/clause:3/point:a` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 10.000.000 đồng đến 15.000.000 đồng đối với cơ sở thử nghiệm, chứng nhận xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới trong sản xuất, lắp ráp và nhập khẩu thực hiện một trong các hành vi vi phạm sau đây: / a) Không thực hiện niêm yết công khai các trình tự, thủ tục thử nghiệm, chứng nhận theo quy định;

- ~~`NĐ168 article:40/clause:6`~~ không tính: hình thức bổ sung không áp dụng khoản 3

**Nhận xét:** Đạt. Lưu ý về khoản 6 Điều 40 giống V5-016 (giữ theo nhận định của kho).

---

### V5-029 · test · xu_phat · NĐ168

**Câu hỏi:** Một tài xế xe bồn chở xăng chạy qua một hầm đường bộ dài 500 mét. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:23/clause:4` — *hành vi + mức phạt*

  > 4. Phạt tiền từ 6.000.000 đồng đến 8.000.000 đồng đối với hành vi vận chuyển hàng hóa nguy hiểm là thuốc nổ, khí đốt, xăng, dầu và các chất dễ cháy, nổ, chất rắn khử nhạy khác đi qua các công trình hầm có chiều dài từ 100 mét trở lên.

- [x] `article:23/clause:7/point:a` — *trừ điểm 02*

  > 7. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại khoản 3, khoản 4 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- ~~`NĐ168 article:23/clause:6`~~ không tính: chỉ khi gây ô nhiễm môi trường

**Nhận xét:** Đạt.

---

### V5-030 · test · xu_phat · NĐ168

**Câu hỏi:** Một hành khách mang theo can xăng lên xe khách. Hành khách này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

- [x] `article:33/clause:2/point:a` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Mang hóa chất độc hại, chất dễ cháy, nổ, hàng nguy hiểm hoặc hàng cấm lưu thông trên xe chở khách;

- [x] `article:33/clause:4` — *tịch thu hàng nguy hiểm*

  > 4. Ngoài việc bị phạt tiền, người thực hiện hành vi vi phạm quy định tại điểm a khoản 2 Điều này còn bị áp dụng hình thức xử phạt bổ sung tịch thu hóa chất độc hại, chất dễ cháy, nổ, hàng nguy hiểm, hàng cấm lưu thông mang theo trên xe chở khách.


**Nhận xét:** Đạt.

---

### V5-031 · test · khac · VBHN58

**Câu hỏi:** Ô tô chở người nội bộ của cơ quan, doanh nghiệp phải niêm yết dòng chữ gì, ở vị trí nào và với kích thước tối thiểu bao nhiêu?

- [x] `article:24/clause:1/point:b` — *quy định niêm yết*

  > 1. Xe ô tô vận tải người nội bộ / b) Xe ô tô phải được niêm yết (dán cố định) cụm từ “XE NỘI BỘ” làm bằng vật liệu phản quang trên kính phía trước và kính phía sau xe, kích thước tối thiểu của cụm từ “XE NỘI BỘ” là 10 x 35 cm theo Mẫu số 12 Phụ lục XIII kèm theo Nghị định này. Trường hợp niêm yết bằng thiết bị điện tử phải bảo đảm cụm từ “XE NỘI BỘ” luôn được bật sáng và có kích thước tối thiểu là 10 x 35 cm;


**Nhận xét:** Đạt. Nhãn trả lời đủ ba ý: dòng chữ, vị trí và kích thước.

---

### V5-032 · test · khac · VBHN58

**Câu hỏi:** Muốn xin kéo dài thời gian lưu hành tại Việt Nam cho phương tiện của các nước thực hiện Hiệp định GMS thì hồ sơ gồm những giấy tờ gì?

- [x] `article:39/clause:3` — *thành phần hồ sơ (cả khoản)*

  > 3. Thành phần hồ sơ / a) Giấy đề nghị gia hạn thời gian lưu hành của phương tiện tại Việt Nam theo Mẫu số 06 Phụ lục VIII kèm theo Nghị định này; / b) Sổ TAD (bản chính).


**Nhận xét:** Đạt.

---

### V5-033 · test · khac · VBHN58

**Câu hỏi:** Giấy phép vận tải quốc tế đường bộ Việt – Trung loại D được trả cho đơn vị vận tải bằng những hình thức nào?

- [x] `article:47/clause:4/point:d` — *hình thức trả kết quả*

  > 4. Trình tự, thủ tục / d) Trả kết quả cho tổ chức, đơn vị kinh doanh vận tải bằng các hình thức: Bản điện tử hợp lệ trên VNeID hoặc Cổng dịch vụ công quốc gia, bản giấy Giấy phép vận tải tại Trung tâm phục vụ hành chính công hoặc cơ quan cấp phép hoặc được gửi qua dịch vụ bưu chính.


**Nhận xét:** Đạt.

---

### V5-034 · test · khac · VBHN58

**Câu hỏi:** Ở đơn vị kinh doanh vận tải hàng hóa thông thường, người trực tiếp điều hành vận tải cần đáp ứng điều kiện gì?

- [x] `article:11/clause:2` — *yêu cầu với người điều hành vận tải (điểm b dẫn chiếu điểm a; điểm c áp dụng chung)*

  > 2. Người trực tiếp điều hành vận tải của đơn vị kinh doanh vận tải phải bảo đảm các yêu cầu như sau: / a) Đối với đơn vị kinh doanh vận tải hành khách theo tuyến cố định, kinh doanh vận tải hành khách bằng xe buýt, bằng xe taxi và các đơn vị kinh doanh vận tải hàng hóa sử dụng xe ô tô kéo rơ moóc, xe ô tô đầu kéo kéo theo sơ mi rơ moóc phải có trình độ chuyên môn về vận tải (có chứng chỉ sơ cấp chuyên ngành vận tải hoặc có bằng tốt nghiệp trung cấp chuyên ngành vận tải hoặc đường bộ trở lên); / b) Đối với đơn vị kinh doanh vận tải hành khách, hàng hóa (không thuộc đối tượng quy định tại điểm a khoản này) đáp ứng yêu cầu tại điểm a khoản này hoặc phải có kinh nghiệm làm việc tại đơn vị kinh doanh vận tải tối thiểu từ 03 năm trở lên hoặc là chủ hộ kinh doanh vận tải của đơn vị kinh doanh vận tải hoặc là người đại diện pháp luật của đơn vị kinh doanh vận tải; / c) Bảo đảm về thời gian làm việc tại đơn vị kinh doanh vận tải theo quy định của pháp luật về lao động và phù hợp với thời gian hoạt động kinh doanh của đơn vị mình.


**Nhận xét:** Đạt. Lấy cả khoản là hợp lý. Gợi ý ghi rõ trong câu hỏi "không sử dụng xe kéo rơ moóc, xe đầu kéo" thay cho cụm "thông thường", để khỏi tranh cãi.

---

### V5-035 · test · khac · VBHN58

**Câu hỏi:** Ai là đối tượng phải tham gia tập huấn nghiệp vụ vận tải?

- [x] `article:12/clause:1` — *đối tượng tập huấn*

  > 1. Đối tượng tập huấn: người lái xe kinh doanh vận tải.


**Nhận xét:** Đạt. NĐ 218/2026 chỉ sửa khoản 5, 6, 7 Điều 12; khoản 1 giữ nguyên.

---

### V5-036 · test · khac · VBHN65

**Câu hỏi:** Một cây cầu đường bộ ngoài đô thị dài 100 mét thì hành lang an toàn cầu rộng bao nhiêu mét mỗi bên, tính từ đâu?

- [x] `article:11/clause:2/point:a` — *chiều rộng hành lang cầu ngoài đô thị*

  > 2. Chiều rộng hành lang an toàn đường bộ trong phạm vi cầu (khoảng giữa đuôi hai mố cầu) và phần đường đầu cầu theo thiết kế được xác định như sau: / a) Đối với cầu đường bộ ngoài đô thị, chiều rộng hành lang an toàn cầu đường bộ tính từ mép ngoài cùng phần đất để bảo vệ, bảo trì cầu trở ra mỗi bên như sau: 150 mét đối với cầu có chiều dài lớn hơn 300 mét; 100 mét đối với cầu có chiều dài từ 60 mét đến 300 mét; 50 mét đối với cầu có chiều dài từ 20 mét đến dưới 60 mét; 20 mét đối với cầu có chiều dài nhỏ hơn 20 mét. / Đối với phần cầu cạn của cầu vượt sông lớn hơn 300 mét, chiều rộng hành lang an toàn cầu tính từ phần đất để bảo vệ, bảo trì trở ra không nhỏ hơn 50 mét. / Trường hợp cầu cạn (bao gồm cầu vượt đường sắt, cầu vượt đường bộ, cầu xây dựng trên cao song hành với đường khác, các cầu trên cạn khác và phần cầu không nằm trong phạm vi giữa hai đê của cầu vượt sông) trên đường ngoài đô thị: chiều rộng hành lang an toàn đường bộ của cầu xác định theo cấp đường quy định tại khoản 1 Điều này;


**Nhận xét:** Đạt. Cầu 100 m có hành lang 100 m mỗi bên, tính từ mép ngoài cùng phần đất bảo vệ, bảo trì cầu.

---

### V5-037 · test · khac · VBHN65

**Câu hỏi:** Biển quảng cáo dựng trong khu vực bảo vệ công trình đường bộ phải đáp ứng yêu cầu gì về kích thước và độ cao tính từ mặt đất?

- [x] `article:13/clause:2` — *yêu cầu kích thước, độ cao*

  > 2. Kích thước biển quảng cáo không được: ảnh hưởng, che khuất báo hiệu đường bộ, che khuất tầm nhìn người điều khiển phương tiện khi tham gia giao thông đường bộ, gây cản trở hoạt động vận hành, khai thác, bảo trì kết cấu hạ tầng đường bộ; che lấp tượng, tượng đài và biển quảng cáo khác, biển thông tin cổ động, tuyên truyền chính trị đã xây dựng, lắp đặt trong phạm vi bảo vệ kết cấu hạ tầng đường bộ. Mép dưới biển quảng cáo cách mặt đất tối thiểu là 2,0 mét.


**Nhận xét:** Đạt.

---

### V5-038 · test · khac · VBHN65

**Câu hỏi:** Tổ chức được cơ quan có thẩm quyền cung cấp dữ liệu từ cơ sở dữ liệu đường bộ có được chuyển dữ liệu đó cho bên thứ ba không?

- [x] `article:63/clause:2` — *nghĩa vụ*

  > 2. Không cung cấp cho bên thứ ba dữ liệu do cơ quan có thẩm quyền cung cấp cho mình để khai thác, sử dụng, trừ trường hợp được cơ quan quản lý cơ sở dữ liệu đường bộ có thẩm quyền đồng ý.


**Nhận xét:** Đạt.

---

### V5-039 · test · khac · VBHN65

**Câu hỏi:** Bản báo cáo sau khi thẩm tra an toàn giao thông trước lúc đưa công trình đường bộ vào khai thác phải có những nội dung gì?

- [x] `article:34/clause:2` — *nội dung báo cáo (cả khoản)*

  > 2. Báo cáo kết quả thẩm tra an toàn giao thông đường bộ, bao gồm: / a) Tên dự án/đoạn tuyến và giai đoạn thực hiện công tác thẩm tra an toàn giao thông; / b) Tên của chủ nhiệm thẩm tra và thẩm tra viên; / c) Danh mục tài liệu đã thu thập; / d) Thời gian tổ chức thẩm tra, thời gian, địa điểm thực hiện kiểm tra hiện trường, thành phần kiểm tra hiện trường; / đ) Các ý kiến tham gia của tổ chức, cá nhân nhận được trước, trong quá trình thẩm tra; / e) Kết quả nghiên cứu hồ sơ, tài liệu, kiểm tra hiện trường; việc tiếp thu, giải trình ý kiến của cơ quan, tổ chức có liên quan; / g) Đánh giá về việc bảo đảm an toàn giao thông của công trình đường bộ, nêu rõ các tồn tại, hạn chế ảnh hưởng đến an toàn giao thông đường bộ; xác định nguyên nhân tồn tại, hạn chế; / h) Đề xuất, kiến nghị các giải pháp để xử lý, khắc phục các tồn tại, hạn chế ảnh hưởng đến an toàn giao thông đường bộ.


**Nhận xét:** Đạt.

---

### V5-040 · test · khac · VBHN65

**Câu hỏi:** Việc chấp thuận cơ sở đào tạo thẩm tra viên về an toàn giao thông do cơ quan nào thực hiện?

- [x] `article:37/clause:3/point:a` — *cơ quan chấp thuận*

  > 3. Cục Đường bộ Việt Nam có trách nhiệm: / a) Chấp thuận cơ sở kinh doanh đào tạo thẩm tra viên an toàn giao thông;


**Nhận xét:** Đạt.

---

### V5-041 · test · khac · TT108

**Câu hỏi:** Phòng Cảnh sát giao thông có nhiệm vụ gì trong việc cấp giấy phép lái xe quốc tế?

- [x] `article:37/clause:3` — *nhiệm vụ*

  > 	3. Thực hiện nhiệm vụ tiếp nhận hồ sơ cấp IDP, chuyển dữ liệu đến Cục Cảnh sát giao thông; in và trả IDP.


**Nhận xét:** Đạt.

---

### V5-042 · test · khac · TT108

**Câu hỏi:** Người có giấy phép lái xe bị hư hỏng, không dùng được nữa có thuộc trường hợp được đổi giấy phép lái xe không?

- [x] `article:21/clause:1/point:a` — *trường hợp đổi*

  > 1. Các trường hợp đổi giấy phép lái xe / a) Người có giấy phép lái xe bị hỏng không còn sử dụng được;


**Nhận xét:** Đạt.

---

### V5-043 · test · khac · TT108 · ⚠ cần tác giả quyết

**Câu hỏi:** Một cán bộ đã thôi phục vụ trong lực lượng Công an muốn đổi giấy phép lái xe do Công an cấp. Hồ sơ đổi giấy phép này gồm những giấy tờ gì?

> ⚠ Điều 23 khoản 2 là hồ sơ người đổi phải nộp (có thêm giấy khám sức khỏe); Điều 26 khoản 2 là hồ sơ được lưu trữ. Đề xuất tính cả hai; tác giả quyết.

- [ ] `article:26/clause:2` — *hồ sơ lưu trữ (cả khoản)*

  > 2. Hồ sơ đổi giấy phép lái xe trong Công an nhân dân khi không còn phục vụ trong lực lượng Công an, gồm:  / a) Bản sao giấy phép lái xe trong trường hợp không có trong cơ sở dữ liệu quản lý giấy phép lái xe trong Công an nhân dân hoặc sổ quản lý giấy phép lái xe; / b) Bản cam kết trong trường hợp mất giấy phép lái xe, còn hồ sơ gốc; / c) Bản sao giấy tờ chứng minh không còn phục vụ trong lực lượng Công an nhân dân hoặc công văn đề nghị đổi giấy phép lái xe trong Công an nhân dân của đơn vị để phục vụ yêu cầu công tác. 

- [x] `article:23/clause:2` — *hồ sơ nộp khi đổi GPLX trong CAND*

  > 2. Hồ sơ đổi giấy phép lái xe / a) Giấy phép lái xe trong trường hợp không có trong cơ sở dữ liệu quản lý giấy phép lái xe trong Công an nhân dân hoặc sổ quản lý giấy phép lái xe; bản cam kết trong trường hợp giấy phép lái xe bị mất, còn hồ sơ gốc; / b) Bản sao giấy tờ chứng minh thôi không còn phục vụ trong lực lượng Công an nhân dân hoặc công văn đề nghị đổi giấy phép lái xe trong Công an nhân dân của đơn vị để phục vụ yêu cầu công tác; / c) Giấy khám sức khỏe của người lái xe còn hiệu lực (bản điện tử), trường hợp do lỗi kỹ thuật không sử dụng được bản điện tử thì sử dụng bản giấy do cơ sở khám bệnh, chữa bệnh đủ tiêu chuẩn theo quy định của pháp luật về khám bệnh, chữa bệnh cấp.


**Nhận xét:** Không đồng ý tính cả hai. **Điều 23 khoản 2 là nhãn chính. Điều 26 khoản 2 là nhãn thừa**, đề xuất chuyển sang nhóm "chấp nhận được" (không bắt buộc). Câu hỏi là người đổi phải nộp những giấy tờ gì, còn Điều 26 khoản 2 là hồ sơ lưu trữ và không có giấy khám sức khỏe. Nếu tính nó là nhãn bắt buộc, một câu trả lời chỉ dựa vào nó sẽ thiếu giấy tờ mà vẫn được coi là đúng nhãn.

---

### V5-044 · test · khac · TT108

**Câu hỏi:** Người đạt kỳ sát hạch lái xe được cấp giấy phép lái xe điện tử trong bao lâu? Nếu muốn có bản PET thì nhận trong bao lâu và ở đâu?

- [x] `article:19/clause:1` — *thời hạn, nơi trả*

  > 1. Cục Cảnh sát giao thông cấp giấy phép lái xe điện tử cho người đạt kết quả kỳ sát hạch lái xe và tích hợp vào hệ thống dữ liệu điện tử trong thời hạn 02 giờ kể từ thời điểm kết thúc kỳ sát hạch lái xe. Trường hợp người dân có nhu cầu cấp giấy phép lái xe bằng vật liệu PET, Cục Cảnh sát giao thông hoặc Phòng Cảnh sát giao thông tổ chức in và trả giấy phép lái xe trong thời hạn 3,5 ngày làm việc, kể từ ngày kết thúc kỳ sát hạch lái xe; việc trả giấy phép lái xe cho người đạt kết quả kỳ sát hạch lái xe được thực hiện tại Phòng Cảnh sát giao thông hoặc qua cơ sở đào tạo (nếu có), trung tâm sát hạch hoặc qua dịch vụ bưu chính theo yêu cầu của cá nhân.


**Nhận xét:** Đạt. Nhãn trả lời đủ cả ba ý.

---

### V5-045 · test · khac · TT108

**Câu hỏi:** Công an cấp xã có tham gia giải quyết việc đổi hoặc cấp lại giấy phép lái xe không, cụ thể làm gì?

- [x] `article:38/clause:1` — *nhiệm vụ*

  > 1. Tiếp nhận, kiểm tra hồ sơ đề nghị đổi, cấp lại giấy phép lái xe.


**Nhận xét:** Đạt.

---

### V5-046 · test · khac · VBHN41

**Câu hỏi:** Nếu việc đăng ký xe có thu lệ phí thì thời hạn xử lý hồ sơ đăng ký được tính từ thời điểm nào?

- [x] `article:7/clause:5` — *mốc tính thời hạn*

  > 5. Đối với các trường hợp phải nộp lệ phí đăng ký xe thì thời hạn giải quyết đăng ký xe được tính từ khi nhận đủ hồ sơ hợp lệ và chủ xe hoàn thành việc nộp lệ phí đăng ký xe.


**Nhận xét:** Đạt.

---

### V5-047 · test · khac · VBHN41

**Câu hỏi:** Biển số xe có seri “RM” được cấp cho loại xe nào?

- [x] `article:37/clause:5/point:e` — *seri riêng*

  > 		5. Màu sắc, seri biển số xe của cơ quan, tổ chức, cá nhân trong nước: / 		e) Một số trường hợp có seri riêng, gồm: / 		Biển số xe có seri “CD” cấp cho xe máy chuyên dùng; / Biển số xe có seri “RM” cấp cho rơmoóc, sơmi rơmoóc; / Biển số xe có seri “HC” cấp cho xe ô tô phạm vi hoạt động hạn chế, xe chở người bốn bánh gắn động cơ, xe chở hàng bốn bánh gắn động cơ; / 		Biển số xe có seri “KT” cấp cho xe của doanh nghiệp quân đội được Cục Xe - Máy, Bộ Quốc phòng đề nghị đăng ký xe; / Xe có kết cấu tương tự loại xe nào thì cấp biển số xe của loại xe đó; / Biển số xe có seri riêng cấp cho đối tượng nào thì có màu sắc tương ứng theo quy định tại điểm a, điểm c, điểm d khoản 5 Điều này; / Biển số xe trúng đấu giá có gắn tem nhận diện nền màu đỏ và màu vàng, chữ màu xanh (theo Phụ lục số 04 ban hành kèm theo Thông tư này); / Biển số xe sử dụng năng lượng sạch, năng lượng xanh, thân thiện môi trường có gắn tem nhận diện màu xanh lá cây (theo Phụ lục số 04 ban hành kèm theo Thông tư này). 


**Nhận xét:** Đạt.

---

### V5-048 · test · khac · VBHN41

**Câu hỏi:** Khi phát hiện hồ sơ của một chiếc xe đã đăng ký bị làm giả, cơ quan đăng ký xe xử lý chứng nhận đăng ký và biển số của xe đó thế nào, có cần lập hồ sơ thu hồi không?

- [x] `article:25/clause:3` — *cách xử lý*

  > 3. Trường hợp cấp chứng nhận đăng ký xe, cấp biển số xe không đúng quy định của pháp luật, xe đã đăng ký nhưng phát hiện hồ sơ xe bị làm giả hoặc có kết luận của cơ quan có thẩm quyền về việc thay đổi trái phép số khung, số máy theo quy định tại điểm c và điểm e khoản 6 Điều 39 Luật Trật tự, an toàn giao thông đường bộ: Cơ quan đăng ký xe ra Quyết định thu hồi chứng nhận đăng ký xe, biển số xe của cơ quan đăng ký xe và thu lại chứng nhận đăng ký xe, biển số xe (không phải có hồ sơ thu hồi).


**Nhận xét:** Đạt.

---

### V5-049 · test · khac · VBHN41

**Câu hỏi:** Người trúng đấu giá biển số xe có thể nhận kết quả đăng ký xe ở đâu?

- [x] `article:29/clause:1/point:d` — *nơi nhận kết quả*

  > 1. Tổ chức, cá nhân thực hiện đăng ký, cấp biển số xe trúng đấu giá như sau: / 		d) Nhận kết quả đăng ký xe tại cơ quan đăng ký xe hoặc từ dịch vụ bưu chính;


**Nhận xét:** Đạt.

---

### V5-050 · test · khac · VBHN41

**Câu hỏi:** Khi đăng ký mới một chiếc xe sản xuất trong nước hoàn toàn qua mạng (dịch vụ công trực tuyến), người chủ có phải đưa xe đến để kiểm tra không, và khi nhận kết quả phải nộp gì?

- [x] `article:6/clause:3` — *trách nhiệm chủ xe khi đăng ký trực tuyến*

  > 		3. Trường hợp làm thủ tục cấp mới chứng nhận đăng ký xe, biển số xe của công dân Việt Nam cho xe sản xuất, lắp ráp và xe nhập khẩu bằng dịch vụ công trực tuyến toàn trình, chủ xe sử dụng tài khoản định danh điện tử mức độ 2 kê khai, nộp hồ sơ qua cổng dịch vụ công hoặc Ứng dụng định danh quốc gia, không phải đưa xe đến để kiểm tra, khi nhận kết quả phải nộp phiếu kiểm tra chất lượng xuất xưởng có dán bản chà số máy, số khung của xe được đóng dấu giáp lai của cơ sở sản xuất xe (đối với xe sản xuất lắp ráp) hoặc giấy chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường xe nhập khẩu hoặc thông báo miễn kiểm tra chất lượng an toàn kỹ thuật và bảo vệ môi trường xe nhập khẩu có dán bản chà số máy, số khung của xe được đóng dấu giáp lai của đơn vị nhập khẩu xe (đối với xe nhập khẩu) cho cơ quan đăng ký xe. / 		Trường hợp không có bản giấy thì nộp bản in từ hệ thống cơ sở dữ liệu điện tử phiếu kiểm tra chất lượng xuất xưởng có dán bản chà số máy, số khung xe đóng dấu giáp lai của cơ sở sản xuất xe (đối với xe sản xuất lắp ráp) hoặc chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường đối với xe nhập khẩu hoặc thông báo miễn kiểm tra chất lượng an toàn kỹ thuật và bảo vệ môi trường đối với xe nhập khẩu có dán bản chà số máy, số khung xe đóng dấu giáp lai của đơn vị nhập khẩu xe (đối với xe nhập khẩu). 


**Nhận xét:** Đạt. Nhãn trả lời đủ hai vế của câu hỏi.

---

### V5-051 · test · khac · VBHN27

**Câu hỏi:** Các khóa đào tạo lái xe đã kiểm tra hoàn thành trước khi thông tư về đào tạo lái xe năm 2025 có hiệu lực thì việc xác nhận hoàn thành khóa học thực hiện theo quy định nào?

- [x] `article:34/clause:2` — *chuyển tiếp*

  > 	2. Đối với các khóa đào tạo đã thực hiện việc kiểm tra hoàn thành khóa đào tạo trước ngày Thông tư này có hiệu lực thi hành thì tiếp tục thực hiện việc xác nhận hoàn thành khóa đào tạo theo quy định tại Thông tư số 35/2024/TT-BGTVT ngày 15 tháng 11 năm 2024 của Bộ trưởng Bộ Giao thông vận tải.


**Nhận xét:** Đạt.

---

### V5-052 · test · khac · VBHN27

**Câu hỏi:** Cơ sở đào tạo lái xe phải giữ hồ sơ kiểm tra hoàn thành khóa đào tạo trong bao lâu?

- [x] `article:15/clause:1/point:b` — *thời hạn lưu trữ*

  > 	1. Cơ sở đào tạo lái xe lưu trữ hồ sơ, tài liệu liên quan của khóa đào tạo: / 	b) 03 năm đối với: hồ sơ kiểm tra hoàn thành khóa học, các tài liệu quy định tại điểm a, điểm b, điểm c, điểm đ và điểm e quy định tại khoản 2 Điều 9 Thông tư này và mẫu số 6 Phụ lục XVII ban hành kèm theo Thông tư này.


**Nhận xét:** Đạt.

---

### V5-053 · test · khac · VBHN27

**Câu hỏi:** Người đang có giấy phép lái xe hạng B muốn học nâng lên hạng C thì cần có thời gian lái xe an toàn tối thiểu bao lâu?

- [x] `article:13/clause:2/point:a` — *thời gian lái xe an toàn*

  > 2. Người học lái xe để nâng hạng giấy phép lái xe phải đáp ứng theo quy định tại khoản 4 Điều 60 Luật Trật tự, an toàn giao thông đường bộ số 36/2024/QH15; trong đó, thời gian lái xe an toàn cho từng hạng giấy phép lái xe được quy định cụ thể như sau: / a) Hạng B lên C1, B lên C, B lên D1, B lên BE, C1 lên C, C1 lên D1, C1 lên D2, C1 lên C1E, C lên D1, C lên D2, D1 lên D2, D1 lên D, D1 lên D1E, D2 lên D, D2 lên D2E, D lên CE, D lên DE: thời gian lái xe an toàn từ 02 năm trở lên; 


**Nhận xét:** Đạt (B lên C: từ 02 năm trở lên).

---

### V5-054 · test · khac · VBHN27

**Câu hỏi:** Kỳ kiểm tra hoàn thành khóa đào tạo lái xe hạng B do ai tổ chức và gồm những nội dung nào?

- [x] `article:6/clause:4/point:a` — *tổ chức, nội dung kiểm tra*

  > 	4. Kiểm tra hoàn thành khóa đào tạo / a) Cơ sở đào tạo lái xe tổ chức kiểm tra để xét hoàn thành khóa đào tạo, gồm: nội dung đào tạo lý thuyết theo bộ câu hỏi sát hạch lý thuyết do Bộ Công an ban hành; nội dung đào tạo mô phỏng các tình huống giao thông; nội dung đào tạo thực hành lái xe với bài liên hoàn, bài tiến lùi hình chữ chi và lái xe trên đường;


**Nhận xét:** Đạt.

---

### V5-055 · test · khac · VBHN27

**Câu hỏi:** Người muốn tham gia khóa bồi dưỡng kiến thức pháp luật giao thông phải viết đơn theo mẫu nào?

- [x] `article:20/clause:1` — *mẫu đơn*

  > 	1. Đơn đề nghị học bồi dưỡng kiến thức pháp luật về giao thông đường bộ theo mẫu quy định tại Phụ lục XIV ban hành kèm theo Thông tư này.


**Nhận xét:** Đạt.

---

### V5-056 · test · khac · VBHN26

**Câu hỏi:** Người xếp hàng có được xếp hàng lên xe khi đơn vị vận tải bố trí chiếc xe không hợp với kích thước, trọng lượng của hàng không?

- [x] `article:31/clause:3` — *trách nhiệm*

  > 3. Xếp hàng hóa lên phương tiện để vận chuyển đảm bảo không vượt quá khối lượng hàng hóa chuyên chở cho phép tham gia giao thông của phương tiện. Không xếp hàng lên phương tiện khi đơn vị vận tải bố trí phương tiện không phù hợp với kích thước, khối lượng hàng hóa cần vận chuyển.


**Nhận xét:** Đạt.

---

### V5-057 · test · khac · VBHN26

**Câu hỏi:** Hàng hóa xếp lên xe làm tổng chiều cao tính từ mặt đường lớn hơn bao nhiêu mét thì được xác định là hàng siêu trường? Với xe chở công-te-nơ thì mức này là bao nhiêu?

- [x] `article:10/clause:1/point:c` — *tiêu chí chiều cao*

  > 1. Hàng siêu trường được quy định tại khoản 1 Điều 53 Luật Trật tự, an toàn giao thông đường bộ, khi xếp lên xe hoặc tổ hợp xe vận chuyển làm cho xe hoặc tổ hợp xe có ít nhất một trong các kích thước bao ngoài (kể cả hàng hóa xếp trên xe, tổ hợp xe) như sau: / c) Chiều cao tính từ điểm cao nhất của mặt đường xe chạy trở lên lớn hơn 4,2 mét; đối với xe chở công te nơ lớn hơn 4,35 mét.


**Nhận xét:** Đạt. Nhãn trả lời đủ hai mức: 4,2 m và 4,35 m.

---

### V5-058 · test · khac · VBHN26

**Câu hỏi:** Xe ô tô chở người có được chở hành lý trên nóc xe hoặc để hành lý nhô ra ngoài thân xe không?

- [x] `article:17/clause:3` — *quy định*

  > 3. Xe ô tô chở người không được phép xếp hàng hóa, hành lý nhô ra quá kích thước bao ngoài của xe và không được xếp hàng hóa, hành lý trên nóc xe (trừ trường hợp có thiết kế được cơ quan đăng kiểm chứng nhận) để đảm bảo an toàn giao thông.


**Nhận xét:** Đạt.

---

### V5-059 · test · khac · VBHN26

**Câu hỏi:** Sở Xây dựng gửi báo cáo theo quy định bằng những hình thức và phương thức nào?

- [x] `article:27/clause:4/point:b` — *phương thức báo cáo*

  > 4. Thực hiện công tác báo cáo theo quy định như sau: / b) Phương thức gửi, nhận báo cáo: Báo cáo được thể hiện dưới hình thức văn bản giấy hoặc văn bản điện tử; được gửi bằng một trong các phương thức sau: gửi trực tiếp, trực tuyến, qua dịch vụ bưu chính;


**Nhận xét:** Đạt.

---

### V5-060 · test · khac · VBHN26

**Câu hỏi:** Hồ sơ xin cấp giấy phép lưu hành xe mà cơ quan có thẩm quyền đã nhận trước khi thông tư về tải trọng, khổ giới hạn đường bộ năm 2025 có hiệu lực thì được giải quyết theo quy định nào?

- [x] `article:33/clause:2` — *chuyển tiếp*

  > 2. Đối với hồ sơ đề nghị cấp giấy phép lưu hành xe đã được cơ quan có thẩm quyền cấp giấy phép lưu hành xe tiếp nhận trước ngày Thông tư này có hiệu lực thi hành thì tiếp tục thực hiện theo quy định của Thông tư số 39/2024/TT-BGTVT ngày 15 tháng 11 năm 2024 của Bộ trưởng Bộ Giao thông vận tải./. / 


**Nhận xét:** Đạt.

---

### V5-061 · test · khac · VBHN49

**Câu hỏi:** Sửa chữa định kỳ kết cấu hạ tầng đường bộ gồm những công việc gì?

- [x] `article:35/clause:4` — *nội dung sửa chữa định kỳ (cả khoản)*

  > 4. Sửa chữa định kỳ bao gồm: / a) Sửa chữa khiếm khuyết, hư hỏng công trình, hạng mục công trình, thiết bị, thay thế bộ phận công trình, thiết bị lắp đặt vào công trình bị hư hỏng được thực hiện định kỳ về thời hạn hoặc tần suất khai thác, sử dụng theo quy chuẩn, tiêu chuẩn kỹ thuật, quy trình bảo trì kết cấu hạ tầng đường bộ;  / b) Bổ sung báo hiệu đường bộ, công trình an toàn giao thông đường bộ và các hạng mục công trình, thiết bị công trình khác để bảo đảm giao thông an toàn, thông suốt và cải thiện tình trạng kỹ thuật của công trình đang khai thác;  / c) Sửa chữa, nâng cấp kho chứa trang thiết bị, vật tư dự phòng trong lĩnh vực đường bộ; mua sắm bổ sung vật tư dự phòng phục vụ công tác phòng, chống, khắc phục hậu quả thiên tai và tìm kiếm cứu nạn; / d) Sửa chữa, nâng cấp hệ thống quản lý giao thông thông minh; trung tâm quản lý, điều hành giao thông tuyến đường cao tốc; phương tiện, thiết bị, hệ thống công nghệ phục vụ công tác quản lý, vận hành, khai thác, bảo trì công trình đường bộ; hệ thống quản lý, vận hành giao thông đường bộ; hệ thống thu phí; công trình kiểm soát tải trọng xe.


**Nhận xét:** Đạt.

---

### V5-062 · test · khac · VBHN49

**Câu hỏi:** Khi thi công công trình thủy điện trong phạm vi bảo vệ của một công trình đường bộ đang khai thác thì phải tuân theo những quy định nào của Luật Đường bộ?

- [x] `article:34/clause:1` — *chỉ dẫn quy định áp dụng*

  > 1. Khi thi công xây dựng công trình thủy lợi, thủy điện trong phạm vi bảo vệ công trình đường bộ đang khai thác phải thực hiện theo quy định tại Điều 19 và Điều 32 của Luật này. 

- ~~`VBHN49 article:19`~~ không tính: câu hỏi chỉ hỏi theo quy định nào (như V4-054)
- ~~`VBHN49 article:32`~~ không tính: câu hỏi chỉ hỏi theo quy định nào (như V4-054)

**Nhận xét:** Đạt. Đồng ý loại Điều 19 và Điều 32.

---

### V5-063 · test · khac · VBHN49

**Câu hỏi:** Khi đường cao tốc được làm bằng vốn đầu tư công, trạm dừng nghỉ trên tuyến được đầu tư theo hình thức nào?

- [x] `article:52/clause:2/point:a` — *hình thức đầu tư*

  > 2. Việc đầu tư trạm dừng nghỉ được thực hiện như sau: / a) Trường hợp dự án đường cao tốc được đầu tư theo hình thức đầu tư công, trạm dừng nghỉ được đầu tư cùng với dự án theo hình thức đầu tư công hoặc lựa chọn nhà đầu tư theo quy định của pháp luật về đấu thầu;


**Nhận xét:** Đạt.

---

### V5-064 · test · khac · VBHN49

**Câu hỏi:** Hành khách muốn được giảm giá vé xe có nghĩa vụ gì với nhà xe?

- [x] `article:60/clause:2/point:d` — *nghĩa vụ*

  > 2. Hành khách có các nghĩa vụ sau đây: / d) Xuất trình giấy tờ chứng minh thuộc đối tượng được miễn, giảm giá vé với đơn vị cung cấp dịch vụ vận tải theo quy định của pháp luật;


**Nhận xét:** Đạt.

---

### V5-065 · test · khac · VBHN55

**Câu hỏi:** Xe như thế nào thì được coi là xe quá khổ giới hạn?

- [x] `article:52/clause:1` — *định nghĩa (cả khoản)*

  > 1. Xe quá khổ giới hạn bao gồm: / a) Xe cơ giới, xe máy chuyên dùng có kích thước bao ngoài vượt quá kích thước giới hạn cho phép của xe theo quy chuẩn kỹ thuật quốc gia về xe cơ giới; / b) Xe cơ giới, xe máy chuyên dùng có kích thước bao ngoài quá khổ giới hạn của đường bộ; / c) Xe cơ giới, xe máy chuyên dùng khi chở hàng hóa có kích thước bao ngoài của xe và hàng hóa vượt quá kích thước giới hạn cho phép xếp hàng hóa của xe hoặc quá khổ giới hạn của đường bộ.


**Nhận xét:** Đạt.

---

### V5-066 · test · khac · VBHN55

**Câu hỏi:** Với vụ tai nạn giao thông đường bộ mà chưa rõ có dấu hiệu tội phạm hay không, khi điều tra có kiểm tra nồng độ cồn, ma túy của người lái xe liên quan không?

- [x] `article:83/clause:2/point:a` — *nội dung điều tra*

  > 2. Đối với tai nạn giao thông đường bộ có dấu hiệu tội phạm, việc điều tra, giải quyết thực hiện theo quy định của pháp luật về hình sự và pháp luật về tố tụng hình sự. Đối với tai nạn giao thông đường bộ chưa xác định có dấu hiệu tội phạm, nội dung điều tra, giải quyết tai nạn giao thông đường bộ bao gồm: / a) Kiểm tra nồng độ cồn, chất ma túy, các chất kích thích khác mà pháp luật cấm sử dụng đối với người điều khiển phương tiện tham gia giao thông đường bộ liên quan đến tai nạn giao thông đường bộ;


**Nhận xét:** Đạt.

---

### V5-067 · test · khac · VBHN55

**Câu hỏi:** Người ngồi sau xe máy có được đứng lên yên xe hoặc ngồi trên tay lái khi xe đang chạy không?

- [x] `article:33/clause:4/point:d` — *hành vi bị cấm*

  > 4. Người được chở trên xe mô tô hai bánh, xe mô tô ba bánh, xe gắn máy  khi tham gia giao thông đường bộ không được thực hiện các hành vi sau đây: / d) Đứng trên yên, giá đèo hàng hoặc ngồi trên tay lái;


**Nhận xét:** Đạt.

---

### V5-068 · test · khac · VBHN55

**Câu hỏi:** Xe ô tô của quân đội dùng cho mục đích quốc phòng có bị áp dụng niên hạn sử dụng không?

- [x] `article:40/clause:3/point:b` — *trường hợp không áp dụng niên hạn*

  > 3. Các trường hợp xe cơ giới không áp dụng niên hạn sử dụng bao gồm:  / b) Xe cơ giới của quân đội, công an phục vụ mục đích quốc phòng, an ninh.


**Nhận xét:** Đạt.

---

### V5-069 · test · khac · NĐ151

**Câu hỏi:** Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ lưu những thông tin gì về việc đào tạo lái xe của một người?

- [x] `article:11/clause:6/point:a` — *thông tin lưu*

  > 6. Thông tin về đào tạo lái xe; chứng chỉ bồi dưỡng kiến thức pháp luật về giao thông đường bộ cho người điều khiển xe máy chuyên dùng: / a) Họ, tên; số định danh cá nhân; ngày, tháng, năm sinh; giới tính; quê quán; quốc tịch; nơi cư trú; mã, tên cơ sở đào tạo lái xe; hạng xe đào tạo; mã, tên khóa đào tạo; ngày khai giảng, ngày bế giảng, số km đào tạo thực hành lái xe; kết quả, số giấy xác nhận hoàn thành khóa đào tạo lái xe; ngày, tháng, năm cấp giấy xác nhận hoàn thành khóa đào tạo lái xe; hạng giấy phép lái xe đã được cấp;


**Nhận xét:** Đạt.

---

### V5-070 · test · khac · NĐ151

**Câu hỏi:** Nghị định hướng dẫn Luật Trật tự, an toàn giao thông đường bộ quy định chi tiết những vấn đề gì về thiết bị giám sát hành trình, xe thô sơ và phương tiện giao thông thông minh?

- [x] `article:1/clause:4` — *phạm vi quy định chi tiết*

  > 4. Khoản 5 Điều 35 về lắp thiết bị giám sát hành trình đối với xe ô tô kinh doanh vận tải, xe vận tải nội bộ; lắp thiết bị giám sát hành trình và thiết bị ghi nhận hình ảnh người lái xe đối với xe ô tô chở người từ 08 chỗ trở lên (không kể chỗ của người lái xe) kinh doanh vận tải, xe ô tô đầu kéo, xe cứu thương, xe cứu hộ giao thông đường bộ; cấp phép hoạt động đối với phương tiện giao thông thông minh; điều kiện hoạt động của xe thô sơ.


**Nhận xét:** Đạt.

---

### V5-071 · test · khac · NĐ151

**Câu hỏi:** Bộ Giáo dục và Đào tạo có trách nhiệm gì trong việc hướng dẫn học sinh trung học phổ thông lái xe gắn máy cho an toàn?

- [x] `article:6/clause:2` — *trách nhiệm*

  > 2. Bộ Giáo dục và Đào tạo chủ trì, chỉ đạo cơ quan quản lý trường trung học phổ thông chuẩn bị cơ sở vật chất, phương tiện xe gắn máy để phối hợp với lực lượng Cảnh sát giao thông tổ chức hướng dẫn kỹ năng lái xe gắn máy an toàn.


**Nhận xét:** Đạt.

---

### V5-072 · test · khac · NĐ94

**Câu hỏi:** Trung tâm sát hạch lái xe đã được cấp giấy phép nhưng mãi không đi vào hoạt động thì sau bao lâu sẽ bị thu hồi giấy phép sát hạch?

- [x] `article:30/clause:1/point:b` — *trường hợp thu hồi*

  > 1. Trung tâm sát hạch lái xe bị thu hồi giấy phép sát hạch trong các trường hợp sau: / b) Không triển khai hoạt động sát hạch lái xe sau thời hạn 24 tháng, kể từ ngày được cấp giấy phép sát hạch;


**Nhận xét:** Đạt.

---

### V5-073 · test · khac · NĐ94

**Câu hỏi:** Điều lệ của trường, trung tâm đào tạo lái ô tô phải có những nội dung chủ yếu nào?

- [x] `article:39/clause:3` — *nội dung điều lệ*

  > 3. Xây dựng Điều lệ của cơ sở đào tạo lái xe ô tô. Điều lệ có nội dung chủ yếu sau đây: mục tiêu; nhiệm vụ, quyền hạn của cơ sở đào tạo lái xe ô tô; tổ chức các hoạt động đào tạo; nhiệm vụ và quyền của giáo viên, cán bộ quản lý; nhiệm vụ và quyền của người học; tổ chức và quản lý của cơ sở đào tạo lái xe ô tô; tài chính và tài sản.


**Nhận xét:** Đạt.

---

### V5-074 · test · khac · NĐ94

**Câu hỏi:** Khi phát hiện giáo viên dạy thực hành lái xe vi phạm thuộc trường hợp bị thu hồi giấy chứng nhận, cơ quan có thẩm quyền phải ra quyết định thu hồi trong bao lâu và công bố ở đâu?

- [x] `article:14/clause:2/point:a` — *thời hạn, nơi công bố*

  > 2. Trình tự thực hiện thu hồi: / a) Trong thời hạn 05 ngày làm việc kể từ ngày phát hiện hành vi vi phạm quy định tại khoản 1 Điều này, cơ quan có thẩm quyền ban hành quyết định thu hồi và công bố trên Cổng Dịch vụ công quốc gia, Hệ thống thông tin giải quyết thủ tục hành chính cấp tỉnh, cấp xã; đồng thời cập nhật hết hiệu lực đối với giấy chứng nhận giáo viên dạy thực hành lái xe cấp bằng hình thức điện tử;


**Nhận xét:** Đạt.

---

### V5-075 · test · khac · NĐ168

**Câu hỏi:** Một người mua lại ô tô nhưng chưa làm thủ tục sang tên đăng ký xe. Nếu xe vi phạm thì ai bị xử phạt với tư cách chủ phương tiện?

- [x] `article:47/clause:6/point:e` — *đối tượng xử phạt như chủ phương tiện*

  > 6. Chủ phương tiện bị xử phạt theo quy định tại Nghị định này là một trong các đối tượng sau đây: / e) Đối với phương tiện chưa làm thủ tục cấp mới chứng nhận đăng ký xe và biển số xe hoặc chưa làm thủ tục cấp chứng nhận đăng ký xe trong trường hợp thay đổi chủ xe theo quy định thì cá nhân, tổ chức đã mua, được chuyển nhượng, được trao đổi, được tặng cho, được thừa kế là đối tượng để áp dụng xử phạt như chủ phương tiện;


**Nhận xét:** Đạt.

---

### V5-076 · test · khac · NĐ168

**Câu hỏi:** Cơ quan, tổ chức nước ngoài được phép hoạt động tại Việt Nam có thuộc đối tượng bị xử phạt vi phạm hành chính về giao thông đường bộ theo nghị định xử phạt không?

- [x] `article:2/clause:2/point:h` — *tổ chức thuộc đối tượng*

  > 2. Tổ chức quy định tại khoản 1 Điều này bao gồm: / h) Cơ quan, tổ chức nước ngoài được cấp có thẩm quyền của Việt Nam cho phép hoạt động trên lãnh thổ Việt Nam.

- [x] `article:2/clause:1` — *khoản được dẫn chiếu: tổ chức vi phạm bị xử phạt*

  > 1. Cá nhân, tổ chức Việt Nam; cá nhân, tổ chức nước ngoài có hành vi vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ trên lãnh thổ nước Cộng hòa xã hội chủ nghĩa Việt Nam.


**Nhận xét:** Đạt. Cần cả hai nhãn: điểm h khoản 2 trả lời trực tiếp, còn khoản 1 là khoản được dẫn chiếu.

---

### V5-077 · test · khac · VBHN74

**Câu hỏi:** Có được cắm biển giới hạn tốc độ khai thác tối đa áp dụng riêng cho những loại xe có nguy cơ cao gây mất an toàn giao thông không, và cơ quan nào quyết định?

- [x] `article:10/clause:2/point:c` — *trường hợp đặt biển*

  > 2. Cơ quan có thẩm quyền quy định tại khoản 3 Điều này quyết định đặt biển báo hiệu các trường hợp dưới đây: / c) Đặt biển báo tốc độ khai thác tối đa riêng đối với các loại phương tiện có nguy cơ mất an toàn giao thông cao;

- [x] `article:10/clause:3` — *cơ quan có thẩm quyền quyết định (được dẫn chiếu)*

  > 3. Cơ quan có thẩm quyền quyết định đặt biển báo đối với các trường hợp quy định tại khoản 2 Điều này, bao gồm: / a) Cục Đường bộ Việt Nam đối với đường cao tốc được Bộ Xây dựng giao quản lý; đường cao tốc do doanh nghiệp được Nhà nước giao quản lý, vận hành, khai thác; hệ thống quốc lộ và đường khác thuộc phạm vi quản lý của Bộ Xây dựng; / b) Ủy ban nhân dân tỉnh, thành phố trực thuộc Trung ương đối với đường cao tốc, quốc lộ, đường tỉnh, đường xã, đường thôn, đường đô thị và đường chuyên dùng có hoạt động giao thông công cộng thuộc phạm vi quản lý.


**Nhận xét:** Đạt. Cần cả hai nhãn, vì câu hỏi có hai vế.

---

### V5-078 · test · khac · TT65

**Câu hỏi:** Người bị trừ hết điểm giấy phép lái xe muốn đăng ký kiểm tra lại kiến thức pháp luật giao thông thì cần nộp hồ sơ gồm những gì?

- [x] `article:7/clause:1` — *thành phần hồ sơ (cả khoản)*

  > 1. Hồ sơ đăng ký kiểm tra: / a) Đơn đề nghị kiểm tra kiến thức pháp luật về trật tự, an toàn giao thông đường bộ theo mẫu số 01 Phụ lục kèm theo Thông tư này; / b) Giấy khám sức khoẻ của người lái xe do cơ sở y tế có thẩm quyền cấp còn giá trị sử dụng.


**Nhận xét:** Đạt.

---
