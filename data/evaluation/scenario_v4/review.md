# Duyệt nhãn bộ câu hỏi v4 (60 câu)

Quy tắc nhãn: preregistration.md mục 4 và sửa đổi 10/12/2026. Với mỗi câu: tick nhãn đúng và cần; ghi nhãn thiếu, nhãn thừa, hoặc node bị loại nhưng thực ra cần. Các câu có ⚠ cần bạn quyết.

## Kết luận duyệt bổ sung — 10/12/2026

Phạm vi: đã rà soát cả 60 câu, bao gồm 53 câu còn lại và 7 câu đã được xử lý ở lượt trước. Dấu `[x]` là nhãn được duyệt theo nội dung corpus gốc như được trích trong file, KHÔNG mặc định có hiệu lực tại ngày 10/12/2026. Giữ nguyên toàn bộ câu hỏi và trích đoạn gốc để tránh làm thay đổi benchmark. Các thay đổi do hiệu lực được ghi riêng ở từng câu. Chưa có `preregistration.md`, index node và corpus đầy đủ để kiểm chứng granularity, snapshot cũng như toàn bộ các quy tắc; đây là bản duyệt nhãn dựa trên file và các văn bản tra cứu, không phải xác nhận pháp lý đầy đủ của mọi phiên bản.

| Câu | Kết luận | Số node gold |
|---|---|---:|
| V4-002 | Giữ hai node thủ tục Điều 48 khoản 3 a, b và node phạt | 3 |
| V4-005 | Tương tự V4-002 | 3 |
| V4-020 | Giữ Điều 47 khoản 5 điểm c | 2 |
| V4-029 | Thêm Điều 8 khoản 8 điểm b; không thêm Điều 48 khoản 1 điểm c vào gold bắt buộc | 2 |
| V4-035 | Giữ 6 node đích cùng 3 node trực tiếp | 9 |
| V4-046 | Giữ 7 node đích cùng 5 node trực tiếp | 12 |
| V4-054 (đối chiếu) | Chỉ giữ Điều 4 khoản 2 | 1 |

**Quy tắc bổ sung đề xuất:** (1) Với câu hỏi xử lý vi phạm, chọn cả quy định mức phạt, biện pháp và thủ tục riêng trực tiếp quyết định kết quả theo tình huống, không mở rộng sang thủ tục chung hoặc nhánh giả định không được nêu. (2) Với dẫn chiếu chứa nội dung thiết yếu, chọn cả node nguồn và các node đích cần để trả lời đủ; không chọn chỉ vì có cạnh dẫn chiếu. Nếu câu hỏi chỉ yêu cầu địa chỉ pháp lý, node nguồn đủ khi đã chỉ rõ các địa chỉ đó. (3) Với tạm giữ theo danh sách, dùng khớp trực tiếp điều khoản xử phạt áp dụng làm tiêu chí gold bắt buộc; căn cứ hành vi nền có thể ghi riêng là hỗ trợ có điều kiện. (4) Không đổi nhãn vì sửa đổi từ ngữ nếu ID điều khoản vẫn giữ; quản lý phiên bản nội dung riêng. (5) Ghi nhận overlap của tất cả node gold, kể cả node được dẫn chiếu, không sửa câu hỏi đã cố định.

## Rà soát bổ sung 53 câu — 10/12/2026

- **Gold corpus gốc:** giữ các nhãn hiện có ở 53 câu, với các lưu ý về chủ thể, điều kiện, và phạm vi truy xuất ghi tại từng câu. Không tự ý đổi corpus sang phiên bản hiện hành khi không biết snapshot đánh giá.
- **Gold hiện hành khác corpus gốc:** V4-012 và V4-023 cần bổ sung NĐ168 Điều 14 khoản 6 điểm a từ 15/08/2026; V4-042 không còn điều khoản thẩm quyền cũ trong Điều 44; V4-055 chuyển từ điểm b sang điểm a khoản 3 Điều 10 TT38; V4-058 chuyển sang khoản 1 Điều 6 TT65. V4-038 cần kiểm tra ngày hiệu lực và ngoại lệ xe kinh doanh vận tải. Các node bổ sung/thay thế này không đánh tick vào gold corpus gốc để tránh trộn phiên bản.
- **Cần lưu ý chất lượng câu hỏi:** V4-033 dùng chủ thể “nhà xe” rộng hơn điều khoản; V4-050 hỏi tổ chức nhưng ngoại lệ bản giấy ghi “cá nhân”; V4-052 cần đối chiếu granularity node thực tế. V4-042 và V4-055 nên gắn ngày snapshot nếu đánh giá luật hiện hành. V4-017 và V4-029 cần phân biệt khả năng áp dụng biện pháp tạm giữ/tịch thu và kết quả tất định.
- **Phương pháp:** đọc toàn bộ câu hỏi, các node và các node bị loại trong file; đối chiếu các quy định gốc và tập trung tra cứu những điều khoản sửa đổi có thể đổi nhãn. Chưa xác minh độc lập từng dòng trích dẫn với bản gốc chính thức hoặc mọi văn bản ngoài corpus; chưa chạy kiểm tra node trong index. Các nhận xét “giữ” là quyết định relevance theo phạm vi câu hỏi, không phải cam kết kiểm chứng toàn văn tuyệt đối.

### Nguồn đối chiếu bổ sung

- [NĐ168/2024 — toàn văn Cổng TTĐT Chính phủ](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm) (V4-001–030, 041–044).
- [NĐ238/2026 — toàn văn dạng tra cứu](https://vanban.org/van-ban/nghi-dinh-238-2026-nd-cp-sua-doi-168-2024-nd-cp-quy-dinh-xu-phat) và [bản công bố Chính phủ](https://vanban.chinhphu.vn/?docid=218613&pageid=27160&typegroupid=4).
- [Luật Đường bộ, VBHN 49/2026](https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Van-ban-hop-nhat-49-VBHN-VPQH-2026-Luat-Duong-bo-697844.aspx) (V4-031–035); Luật 24/2026 có hiệu lực 01/03/2027, không áp dụng trước ngày này.
- [Luật 36/2024 — Chính phủ](https://vanban.chinhphu.vn/?classid=1&docid=211194&pageid=27160) và [Điều 7 Luật 118/2025](https://vanban.org/van-ban/luat-sua-doi-10-luat-co-lien-quan-den-an-ninh-trat-tu-so-luat-2025-118-2025-qh15/dieu-7) (V4-036–040).
- [NĐ151/2024 — CSDL VBPL](https://vbpl.moj.gov.vn/bogiaothong/Pages/vbpq-toanvan.aspx?ItemID=174961) và [NĐ236/2026](https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Nghi-dinh-236-2026-ND-CP-sua-doi-Nghi-dinh-151-2024-ND-CP-sua-doi-boi-184-2025-ND-CP-712588.aspx) (V4-045–048).
- [NĐ94/2026 — toàn văn](https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Nghi-dinh-94-2026-ND-CP-quy-dinh-hoat-dong-dao-tao-va-sat-hach-lai-xe-699636.aspx) (V4-049–052).
- [TT38/2024 — Chính phủ](https://chinhphu.vn/?docid=211873&pageid=27160), [thông tin hợp nhất Bộ Xây dựng](https://moc.gov.vn/vn/Pages/chitiettin.aspx?ChuyenmucID=1196&IDNews=96890&tieude=hop-nhat-thong-tu-quy-dinh-ve-toc-do-va-khoang-cach-an-toan-cua-xe-co-gioi--xe-may-chuyen-dung-tham-gia-giao-thong-tren-duong-bo.aspx), [Điều 10 bản đã sửa](https://vanban.org/van-ban/thong-tu-38-2024-tt-bgtvt-toc-do-khoang-cach-an-toan-xe-co-gioi-xe-may/dieu-10) (V4-053–056).
- [TT65/2024 — toàn văn Chính phủ](https://xaydungchinhsach.chinhphu.vn/toan-van-thong-tu-quy-dinh-kiem-tra-de-duoc-phuc-hoi-diem-giay-phep-lai-xe-119241205163121283.htm), [TT105/2026](https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Thong-tu-105-2026-TT-BCA-sua-doi-Thong-65-2024-TT-BCA-713073.aspx) (V4-057–060).

---
### V4-001 · 168

**Câu hỏi:** Một tài xế xe tải chở loại hàng bắt buộc phải chằng buộc nhưng cứ để hàng nằm tự do trên thùng xe, không buộc gì cả. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:21/clause:8/point:đ` — *hành vi + mức phạt*

  > 8. Phạt tiền từ 8.000.000 đồng đến 12.000.000 đồng đối với một trong các hành vi sau đây: / đ) Vận chuyển hàng trên xe phải chằng buộc mà không chằng buộc hoặc có chằng buộc nhưng không bảo đảm an toàn theo quy định, trừ hành vi vi phạm quy định tại khoản 10 Điều này.

- [x] `article:21/clause:13/point:b` — *trừ 04 điểm*

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / b) Thực hiện hành vi quy định tại điểm a, điểm b khoản 6; điểm c, điểm d, điểm đ khoản 8; khoản 10 Điều này bị trừ điểm giấy phép lái xe 04 điểm;

- [x] `article:47/clause:5/point:h` — *khắc phục: buộc chằng buộc hàng hóa*

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / h) Thực hiện hành vi vi phạm quy định tại khoản 1, điểm đ khoản 8, khoản 10 Điều 21 thì buộc chằng buộc hàng hóa theo quy định; buộc dỡ hàng hóa trên nóc buồng lái; buộc chốt, đóng (cố định) cửa sau, cửa bên thùng xe; buộc sử dụng cơ cấu khóa hãm công-ten-nơ theo quy định.

- ~~`168 article:21/clause:11`~~ không tính: chỉ khi gây tai nạn; câu hỏi không nêu

**Nhận xét:** Giữ 3 node: mức phạt 8–12 triệu, trừ 4 điểm và buộc chằng buộc. Không giả định hàng thuộc nhóm đặc biệt ở khoản 10 hoặc có tai nạn.

---

### V4-002 · 168 · Đã duyệt

**Câu hỏi:** Tài xế một xe ô tô kinh doanh vận tải bị dừng kiểm tra và không xuất trình được giấy chứng nhận đăng kiểm của xe vì để quên ở nhà. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

> **Kết luận duyệt:** Giữ Điều 18 khoản 3 điểm c và Điều 48 khoản 3 điểm a, b.

- [x] `article:18/clause:3/point:c` — *hành vi + mức phạt (không mang theo giấy kiểm định, xe kinh doanh vận tải)*

  > 3. Phạt tiền từ 300.000 đồng đến 400.000 đồng đối với một trong các hành vi vi phạm sau đây: / c) Người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, rơ moóc, sơ mi rơ moóc và các loại xe tương tự xe ô tô kinh doanh vận tải không mang theo giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường đối với loại xe có quy định phải kiểm định.

- [x] `article:48/clause:3/point:a` — *không xuất trình được giấy tờ: lập biên bản, tạm giữ phương tiện*

  > 3. Đối với trường hợp tại thời điểm kiểm tra, người điều khiển phương tiện không xuất trình được một, một số hoặc tất cả các giấy tờ (giấy phép lái xe, chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận còn hiệu lực của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe), giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường) theo quy định (bản giấy hoặc thông tin của các giấy tờ được tích hợp trong tài khoản định danh điện tử) thì xử lý như sau: / a) Người có thẩm quyền tiến hành lập biên bản vi phạm hành chính đối với người điều khiển phương tiện về hành vi không có giấy tờ (tương ứng với những loại giấy tờ không xuất trình được), đồng thời lập biên bản vi phạm hành chính đối với chủ phương tiện về những hành vi vi phạm tương ứng quy định tại Điều 32 của Nghị định này và tạm giữ phương tiện theo quy định;

- [x] `article:48/clause:3/point:b` — *xuất trình trong thời hạn hẹn: phạt lỗi không mang theo, không phạt chủ xe*

  > 3. Đối với trường hợp tại thời điểm kiểm tra, người điều khiển phương tiện không xuất trình được một, một số hoặc tất cả các giấy tờ (giấy phép lái xe, chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận còn hiệu lực của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe), giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường) theo quy định (bản giấy hoặc thông tin của các giấy tờ được tích hợp trong tài khoản định danh điện tử) thì xử lý như sau: / b) Trong thời hạn hẹn đến giải quyết vụ việc vi phạm ghi trong biên bản vi phạm hành chính, nếu người điều khiển phương tiện kinh doanh vận tải xuất trình được các giấy tờ hoặc thông tin của các giấy tờ được tích hợp trong tài khoản định danh điện tử theo quy định thì người có thẩm quyền ra quyết định xử phạt về hành vi không mang theo giấy tờ đối với người điều khiển phương tiện và không xử phạt đối với chủ phương tiện;

- ~~`168 article:48/clause:1/point:i`~~ không tính: danh sách tạm giữ của Điều 18 không gồm khoản 3

**Nhận xét:**

**DUYỆT — giữ cả 3 node.** Điểm c khoản 3 Điều 18 quy định mức phạt 300.000–400.000 đồng đối với người lái xe kinh doanh vận tải không mang theo chứng nhận kiểm định. Điểm a khoản 3 Điều 48 quy định thủ tục ban đầu khi không xuất trình được giấy tờ (kể cả thông tin giấy tờ tích hợp điện tử): lập biên bản và tạm giữ phương tiện theo quy định. Điểm b xác định cách ra quyết định khi xuất trình đúng hạn: phạt lỗi không mang theo và không phạt chủ phương tiện. Hai điểm này cung cấp thông tin thực chất mà câu hỏi yêu cầu, không chỉ là thủ tục chung.

Không thêm điểm i khoản 1 Điều 48; không thêm điểm c khoản 3 Điều 48 (không áp dụng cho trường hợp thuộc điểm b), hoặc điểm d khoản 3 (nhánh quá hạn/không xuất trình được, chưa được nêu). Nếu trả lời thực tế có thể lưu ý nhánh quá hạn nhưng không coi là gold bắt buộc cho tình huống đã xác định là quên giấy tờ.

**Phiên bản:** từ 15/08/2026, khoản 11 Điều 19 NĐ238 đổi thuật ngữ tại điểm c khoản 3 Điều 18 và khoản 3 Điều 48 thành “chứng nhận kiểm định”; không thay đổi ID nhãn hoặc kết luận trên. Đoạn trích gốc được giữ để đối chiếu corpus.

Nguồn đối chiếu: [ND168](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm); [ND238](https://vanban.org/van-ban/nghi-dinh-238-2026-nd-cp-sua-doi-168-2024-nd-cp-quy-dinh-xu-phat/dieu-19); [ND238official](https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-238-2026-nd-cp-469913.htm).


---

### V4-003 · 168

**Câu hỏi:** Một người bày bán hàng rong trên vỉa hè của tuyến phố đã có quy định cấm bán hàng. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:12/clause:2/point:e` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 200.000 đồng đến 250.000 đồng đối với cá nhân thực hiện một trong các hành vi vi phạm sau đây: / e) Bán hàng rong hoặc bán hàng hóa nhỏ lẻ khác trên lòng đường, trên vỉa hè các tuyến phố có quy định cấm bán hàng; trừ các hành vi vi phạm quy định tại khoản 7, khoản 9 Điều này;


**Nhận xét:** Giữ 1 node: bán hàng rong ở tuyến cấm; không chuyển sang hành vi sử dụng trái phép lòng đường/vỉa hè ở khoản 7, 9 khi đề không có dữ kiện đó. Điều 47 khoản 5 điểm a không liệt kê điểm e khoản 2.

---

### V4-004 · 168

**Câu hỏi:** Một người đi bộ băng qua đường đúng lúc đèn tín hiệu dành cho người đi bộ đang báo đỏ. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:10/clause:1/point:b` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 150.000 đồng đến 250.000 đồng đối với người đi bộ thực hiện một trong các hành vi vi phạm sau đây: / b) Không chấp hành hiệu lệnh hoặc chỉ dẫn của đèn tín hiệu, biển báo hiệu, vạch kẻ đường, trừ hành vi vi phạm quy định tại điểm a khoản 2 Điều này;

- ~~`168 article:10/clause:2/point:a`~~ không tính: ngoại trừ (đi vào cao tốc), không liên quan

**Nhận xét:** Giữ 1 node: lỗi người đi bộ không chấp hành tín hiệu, 150–250 nghìn; không thuộc trường hợp đi vào cao tốc.

---

### V4-005 · 168 · Đã duyệt

**Câu hỏi:** Một tài xế taxi đang chở khách thì bị kiểm tra và phát hiện quên mang bằng lái theo người. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

> **Kết luận duyệt:** Giữ Điều 18 khoản 3 điểm a và Điều 48 khoản 3 điểm a, b.

- [x] `article:18/clause:3/point:a` — *hành vi + mức phạt (không mang theo giấy phép lái xe, xe kinh doanh vận tải)*

  > 3. Phạt tiền từ 300.000 đồng đến 400.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô kinh doanh vận tải không mang theo giấy phép lái xe, trừ hành vi vi phạm quy định tại điểm c khoản 8 Điều này;

- [x] `article:48/clause:3/point:a` — *không xuất trình được giấy tờ: lập biên bản, tạm giữ phương tiện*

  > 3. Đối với trường hợp tại thời điểm kiểm tra, người điều khiển phương tiện không xuất trình được một, một số hoặc tất cả các giấy tờ (giấy phép lái xe, chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận còn hiệu lực của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe), giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường) theo quy định (bản giấy hoặc thông tin của các giấy tờ được tích hợp trong tài khoản định danh điện tử) thì xử lý như sau: / a) Người có thẩm quyền tiến hành lập biên bản vi phạm hành chính đối với người điều khiển phương tiện về hành vi không có giấy tờ (tương ứng với những loại giấy tờ không xuất trình được), đồng thời lập biên bản vi phạm hành chính đối với chủ phương tiện về những hành vi vi phạm tương ứng quy định tại Điều 32 của Nghị định này và tạm giữ phương tiện theo quy định;

- [x] `article:48/clause:3/point:b` — *xuất trình trong thời hạn hẹn: phạt lỗi không mang theo*

  > 3. Đối với trường hợp tại thời điểm kiểm tra, người điều khiển phương tiện không xuất trình được một, một số hoặc tất cả các giấy tờ (giấy phép lái xe, chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận còn hiệu lực của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe), giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường) theo quy định (bản giấy hoặc thông tin của các giấy tờ được tích hợp trong tài khoản định danh điện tử) thì xử lý như sau: / b) Trong thời hạn hẹn đến giải quyết vụ việc vi phạm ghi trong biên bản vi phạm hành chính, nếu người điều khiển phương tiện kinh doanh vận tải xuất trình được các giấy tờ hoặc thông tin của các giấy tờ được tích hợp trong tài khoản định danh điện tử theo quy định thì người có thẩm quyền ra quyết định xử phạt về hành vi không mang theo giấy tờ đối với người điều khiển phương tiện và không xử phạt đối với chủ phương tiện;

- ~~`168 article:48/clause:1/point:i`~~ không tính: danh sách tạm giữ của Điều 18 không gồm khoản 3

**Nhận xét:**

**DUYỆT — giữ cả 3 node.** Taxi đang chở khách thuộc tình huống kinh doanh vận tải. Điểm a khoản 3 Điều 18 quy định phạt 300.000–400.000 đồng; điểm a, b khoản 3 Điều 48 giải thích thủ tục tạm giữ ban đầu và việc xử phạt lỗi không mang theo khi xuất trình giấy phép hợp lệ đúng hạn. Giữ nhãn Điều 48 với điều kiện tài xế thực sự không xuất trình được cả bản giấy và thông tin tích hợp điện tử; quên bản giấy nhưng xuất trình được thông tin điện tử hợp lệ không đồng nghĩa với không xuất trình được giấy tờ.

Không thêm điểm i khoản 1 Điều 48, điểm c hoặc d khoản 3 Điều 48 vào gold bắt buộc, cùng nguyên tắc như V4-002. Không suy diễn trường hợp giấy phép hết hiệu lực/không có giấy phép. Tạm giữ là biện pháp ngăn chặn theo thủ tục hành chính, không phải hình thức xử phạt bổ sung.

**Phiên bản:** phần mở đầu khoản 3 Điều 48 có thay đổi thuật ngữ về chứng nhận kiểm định theo khoản 11 Điều 19 NĐ238 từ 15/08/2026, không ảnh hưởng kết luận về giấy phép lái xe.

Nguồn đối chiếu: [ND168](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm); [ND238](https://vanban.org/van-ban/nghi-dinh-238-2026-nd-cp-sua-doi-168-2024-nd-cp-quy-dinh-xu-phat/dieu-19); [ND238official](https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-238-2026-nd-cp-469913.htm).


---

### V4-006 · 168

**Câu hỏi:** Một người lái máy xúc di chuyển trên đường trong khi gầu xúc và các bộ phận chuyên dùng được gắn lệch chỗ, có nguy cơ mất an toàn. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:16/clause:1/point:c` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / c) Điều khiển xe có các bộ phận chuyên dùng lắp đặt không đúng vị trí; không bảo đảm an toàn khi di chuyển;

- [x] `article:16/clause:5/point:a` — *khắc phục: buộc lắp/thay thế thiết bị hoặc khôi phục tính năng*

  > 5. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị áp dụng biện pháp khắc phục hậu quả sau đây: / a) Thực hiện hành vi vi phạm quy định tại điểm b, điểm c, điểm d khoản 1 Điều này buộc lắp đầy đủ thiết bị hoặc thay thế thiết bị đủ tiêu chuẩn, quy chuẩn an toàn kỹ thuật hoặc khôi phục lại tính năng kỹ thuật của thiết bị theo quy định;

- ~~`168 article:48/clause:1/point:h`~~ không tính: danh sách tạm giữ không gồm điểm c khoản 1

**Nhận xét:** Giữ 2 node: lắp bộ phận chuyên dùng sai vị trí và khắc phục theo điểm a khoản 5. Không thuộc danh sách tạm giữ trực tiếp ở điểm h khoản 1 Điều 48.

---

### V4-007 · 168

**Câu hỏi:** Một tài xế xe khách để hành khách nhảy lên, nhảy xuống trong lúc xe vẫn đang lăn bánh. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:20/clause:5/point:a` — *hành vi + mức phạt*

  > 5. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Để người lên, xuống xe khi xe đang chạy;

- [x] `article:20/clause:10/point:a` — *trừ 02 điểm*

  > 10. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm c, điểm d, điểm e khoản 3; điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g, điểm h, điểm i, điểm k, điểm m khoản 5; khoản 6; khoản 7 Điều này bị trừ điểm giấy phép lái xe 02 điểm;


**Nhận xét:** Giữ 2 node: cho lên xuống lúc xe chạy, 1–2 triệu và trừ 2 điểm.

---

### V4-008 · 168

**Câu hỏi:** Một người lái xe máy chuyên dùng rẽ trái tại giao lộ mà không nhường đường cho xe đang chạy tới từ hướng ngược lại. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:8/clause:5/point:e` — *hành vi + mức phạt*

  > 5. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / e) Chuyển hướng không nhường đường cho: các xe đi ngược chiều; người đi bộ, xe thô sơ đang qua đường tại nơi không có vạch kẻ đường cho người đi bộ.


**Nhận xét:** Giữ 1 node: chuyển hướng không nhường xe ngược chiều, 2–3 triệu. Không suy diễn gây tai nạn hay vi phạm khác.

---

### V4-009 · 168

**Câu hỏi:** Một tài xế xe khách bỏ lộ trình đã được cấp phép để đi theo một tuyến đường khác cho nhanh. Tài xế này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:20/clause:3/point:c` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 600.000 đồng đến 800.000 đồng đối với một trong các hành vi vi phạm sau đây: / c) Không chạy đúng tuyến đường, lịch trình, hành trình vận tải được phép hoạt động theo quy định;

- [x] `article:20/clause:10/point:a` — *trừ 02 điểm*

  > 10. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm c, điểm d, điểm e khoản 3; điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g, điểm h, điểm i, điểm k, điểm m khoản 5; khoản 6; khoản 7 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- ~~`168 article:47/clause:3/point:r`~~ không tính: chỉ khi người lái đồng thời là chủ xe/cá nhân kinh doanh vận tải; câu hỏi không nêu

**Nhận xét:** Giữ 2 node: sai tuyến/lịch trình và trừ 2 điểm. Điểm r khoản 3 Điều 47 chỉ có ý nghĩa khi trùng chủ thể kinh doanh và người lái.

---

### V4-010 · 168

**Câu hỏi:** Trong vòng một năm, một trung tâm đăng kiểm có hai đăng kiểm viên lần lượt bị xử phạt vì làm sai quy trình kiểm định xe. Trung tâm đăng kiểm này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:40/clause:2/point:b` — *hành vi + mức phạt (cơ sở đăng kiểm)*

  > 2. Phạt tiền từ 10.000.000 đồng đến 15.000.000 đồng đối với cơ sở đăng kiểm thực hiện một trong các hành vi vi phạm sau đây: / b) Có từ 02 lượt đăng kiểm viên trở lên bị xử phạt theo quy định tại khoản 1 Điều này trong thời hạn 12 tháng tính từ lần vi phạm đầu tiên;

- [x] `article:40/clause:6/point:b` — *bổ sung: tước giấy chứng nhận đủ điều kiện hoạt động 1-3 tháng*

  > 6. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng hình thức xử phạt bổ sung sau đây: / b) Thực hiện hành vi quy định tại điểm a, điểm b, điểm c, điểm d, điểm g khoản 2; khoản 4 Điều này bị tước quyền sử dụng giấy chứng nhận đủ điều kiện hoạt động kiểm định xe cơ giới từ 01 tháng đến 03 tháng.


**Nhận xét:** Giữ 2 node: hai lượt đăng kiểm viên trong 12 tháng, phạt cơ sở 10–15 triệu và tước giấy chứng nhận 1–3 tháng. Khoản 1 Điều 40 là căn cứ nền về lỗi của đăng kiểm viên, không bắt buộc vì đề đã xác định họ bị xử phạt do sai quy trình.

---

### V4-011 · 168

**Câu hỏi:** Một người đã bán chiếc xe máy của mình làm phế liệu nhưng không đi làm thủ tục thu hồi giấy đăng ký và biển số xe. Người chủ xe này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:32/clause:8/point:d` — *hành vi + mức phạt (chủ xe mô tô)*

  > 8. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đến 12.000.000 đồng đối với tổ chức là chủ xe mô tô, xe gắn máy và các loại xe tương tự xe mô tô, các loại xe tương tự xe gắn máy thực hiện một trong các hành vi vi phạm sau đây: / d) Không làm thủ tục thu hồi chứng nhận đăng ký xe, biển số xe theo quy định;

- [x] `article:32/clause:19/point:g` — *khắc phục: buộc làm thủ tục thu hồi chứng nhận đăng ký, biển số*

  > 19. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / g) Thực hiện hành vi vi phạm quy định tại điểm b khoản 3; điểm b, điểm c, điểm h khoản 7; điểm d, điểm đ khoản 8; điểm a khoản 12 Điều này buộc làm thủ tục đổi, thu hồi, cấp mới, cấp chứng nhận đăng ký xe, biển số xe, giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường theo quy định (trừ trường hợp bị tịch thu phương tiện);

- ~~`168 article:32/clause:21/point:a`~~ không tính: trừ điểm chỉ áp dụng cho điểm đ, e khoản 8
- ~~`L36 article:39/clause:6/point:a`~~ không tính: nghĩa vụ ở văn bản khác (quy tắc 10/12: không tính)
- ~~`L36 article:43/clause:2/point:a`~~ không tính: nghĩa vụ ở văn bản khác (quy tắc 10/12: không tính)

**Nhận xét:** Giữ 2 node: lỗi không thu hồi đăng ký/biển số và buộc làm thủ tục. Không thêm nghĩa vụ tại Luật 36 theo quy tắc riêng của bộ câu hỏi xử phạt. Điều 19 NĐ238 thay thuật ngữ kiểm định ở điểm g khoản 19 Điều 32; ID không đổi.

---

### V4-012 · 168

**Câu hỏi:** Một người đi xe máy tự gắn thêm một bóng đèn chiếu sáng rọi về phía sau xe. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:14/clause:1/point:đ` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với một trong các hành vi vi phạm sau đây: / đ) Điều khiển xe lắp đèn chiếu sáng về phía sau xe.


**Nhận xét:** Giữ 1 node cho corpus gốc: 400–600 nghìn. **Nếu đánh giá hiện hành:** thêm `article:14/clause:6/point:a` vì khoản 5 Điều 19 NĐ238 bổ sung cả khoản 1 Điều 14 vào phạm vi khắc phục (thay thế thiết bị đủ tiêu chuẩn hoặc khôi phục tính năng). Hiệu lực 15/08/2026.

---

### V4-013 · 168

**Câu hỏi:** Một người lái xe máy chuyên dùng gắn biển số có số khác với số ghi trong giấy đăng ký của xe. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:16/clause:2/point:d` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / d) Điều khiển xe gắn biển số không đúng với chứng nhận đăng ký xe hoặc gắn biển số không do cơ quan có thẩm quyền cấp (kể cả rơ moóc);

- [x] `article:16/clause:4/point:a` — *bổ sung: tịch thu biển số*

  > 4. Ngoài việc bị phạt tiền, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị áp dụng các hình thức xử phạt bổ sung sau đây: / a) Thực hiện hành vi quy định tại điểm d khoản 2 Điều này bị tịch thu biển số xe;

- [x] `article:48/clause:1/point:h` — *tạm giữ phương tiện*

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / h) Điểm a, điểm đ khoản 1; điểm b, điểm c, điểm d, điểm đ khoản 2; khoản 3 Điều 16;

- ~~`168 article:47/clause:3/point:a`~~ không tính: câu hỏi không nói người lái là chủ xe

**Nhận xét:** Giữ 3 node: phạt tiền, tịch thu biển số và có thể tạm giữ phương tiện. Tạm giữ không phải hình thức xử phạt và không khẳng định luôn xảy ra. Không suy diễn người lái đồng thời là chủ xe.

---

### V4-014 · 168

**Câu hỏi:** Người ngồi sau một chiếc xe máy vừa đi vừa dùng tay kéo theo một chiếc xe đạp bị hỏng. Người ngồi sau bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:12/clause:5/point:a` — *hành vi + mức phạt (người được chở)*

  > 5. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với người được chở trên xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô, các loại xe tương tự xe gắn máy thực hiện một trong các hành vi vi phạm sau đây: / a) Bám, kéo, đẩy xe khác, vật khác, dẫn dắt vật nuôi, mang vác vật cồng kềnh, đứng trên yên, giá đèo hàng hoặc ngồi trên tay lái của xe;


**Nhận xét:** Giữ 1 node: đúng chủ thể là người được chở, không phải người điều khiển xe.

---

### V4-015 · 168

**Câu hỏi:** Một đăng kiểm viên bỏ qua một số bước bắt buộc trong quy trình khi kiểm định một chiếc ô tô. Đăng kiểm viên này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:40/clause:1/point:a` — *hành vi + mức phạt (đăng kiểm viên)*

  > 1. Phạt tiền từ 8.000.000 đồng đến 10.000.000 đồng đối với cá nhân thực hiện một trong các hành vi vi phạm sau đây: / a) Không tuân thủ đúng quy định tại các quy trình, quy chuẩn kỹ thuật có liên quan trong chứng nhận, kiểm định xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới;

- [x] `article:40/clause:6/point:a` — *bổ sung: tước chứng chỉ đăng kiểm viên 1-3 tháng*

  > 6. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng hình thức xử phạt bổ sung sau đây: / a) Thực hiện hành vi quy định tại khoản 1 Điều này bị tước quyền sử dụng chứng chỉ đăng kiểm viên từ 01 tháng đến 03 tháng;


**Nhận xét:** Giữ 2 node: sai quy trình kiểm định, 8–10 triệu và tước chứng chỉ 1–3 tháng. Không thêm lỗi của trung tâm đăng kiểm.

---

### V4-016 · 168

**Câu hỏi:** Một công ty vận tải cho chạy xe khách thuộc loại bắt buộc phải có camera ghi hình người lái nhưng xe không lắp camera này. Công ty bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:26/clause:7/point:g` — *hành vi + mức phạt (tổ chức)*

  > 7. Phạt tiền từ 5.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 10.000.000 đồng đến 12.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải thực hiện một trong các hành vi vi phạm sau đây: / g) Sử dụng xe ô tô kinh doanh vận tải không lắp thiết bị ghi nhận hình ảnh người lái xe theo quy định (đối với loại xe có quy định phải lắp thiết bị ghi nhận hình ảnh người lái xe) hoặc có lắp thiết bị ghi nhận hình ảnh người lái xe nhưng không ghi, không lưu trữ được dữ liệu trên xe trong quá trình xe tham gia giao thông theo quy định hoặc làm sai lệch dữ liệu của thiết bị ghi nhận hình ảnh người lái xe lắp trên xe ô tô;

- [x] `article:26/clause:12` — *bổ sung: tước phù hiệu 1-3 tháng*

  > 12. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm quy định tại điểm c khoản 2; điểm a, điểm b, điểm đ, điểm g khoản 4; điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g khoản 7; điểm c khoản 8 Điều này còn bị áp dụng các hình thức xử phạt bổ sung tước quyền sử dụng phù hiệu từ 01 tháng đến 03 tháng (nếu có hoặc đã được cấp) đối với xe vi phạm.

- [x] `article:26/clause:13/point:c` — *khắc phục: buộc lắp thiết bị ghi nhận hình ảnh người lái*

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / c) Thực hiện hành vi quy định tại điểm đ, điểm e khoản 4; điểm c, điểm g khoản 7 Điều này buộc lắp đặt thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe, dây đai an toàn, ghế ngồi cho trẻ em mầm non, học sinh tiểu học trên xe theo đúng quy định;

- ~~`L36 article:35/clause:2`~~ không tính: nghĩa vụ ở văn bản khác (quy tắc 10/12: không tính)

**Nhận xét:** Giữ 3 node: doanh nghiệp, phạt tiền, tước phù hiệu nếu có/đã cấp và buộc lắp thiết bị. Điểm c khoản 13 Điều 26 được sửa tại khoản 3 Điều 9 NĐ238 nhưng vẫn bao gồm điểm g khoản 7; ID giữ nguyên. Không đồng nhất camera người lái với camera khoang khách.

---

### V4-017 · 168

**Câu hỏi:** Một người đưa chiếc xe máy của mình ra đường với giấy đăng ký xe đã bị tẩy xóa. Người chủ xe này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:32/clause:8/point:e` — *hành vi + mức phạt (chủ xe mô tô)*

  > 8. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đến 12.000.000 đồng đối với tổ chức là chủ xe mô tô, xe gắn máy và các loại xe tương tự xe mô tô, các loại xe tương tự xe gắn máy thực hiện một trong các hành vi vi phạm sau đây: / e) Đưa phương tiện có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) nhưng không do cơ quan có thẩm quyền cấp hoặc bị tẩy xóa tham gia giao thông; đưa phương tiện có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) nhưng không đúng với số khung, số động cơ (số máy) của xe tham gia giao thông;

- [x] `article:32/clause:18/point:b` — *bổ sung: tịch thu phương tiện khi không chứng minh được nguồn gốc*

  > 18. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các hình thức xử phạt bổ sung như sau: / b) Thực hiện hành vi quy định tại điểm đ, điểm e khoản 8; điểm đ khoản 9; điểm a khoản 12 Điều này trong trường hợp không có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) hoặc có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) nhưng không do cơ quan có thẩm quyền cấp, không đúng số khung, số động cơ (số máy) của xe hoặc bị tẩy xóa (kể cả rơ moóc và sơ mi rơ moóc) mà không chứng minh được nguồn gốc xuất xứ của phương tiện (không có giấy tờ, chứng nhận nguồn gốc xe, chứng nhận quyền sở hữu hợp pháp) thì bị tịch thu phương tiện;

- [x] `article:32/clause:19/point:i` — *khắc phục: buộc nộp lại chứng nhận đăng ký bị tẩy xóa*

  > 19. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / i) Thực hiện hành vi quy định tại điểm e khoản 8, điểm đ khoản 9 Điều này buộc nộp lại chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe), giấy chứng nhận, tem kiểm định an toàn kỹ thuật và bảo vệ môi trường của xe bị tẩy xóa;

- [x] `article:48/clause:1/point:l` — *tạm giữ phương tiện*

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / l) Điểm b, điểm đ, điểm e, điểm h khoản 8; điểm b, điểm đ khoản 9; khoản 10; điểm a khoản 11; điểm a, điểm b, điểm d khoản 12; điểm d khoản 13; điểm i khoản 14; điểm c khoản 16; khoản 17 Điều 32;

- [x] `article:32/clause:21/point:a` — *trừ 02 điểm khi chủ xe trực tiếp điều khiển*

  > 21. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm đ, điểm g, điểm m khoản 7; điểm đ, điểm e khoản 8; điểm b, điểm c, điểm d, điểm đ khoản 9; điểm a, điểm b, điểm đ khoản 11; điểm a khoản 12; điểm c khoản 13; điểm đ, điểm h khoản 14 Điều này trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện còn bị trừ điểm giấy phép lái xe 02 điểm;

- [x] `article:47/clause:3/point:a` — *chủ xe trực tiếp điều khiển: xử phạt theo Điều 32*

  > 3. Đối với những hành vi vi phạm mà cùng được quy định tại các điều khác nhau của Chương II của Nghị định này, trong trường hợp đối tượng vi phạm trùng nhau thì xử phạt như sau: / a) Các hành vi vi phạm quy định về biển số, chứng nhận đăng ký xe, chứng nhận đăng ký xe tạm thời quy định tại Điều 13 (điểm a khoản 4; điểm a khoản 6; điểm a, điểm b khoản 7; điểm a khoản 8), Điều 14 (điểm a, điểm b, điểm c khoản 2; điểm a khoản 3), Điều 16 (điểm a khoản 1; điểm a, điểm c, điểm d, điểm đ khoản 2) và các hành vi vi phạm tương ứng quy định tại Điều 32 (điểm đ, điểm e, điểm h khoản 8; điểm đ khoản 9; điểm a, điểm b khoản 12; điểm d khoản 13), trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện thì bị xử phạt theo quy định tại các điểm, khoản tương ứng của Điều 32 của Nghị định này;

- ~~`168 article:32/clause:20`~~ không tính: khoản 20 thu hồi hồ sơ đăng ký tẩy xóa/giấy tờ không do cơ quan có thẩm quyền cấp, không gồm chứng nhận bị tẩy xóa (bạn đúng)

**Nhận xét:** Giữ 6 node: phạt chủ xe, buộc nộp lại giấy tẩy xóa, quy tắc chủ trực tiếp lái, trừ điểm, khả năng tạm giữ và tịch thu có điều kiện. Không kết luận tịch thu nếu chưa xác định không chứng minh được nguồn gốc. Điều 47 khoản 3 điểm a làm rõ tránh phạt trùng tư cách.

---

### V4-018 · 168

**Câu hỏi:** Một tài xế ô tô chạy chậm hơn mức tốc độ thấp nhất ghi trên biển báo tại đoạn đường có quy định tốc độ tối thiểu. Tài xế bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:6/clause:3/point:o` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / o) Điều khiển xe chạy dưới tốc độ tối thiểu trên đoạn đường bộ có quy định tốc độ tối thiểu cho phép;


**Nhận xét:** Giữ 1 node: chạy dưới tốc độ tối thiểu, 800 nghìn–1 triệu; không mặc định hành vi cản trở hoặc gây tai nạn.

---

### V4-019 · 168

**Câu hỏi:** Một tài xế lái xe ô tô kinh doanh vận tải đưa đón học sinh nhưng chiếc xe không được sơn màu theo quy định dành cho xe chở học sinh. Tài xế bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:27/clause:3/point:c` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 3.000.000 đồng đến 5.000.000 đồng đối với người điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh, xe ô tô kinh doanh vận tải kết hợp với hoạt động đưa đón trẻ em mầm non, học sinh thực hiện một trong các hành vi vi phạm sau đây: / c) Điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh không có màu sơn theo quy định;

- [x] `article:27/clause:4` — *trừ 02 điểm*

  > 4. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi quy định tại khoản 2, khoản 3 Điều này bị trừ điểm giấy phép lái xe 02 điểm.

- ~~`151 article:30/clause:1`~~ không tính: nghĩa vụ ở văn bản khác (quy tắc 10/12: không tính)
- ~~`L36 article:46/clause:1/point:a`~~ không tính: nghĩa vụ ở văn bản khác (quy tắc 10/12: không tính)

**Nhận xét:** Giữ 2 node: lỗi người lái xe chở học sinh và trừ 2 điểm. Không thêm xử phạt doanh nghiệp. Khoản 4 Điều 27 được sửa tại khoản 2 Điều 10 NĐ238 (mở rộng thêm khoản 3a); không đổi kết quả trường hợp khoản 3.

---

### V4-020 · 168 · Đã duyệt

**Câu hỏi:** Một tài xế xe đầu kéo kéo sơ mi rơ moóc có tổng khối lượng vượt khoảng 20% so với mức được phép kéo theo ghi trong giấy kiểm định của xe. Tài xế bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

> **Kết luận duyệt:** Bổ sung/giữ Điều 47 khoản 5 điểm c.

- [x] `article:21/clause:2/point:d` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 800.000 đồng đến 1.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / d) Điều khiển xe kéo theo rơ moóc, sơ mi rơ moóc mà khối lượng toàn bộ (bao gồm khối lượng bản thân rơ moóc, sơ mi rơ moóc và khối lượng hàng chuyên chở) của rơ moóc, sơ mi rơ moóc vượt khối lượng cho phép kéo theo được ghi trong giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường của xe trên 10% đến 30%;

- [x] `article:47/clause:5/point:c` — *khắc phục: buộc hạ phần hàng quá tải (liệt kê điểm d khoản 2 Điều 21)*

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / c) Thực hiện hành vi vi phạm quy định tại điểm a, điểm b, điểm d khoản 2; điểm a, điểm d khoản 5; điểm a, điểm b khoản 6; khoản 7; điểm a, điểm b khoản 8 Điều 21 thì buộc hạ phần hàng quá tải, dỡ phần hàng vượt quá kích thước quy định theo hướng dẫn của lực lượng chức năng tại nơi phát hiện vi phạm;


**Nhận xét:**

**DUYỆT — giữ cả 2 node.** Điểm d khoản 2 Điều 21 áp dụng mức phạt 800.000–1.000.000 đồng đối với mức vượt trên 10% đến 30%. Điểm c khoản 5 Điều 47 dẫn chiếu trực tiếp đúng điểm d khoản 2 Điều 21 và yêu cầu buộc chấm dứt vi phạm bằng việc hạ phần hàng quá tải theo hướng dẫn của lực lượng chức năng. Đây là biện pháp xử lý được hỏi, không cần giả định người lái đồng thời là chủ xe. Nhãn mù trước đó thực sự thiếu node này.

**Phiên bản:** khoản 11 và khoản 13 Điều 19 NĐ238, hiệu lực 15/08/2026, lần lượt đổi thuật ngữ “giấy chứng nhận kiểm định” thành “chứng nhận kiểm định” tại điểm d khoản 2 Điều 21 và bỏ cụm “tại nơi phát hiện vi phạm” ở điểm c khoản 5 Điều 47. Cả hai ID vẫn cần giữ; không đưa địa điểm hạ tải đã bị bỏ vào đáp án theo phiên bản sau sửa đổi.

Nguồn đối chiếu: [ND168](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm); [ND238](https://vanban.org/van-ban/nghi-dinh-238-2026-nd-cp-sua-doi-168-2024-nd-cp-quy-dinh-xu-phat/dieu-19); [ND238official](https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-238-2026-nd-cp-469913.htm).


---

### V4-021 · 168

**Câu hỏi:** Một doanh nghiệp vận tải dùng xe ô tô chưa sơn màu theo quy định để chở học sinh. Doanh nghiệp bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:26/clause:6/point:c` — *hành vi + mức phạt (doanh nghiệp)*

  > 6. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức kinh doanh vận tải thực hiện một trong các hành vi vi phạm sau đây: / c) Sử dụng xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh không có màu sơn theo quy định;

- [x] `article:26/clause:13/point:đ` — *khắc phục: buộc thực hiện đúng quy định về màu sơn*

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / đ) Thực hiện hành vi quy định tại điểm c, điểm d khoản 6 Điều này buộc thực hiện đúng quy định về màu sơn, biển báo dấu hiệu nhận biết của xe.

- ~~`168 article:26/clause:14/point:a`~~ không tính: chỉ khi cá nhân kinh doanh vận tải trực tiếp lái
- ~~`168 article:47/clause:3/point:n`~~ không tính: trùng đối tượng chỉ khi cá nhân kinh doanh trực tiếp lái

**Nhận xét:** Giữ 2 node: phạt tổ chức 8–12 triệu và buộc thực hiện đúng màu sơn. Không trừ điểm cho pháp nhân.

---

### V4-022 · 168

**Câu hỏi:** Một người dân (không phải nhân viên quản lý, bảo trì đường) đi bộ vào đường cao tốc. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:10/clause:2/point:a` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với người đi bộ thực hiện một trong các hành vi vi phạm sau đây: / a) Đi vào đường cao tốc, trừ người phục vụ việc quản lý, bảo trì đường cao tốc;


**Nhận xét:** Giữ 1 node: người đi bộ vào cao tốc không thuộc ngoại lệ quản lý, bảo trì, phạt 400–600 nghìn.

---

### V4-023 · 168

**Câu hỏi:** Một người đi xe máy không có gương chiếu hậu bên trái. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:14/clause:1/point:a` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển xe không có còi; đèn soi biển số; đèn báo hãm; gương chiếu hậu bên trái người điều khiển hoặc có nhưng không có tác dụng;


**Nhận xét:** Giữ 1 node cho corpus gốc. **Nếu đánh giá hiện hành:** thêm `article:14/clause:6/point:a` theo khoản 5 Điều 19 NĐ238, áp dụng từ 15/08/2026, vì biện pháp khắc phục được mở rộng cho khoản 1 Điều 14.

---

### V4-024 · 168

**Câu hỏi:** Một tài xế ô tô vượt đèn đỏ tại ngã tư. Tài xế bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:6/clause:9/point:b` — *hành vi + mức phạt*

  > 9. Phạt tiền từ 18.000.000 đồng đến 20.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / b) Không chấp hành hiệu lệnh của đèn tín hiệu giao thông;

- [x] `article:6/clause:16/point:b` — *trừ 04 điểm*

  > 16. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / b) Thực hiện hành vi quy định tại điểm h khoản 5; khoản 6; điểm b khoản 7; điểm b, điểm c, điểm d khoản 9 Điều này bị trừ điểm giấy phép lái xe 04 điểm;

- ~~`168 article:6/clause:10/point:b`~~ không tính: chỉ khi gây tai nạn
- ~~`168 article:48/clause:1/point:a`~~ không tính: danh sách tạm giữ chỉ gồm điểm a khoản 9

**Nhận xét:** Giữ 2 node: vượt đèn đỏ, 18–20 triệu và trừ 4 điểm. Không thêm nhánh tai nạn hoặc tạm giữ theo danh sách khi không có căn cứ trực tiếp.

---

### V4-025 · 168

**Câu hỏi:** Một tài xế xe chở phế thải chạy trong nội đô ngoài khung giờ và tuyến đường được phép. Tài xế bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:25/clause:1` — *hành vi + mức phạt*

  > 1. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với hành vi điều khiển xe không chạy đúng tuyến, phạm vi, thời gian quy định.

- [x] `article:25/clause:2` — *trừ 02 điểm*

  > 2. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm quy định tại khoản 1 Điều này còn bị trừ điểm giấy phép lái xe 02 điểm.


**Nhận xét:** Giữ 2 node: Điều 25 áp dụng riêng cho xe vệ sinh môi trường/ô tô chở phế thải trong đô thị, phạt 2–3 triệu và trừ 2 điểm. Giả định xe nêu trong đề là ô tô theo phạm vi điều này.

---

### V4-026 · 168

**Câu hỏi:** Một người lái xe mang biển số nước ngoài, thuộc diện phải gắn biển số tạm thời khi lưu hành ở Việt Nam, nhưng không gắn. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:37/clause:4/point:a` — *hành vi + mức phạt*

  > 4. Phạt tiền từ 8.000.000 đồng đến 10.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển phương tiện không gắn biển số tạm thời hoặc gắn biển số tạm thời không do cơ quan có thẩm quyền cấp (nếu có quy định phải gắn biển số tạm thời);

- [x] `article:37/clause:7` — *khắc phục: buộc tái xuất phương tiện*

  > 7. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm quy định tại khoản 2; điểm b, điểm c khoản 3; điểm a khoản 4; khoản 6 Điều này còn bị áp dụng biện pháp khắc phục hậu quả buộc tái xuất phương tiện khỏi Việt Nam.


**Nhận xét:** Giữ 2 node: phạt 8–10 triệu và buộc tái xuất phương tiện; đề đã xác định thuộc diện phải gắn biển tạm.

---

### V4-027 · 168

**Câu hỏi:** Một hành khách trên xe khách tự ý mở cửa xe khi xe đang chạy. Hành khách này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:33/clause:2/point:b` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Đu, bám vào thành xe; đứng, ngồi, nằm trên mui xe, nóc xe, trong khoang chở hành lý; tự ý mở cửa xe hoặc có hành vi khác không bảo đảm an toàn khi xe đang chạy.

- ~~`168 article:33/clause:4`~~ không tính: chỉ áp dụng cho điểm a khoản 2

**Nhận xét:** Giữ 1 node: tự mở cửa khi xe chạy thuộc điểm b khoản 2 Điều 33; không mở rộng biện pháp áp dụng cho điểm a.

---

### V4-028 · 168

**Câu hỏi:** Một người dùng xe máy chở cát và để cát rơi vãi xuống mặt đường suốt dọc đường đi. Người này bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:36/clause:2/point:c` — *hành vi + mức phạt*

  > 2. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với một trong các hành vi vi phạm sau đây: / c) Vận chuyển hàng rời, vật liệu xây dựng, phế thải để rơi vãi xuống đường hoặc gây ra tiếng ồn, bụi bẩn;


**Nhận xét:** Giữ 1 node: điểm c khoản 2 Điều 36 là quy định cụ thể về vật liệu rời rơi vãi, không cộng thêm điểm b khoản 1 cho cùng hành vi. Điều 47 khoản 5 không liệt kê Điều 36.

---

### V4-029 · 168 · Đã duyệt

**Câu hỏi:** Một người lái xe máy chuyên dùng có tốc độ thiết kế thấp hơn tốc độ tối thiểu của đường cao tốc vẫn đi vào cao tốc và gây tai nạn giao thông. Người lái bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

> **Kết luận duyệt:** Loại Điều 48 khoản 1 điểm c khỏi gold bắt buộc; bổ sung Điều 8 khoản 8 điểm b làm căn cứ hành vi gốc.

- [x] `article:8/clause:9/point:e` — *hành vi + mức phạt*

  > 9. Phạt tiền từ 18.000.000 đồng đến 20.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / e) Vi phạm quy định tại điểm b khoản 8 Điều này mà gây tai nạn giao thông.

- [x] `article:8/clause:8/point:b` — *bổ sung: nội dung hành vi gốc được điểm e khoản 9 dẫn chiếu (không áp dụng thêm mức phạt của hành vi gốc)*

  > Tóm tắt căn cứ: xe máy chuyên dùng có tốc độ thiết kế thấp hơn tốc độ tối thiểu của cao tốc đi vào cao tốc, ngoại trừ phương tiện/thiết bị phục vụ quản lý, bảo trì cao tốc.

- ~~`168 article:48/clause:1/point:c`~~ không tính vào gold bắt buộc: danh sách không nêu điểm e khoản 9; có thể là evidence hỗ trợ có điều kiện, xem nhận xét.

**Nhận xét:**

**DUYỆT CÓ BỔ SUNG — 2 node gold.** Giữ điểm e khoản 9 Điều 8 (18–20 triệu đồng) và thêm điểm b khoản 8 Điều 8 làm căn cứ xác định hành vi gốc và ngoại lệ. Điểm e chỉ nêu dẫn chiếu, không tự mô tả hành vi; cần node đích để xác minh đầy đủ cấu thành vi phạm. Không cộng khung tiền phạt 14–16 triệu đồng của hành vi gốc với khung 18–20 triệu đồng của trường hợp gây tai nạn.

**Không thêm điểm c khoản 1 Điều 48 vào gold bắt buộc** theo quy ước gán nhãn chặt: danh sách nêu điểm b khoản 8 nhưng không nêu điểm e khoản 9 Điều 8. Đây là quyết định về benchmark, không phải kết luận pháp lý rằng tuyệt đối không được tạm giữ phương tiện. Điều 48 khoản 1 điểm c vẫn là căn cứ liên quan đến hành vi nền và có thể được xem xét trước khi xác định tình tiết gây tai nạn. Điểm o khoản 1 Điều 48 và Điều 125 Luật Xử lý vi phạm hành chính còn cho phép xem xét tạm giữ khi đáp ứng các điều kiện luật định; dữ kiện đề bài không đủ để khẳng định việc tạm giữ trong trường hợp cụ thể. Nếu có bộ nhãn graded relevance, có thể xếp điểm c khoản 1 Điều 48 ở nhóm evidence hỗ trợ/conditional, không phải bắt buộc. Không thêm điều khoản về xử lý tai nạn chung ngoài phạm vi benchmark.

**Lưu ý:** đây là quy tắc phân định nhãn được đề xuất để giữ tính nhất quán, không có hướng dẫn áp dụng riêng cho tổ hợp này được xác minh trong các nguồn đã tra.

Nguồn đối chiếu: [ND168](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm); [ND238](https://vanban.org/van-ban/nghi-dinh-238-2026-nd-cp-sua-doi-168-2024-nd-cp-quy-dinh-xu-phat/dieu-19); [XLVPHC](https://thuvienphapluat.vn/van-ban/vi-pham-hanh-chinh/van-ban-hop-nhat-171-2026-vbhn-lq-vpqh-luat-xu-ly-vi-pham-hanh-chinh-728304.aspx).


---

### V4-030 · 168

**Câu hỏi:** Một tài xế ô tô chở xăng dầu nhưng xe không dán biểu trưng nhận diện hàng nguy hiểm. Tài xế bị xử lý thế nào: phạt bao nhiêu tiền và còn bị áp dụng hình thức hay biện pháp nào khác không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:23/clause:3` — *hành vi + mức phạt*

  > 3. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với hành vi vận chuyển hàng nguy hiểm mà xe ô tô không dán nhãn, biểu trưng nhận diện hàng hóa nguy hiểm; xe ô tô không lắp đèn hoặc tín hiệu cảnh báo theo quy định.

- [x] `article:23/clause:7/point:a` — *trừ 02 điểm*

  > 7. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại khoản 3, khoản 4 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- ~~`168 article:23/clause:6`~~ không tính: chỉ áp dụng cho khoản 4, 5

**Nhận xét:** Giữ 2 node: thiếu biểu trưng hàng nguy hiểm và trừ 2 điểm. Khoản 6 không áp dụng cho khoản 3.

---

### V4-031 · L35

**Câu hỏi:** Một hộ kinh doanh muốn dùng xe bốn bánh chạy điện để chở khách tham quan có thu tiền. Hoạt động này phải tuân theo những quy định nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:66/clause:1` — *phải theo Luật Đường bộ và pháp luật về trật tự, an toàn giao thông*

  > 1. Doanh nghiệp, hợp tác xã, hộ kinh doanh sử dụng xe bốn bánh có gắn động cơ để kinh doanh vận tải phải thực hiện theo quy định của Luật này và quy định của pháp luật về trật tự, an toàn giao thông đường bộ. 

- [x] `article:66/clause:2` — *điều kiện: được thành lập và có giấy phép kinh doanh vận tải*

  > 2. Doanh nghiệp, hợp tác xã, hộ kinh doanh được thành lập theo quy định của pháp luật và có giấy phép kinh doanh vận tải được sử dụng xe bốn bánh có gắn động cơ để kinh doanh vận tải. 


**Nhận xét:** Giữ 2 node Điều 66: hộ kinh doanh có giấy phép và tuân thủ pháp luật đường bộ, ATGT; khoản 3 là vận tải nội bộ, không cần. Không mở rộng đến mọi điều kiện của các văn bản khác theo phạm vi corpus; nếu hỏi đầy đủ điều kiện triển khai thực tế cần thêm văn bản hướng dẫn.

---

### V4-032 · L35

**Câu hỏi:** Cơ quan nào quy định điều kiện và thời điểm thu phí sử dụng đường cao tốc, kể cả với những tuyến cao tốc chưa đáp ứng đủ yêu cầu về đường gom, trạm dừng nghỉ?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:50/clause:3` — *Chính phủ quy định điều kiện, thời điểm thu phí, kể cả cao tốc chưa đáp ứng yêu cầu*

  > 3. Chính phủ quy định về điều kiện, thời điểm thực hiện việc thu phí sử dụng đường cao tốc; việc thu phí sử dụng đường cao tốc đối với đường cao tốc thuộc trường hợp quy định tại khoản 1 Điều này mà chưa đáp ứng quy định tại khoản 1 Điều 45 và khoản 2 Điều 47 của Luật này. 


**Nhận xét:** Giữ 1 node: câu hỏi chỉ xác định cơ quan là Chính phủ; không cần triển khai nội dung các điều kiện hạ tầng được dẫn chiếu.

---

### V4-033 · L35

**Câu hỏi:** Nhà xe khách có được từ chối chở một hành khách cao tuổi, hoặc tự ý chuyển hành khách sang xe khác giữa đường khi khách không đồng ý không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:59/clause:3` — *không được từ chối, gây khó khăn cho người cao tuổi; không chuyển xe khi chưa được đồng ý*

  > 3. Không được từ chối vận tải hành khách, trừ lý do quy định tại khoản 1 Điều này; không được gây khó khăn đối với hành khách là người cao tuổi, người khuyết tật, trẻ em, phụ nữ mang thai; không được chuyển hành khách sang phương tiện khác khi chưa được sự đồng ý của hành khách, trừ trường hợp bất khả kháng.

- ~~`L35 article:59/clause:1`~~ không tính: các lý do được từ chối; không liên quan đến hành khách cao tuổi

**Nhận xét:** Giữ khoản 3 Điều 59 là gold trực tiếp: không được từ chối chỉ vì cao tuổi, không chuyển xe nếu chưa đồng ý trừ bất khả kháng. Khoản 1 Điều 59 và điểm c khoản 2 Điều 60 là căn cứ bổ trợ nếu phải liệt kê hết các lý do từ chối hợp pháp; điểm b khoản 1 Điều 58 là quyền của đơn vị kinh doanh (khác chủ thể lái xe/nhân viên). Đề dùng “nhà xe” chưa phân biệt hai chủ thể, cần lưu ý; không bắt buộc các ngoại lệ không có dữ kiện.

---

### V4-034 · L35

**Câu hỏi:** Khi một tuyến cao tốc bị tạm dừng khai thác, việc cứu nạn, cứu hộ trên tuyến đó được thực hiện theo những quy định nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:51/clause:4/point:d` — *cứu nạn, cứu hộ khi tạm dừng khai thác*

  > 4. Khi tạm dừng khai thác đường cao tốc phải thực hiện các công việc sau đây: / d) Công tác cứu nạn, cứu hộ thực hiện theo quy định của Luật này, quy định của pháp luật về trật tự, an toàn giao thông đường bộ và quy định khác của pháp luật có liên quan.

- ~~`L35 article:51/clause:3/point:c`~~ không tính: trường hợp phát hiện nguy cơ, không phải tạm dừng khai thác

**Nhận xét:** Giữ 1 node: hỏi quy định áp dụng khi tạm dừng cao tốc; dẫn chiếu chung sang luật và pháp luật liên quan đủ để xác định quy định, không truy mọi văn bản cứu hộ.

---

### V4-035 · L35 · Đã duyệt

**Câu hỏi:** Một công ty dựng biển quảng cáo trong phạm vi bảo vệ kết cấu hạ tầng đường bộ phải có những trách nhiệm gì?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

> **Kết luận duyệt:** Giữ 9 node; ghi cảnh báo overlap 11 từ.

- [x] `article:18/clause:4/point:a` — *trách nhiệm: đáp ứng khoản 1, 2, 3*

  > 4. Tổ chức, cá nhân xây dựng, lắp đặt biển quảng cáo có trách nhiệm sau đây: / a) Xây dựng, lắp đặt biển quảng cáo đáp ứng quy định tại các khoản 1, 2 và 3 Điều này; 

- [x] `article:18/clause:4/point:b` — *trách nhiệm khi tháo dỡ*

  > 4. Tổ chức, cá nhân xây dựng, lắp đặt biển quảng cáo có trách nhiệm sau đây: / b) Việc tháo dỡ biển quảng cáo, các bộ phận của biển quảng cáo không được làm ảnh hưởng đến kết cấu hạ tầng đường bộ và không được bồi thường khi có yêu cầu của cơ quan quản lý đường bộ, người quản lý, sử dụng đường bộ;

- [x] `article:18/clause:4/point:c` — *tuân thủ pháp luật khác*

  > 4. Tổ chức, cá nhân xây dựng, lắp đặt biển quảng cáo có trách nhiệm sau đây: / c) Tuân thủ quy định khác của Luật này, pháp luật về xây dựng, pháp luật về quảng cáo; 

- [x] `article:18/clause:1/point:a` — *(khoản 4 điểm a dẫn tới) vị trí được lắp đặt*

  > 1. Biển quảng cáo gồm bảng quảng cáo, băng rôn, biển hiệu, hộp đèn, màn hình chuyên quảng cáo theo quy định của pháp luật về quảng cáo. Biển quảng cáo được xây dựng, lắp đặt tại các vị trí sau đây:   / a) Trong phạm vi hành lang an toàn đường bộ, trừ hành lang an toàn đường cao tốc và hành lang an toàn đường bộ tại nút giao; 

- [x] `article:18/clause:1/point:b` — *(khoản 4 điểm a dẫn tới) vị trí tại nút giao*

  > 1. Biển quảng cáo gồm bảng quảng cáo, băng rôn, biển hiệu, hộp đèn, màn hình chuyên quảng cáo theo quy định của pháp luật về quảng cáo. Biển quảng cáo được xây dựng, lắp đặt tại các vị trí sau đây:   / b) Trường hợp nút giao có đường kính lớn hơn 02 lần chiều rộng hành lang an toàn đường bộ, thì được xây dựng, lắp đặt biển quảng cáo trong phạm vi đất giữa nút giao nhưng phải bảo đảm khoảng cách từ biển quảng cáo đến mép ngoài mặt đường theo các hướng không nhỏ hơn chiều rộng hành lang an toàn đường bộ.

- [x] `article:18/clause:2/point:a` — *(khoản 4 điểm a dẫn tới) yêu cầu*

  > 2. Việc xây dựng, lắp đặt biển quảng cáo phải đáp ứng các yêu cầu sau đây: / a) Không được che khuất báo hiệu đường bộ; không ảnh hưởng đến tầm nhìn của người điều khiển phương tiện tham gia giao thông đường bộ; 

- [x] `article:18/clause:2/point:b` — *(khoản 4 điểm a dẫn tới) yêu cầu*

  > 2. Việc xây dựng, lắp đặt biển quảng cáo phải đáp ứng các yêu cầu sau đây: / b) Không ảnh hưởng đến việc quản lý, khai thác, sử dụng và bảo trì đường bộ, không ảnh hưởng đến an toàn công trình hạ tầng trong phạm vi bảo vệ kết cấu hạ tầng đường bộ, an toàn giao thông đường bộ; 

- [x] `article:18/clause:2/point:c` — *(khoản 4 điểm a dẫn tới) yêu cầu*

  > 2. Việc xây dựng, lắp đặt biển quảng cáo phải đáp ứng các yêu cầu sau đây: / c) Biển quảng cáo phải được lắp đặt bảo đảm bền vững, an toàn, chịu được tác động của tải trọng và các tác động khác; phải được thiết kế, thẩm định và xây dựng theo quy định của Luật này, quy định của pháp luật về xây dựng, pháp luật về quảng cáo.

- [x] `article:18/clause:3` — *(khoản 4 điểm a dẫn tới) phải được chấp thuận*

  > 3. Việc xây dựng, lắp đặt biển quảng cáo quy định tại khoản 1 Điều này phải được cơ quan quản lý đường bộ chấp thuận bằng văn bản về vị trí, quy mô, kích thước biển quảng cáo, phương án thi công để bảo đảm an toàn giao thông, an toàn cho công trình đường bộ và công trình liền kề khác. 


**Nhận xét:**

**DUYỆT — giữ 9 node (3 trực tiếp + 6 dẫn chiếu bắt buộc).** Điểm a khoản 4 Điều 18 đặt ra trách nhiệm tuân thủ các khoản 1, 2, 3 nhưng không tự cung cấp nội dung các yêu cầu. Câu hỏi yêu cầu “những trách nhiệm gì”, do đó cần khai triển các node đích: vị trí được phép, điều kiện riêng đối với nút giao, an toàn/tầm nhìn, bảo vệ khai thác công trình, độ bền và thiết kế, văn bản chấp thuận. Điểm b khoản 4 quy định trách nhiệm khi tháo dỡ; điểm c khoản 4 yêu cầu tuân thủ các quy định pháp luật liên quan. Giữ cả hai trường hợp vị trí vì đề bài không xác định loại vị trí cụ thể. Không mở rộng vô hạn sang mọi quy định của pháp luật xây dựng/quảng cáo. VBHN144/2026 vẫn thể hiện các nội dung và dẫn chiếu này.

**Cảnh báo lexical overlap:** xác nhận cụm “trong phạm vi bảo vệ kết cấu hạ tầng đường bộ” trùng 11 từ liên tiếp với điểm b khoản 2 Điều 18 (đếm theo khoảng trắng, không tính dấu câu). Đây là node dẫn tới và hiện thuộc gold; không được coi là không có overlap chỉ vì không phải node gốc. Giữ nguyên câu hỏi đã cố định, ghi cờ cảnh báo và báo cáo riêng khi phân tích kết quả. Cụm này cũng là thuật ngữ pháp lý trong tên Điều 18, nên overlap không tự động chứng minh rò rỉ benchmark hay cần loại câu.

Nguồn đối chiếu: [L35](https://m.thuvienphapluat.vn/van-ban/giao-thong-van-tai/Luat-Duong-bo-2024-588811.aspx); [VBHN144](https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Van-ban-hop-nhat-144-2026-VBHN-LQ-VPQH-Luat-Duong-bo-726677.aspx?ac=emails).


---

### V4-036 · L36

**Câu hỏi:** Bằng lái xe hạng C dùng để lái xe tải có thời hạn bao lâu?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:57/clause:5/point:c` — *thời hạn 05 năm*

  > 5. Thời hạn của giấy phép lái xe được quy định như sau: / c) Giấy phép lái xe các hạng C, D1, D2, D, BE, C1E, CE, D1E, D2E và DE có thời hạn 05 năm kể từ ngày cấp.


**Nhận xét:** Giữ 1 node: GPLX hạng C có thời hạn 5 năm kể từ cấp. Luật 118 sửa khoản 9 Điều 57, không sửa điểm c khoản 5.

---

### V4-037 · L36

**Câu hỏi:** Khi một nhà máy lắp ráp ô tô trong nước, cơ quan chứng nhận phải làm những việc gì để xác nhận xe đạt yêu cầu về an toàn kỹ thuật và khí thải?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:41/clause:2/point:a` — *kiểm tra, thử nghiệm, chứng nhận*

  > 2. Việc chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường bao gồm:  / a) Kiểm tra, thử nghiệm, chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường của xe cơ giới, xe máy chuyên dùng và phụ tùng xe cơ giới, mức tiêu thụ năng lượng của xe cơ giới; 

- [x] `article:41/clause:2/point:c` — *kiểm tra, đánh giá, giám sát cơ sở sản xuất, lắp ráp*

  > 2. Việc chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường bao gồm:  / c) Kiểm tra, đánh giá, giám sát việc bảo đảm chất lượng an toàn kỹ thuật và bảo vệ môi trường, bảo hành, bảo dưỡng, triệu hồi sản phẩm, hàng hóa của cơ sở nhập khẩu, sản xuất, lắp ráp.

- ~~`L36 article:41/clause:2/point:b`~~ không tính: công nhận cơ sở thử nghiệm, không phải việc xác nhận một xe

**Nhận xét:** Giữ 2 node: thử nghiệm/chứng nhận và đánh giá/giám sát nhà máy. Không thêm công nhận cơ sở thử nghiệm vì không phải nhiệm vụ trực tiếp đối với nhà máy trong tình huống. Luật 118 sửa khoản 7 Điều 41, không phải khoản 2.

---

### V4-038 · L36

**Câu hỏi:** Khi chở một bé 7 tuổi cao 1,2 mét bằng ô tô năm chỗ, tài xế có được cho bé ngồi ghế trước cạnh mình không, và phải làm gì để bảo đảm an toàn cho bé?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:10/clause:3` — *không ngồi cùng hàng ghế người lái; dùng thiết bị an toàn*

  > 3. Khi chở trẻ em dưới 10 tuổi và chiều cao dưới 1,35 mét trên xe ô tô không được cho trẻ em ngồi cùng hàng ghế với người lái xe, trừ loại xe ô tô chỉ có một hàng ghế; người lái xe phải sử dụng, hướng dẫn sử dụng thiết bị an toàn phù hợp cho trẻ em.


**Nhận xét:** Giữ 1 node. **Hiệu lực:** khoản 3 Điều 10 có hiệu lực từ 01/07/2026 theo Luật 118/2025, đồng thời có ngoại lệ đối với thiết bị an toàn trên ô tô kinh doanh vận tải hành khách. Đề không nói xe kinh doanh vận tải, nên nếu là xe cá nhân thì cả hai nghĩa vụ áp dụng. Cần cập nhật nội dung node nếu dùng bản hiện hành; nếu snapshot trước 01/07/2026 thì không dùng quy định này như nghĩa vụ đã có hiệu lực.

---

### V4-039 · L36

**Câu hỏi:** Việc quản lý xe cộ tham gia giao thông có phải là một trong các nội dung mà Nhà nước quản lý trong lĩnh vực bảo đảm an toàn giao thông đường bộ không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:86/clause:4` — *quản lý phương tiện là nội dung quản lý nhà nước*

  > 4. Quản lý phương tiện giao thông đường bộ.


**Nhận xét:** Giữ 1 node: khoản 4 Điều 86 trực tiếp xác nhận quản lý phương tiện là nội dung quản lý nhà nước.

---

### V4-040 · L36

**Câu hỏi:** Người trúng đấu giá biển số xe phải đăng ký xe để gắn biển trong thời hạn bao lâu, và nếu quá hạn mà không đăng ký thì sao?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:38/clause:2/point:b` — *thời hạn 12 tháng (+6); quá hạn thì đấu giá lại, không hoàn tiền*

  > 2. Người trúng đấu giá biển số xe có nghĩa vụ sau đây: / b) Thực hiện thủ tục đăng ký xe để gắn biển số xe trúng đấu giá trong thời hạn 12 tháng kể từ ngày được cấp quyết định xác nhận biển số xe trúng đấu giá; trường hợp sự kiện bất khả kháng hoặc trở ngại khách quan thì thời hạn này được kéo dài thêm nhưng tối đa không quá 06 tháng. Sau thời hạn quy định, người trúng đấu giá biển số xe không thực hiện thủ tục đăng ký xe để gắn biển số xe trúng đấu giá thì biển số xe trúng đấu giá được đấu giá lại hoặc chuyển vào hệ thống đăng ký, quản lý xe và người trúng đấu giá không được hoàn trả số tiền trúng đấu giá đã nộp;


**Nhận xét:** Giữ 1 node: 12 tháng, kéo dài tối đa 6 tháng khi bất khả kháng/trở ngại khách quan; quá hạn đấu giá lại hoặc đưa vào hệ thống đăng ký, quản lý xe, không hoàn tiền. Không thêm nghĩa vụ không được hỏi.

---

### V4-041 · 168

**Câu hỏi:** Một người đưa xe máy của mình ra đường với giấy đăng ký xe làm giả và không chứng minh được nguồn gốc chiếc xe. Ngoài bị phạt tiền, chiếc xe có bị tịch thu không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:32/clause:8/point:e` — *hành vi + mức phạt (chứng nhận đăng ký không do cơ quan có thẩm quyền cấp)*

  > 8. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đến 12.000.000 đồng đối với tổ chức là chủ xe mô tô, xe gắn máy và các loại xe tương tự xe mô tô, các loại xe tương tự xe gắn máy thực hiện một trong các hành vi vi phạm sau đây: / e) Đưa phương tiện có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) nhưng không do cơ quan có thẩm quyền cấp hoặc bị tẩy xóa tham gia giao thông; đưa phương tiện có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) nhưng không đúng với số khung, số động cơ (số máy) của xe tham gia giao thông;

- [x] `article:32/clause:18/point:b` — *bổ sung: tịch thu phương tiện khi không chứng minh được nguồn gốc*

  > 18. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các hình thức xử phạt bổ sung như sau: / b) Thực hiện hành vi quy định tại điểm đ, điểm e khoản 8; điểm đ khoản 9; điểm a khoản 12 Điều này trong trường hợp không có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) hoặc có chứng nhận đăng ký xe (hoặc bản sao chứng nhận đăng ký xe có chứng thực kèm theo bản gốc giấy biên nhận của tổ chức tín dụng, chi nhánh ngân hàng nước ngoài trong trường hợp tổ chức tín dụng, chi nhánh ngân hàng nước ngoài giữ bản gốc chứng nhận đăng ký xe) nhưng không do cơ quan có thẩm quyền cấp, không đúng số khung, số động cơ (số máy) của xe hoặc bị tẩy xóa (kể cả rơ moóc và sơ mi rơ moóc) mà không chứng minh được nguồn gốc xuất xứ của phương tiện (không có giấy tờ, chứng nhận nguồn gốc xe, chứng nhận quyền sở hữu hợp pháp) thì bị tịch thu phương tiện;

- ~~`168 article:32/clause:20`~~ không tính: thu hồi giấy tờ: câu hỏi chỉ hỏi về tịch thu xe
- ~~`168 article:47/clause:3/point:a`~~ không tính: câu hỏi chỉ hỏi về tịch thu xe

**Nhận xét:** Giữ 2 node: hành vi giấy đăng ký giả và tịch thu phương tiện nếu không chứng minh được nguồn gốc. Đề xác định điều kiện tịch thu, không cần liệt kê mọi biện pháp khác.

---

### V4-042 · 168

**Câu hỏi:** Người đứng đầu Cục Đăng kiểm Việt Nam được áp dụng những hình thức xử phạt nào đối với vi phạm hành chính về giao thông đường bộ?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:44/clause:4/point:a` — *phạt cảnh cáo*

  > 4. Chánh Thanh tra Bộ Giao thông vận tải, Cục trưởng Cục Đường bộ Việt Nam, Cục trưởng Cục Đăng kiểm Việt Nam có quyền: / a) Phạt cảnh cáo;

- [x] `article:44/clause:4/point:b` — *phạt tiền đến 75 triệu*

  > 4. Chánh Thanh tra Bộ Giao thông vận tải, Cục trưởng Cục Đường bộ Việt Nam, Cục trưởng Cục Đăng kiểm Việt Nam có quyền: / b) Phạt tiền đến 75.000.000 đồng;

- [x] `article:44/clause:4/point:c` — *tước giấy phép/đình chỉ*

  > 4. Chánh Thanh tra Bộ Giao thông vận tải, Cục trưởng Cục Đường bộ Việt Nam, Cục trưởng Cục Đăng kiểm Việt Nam có quyền: / c) Tước quyền sử dụng giấy phép, chứng chỉ hành nghề có thời hạn hoặc đình chỉ hoạt động có thời hạn;

- [x] `article:44/clause:4/point:d` — *tịch thu tang vật, phương tiện*

  > 4. Chánh Thanh tra Bộ Giao thông vận tải, Cục trưởng Cục Đường bộ Việt Nam, Cục trưởng Cục Đăng kiểm Việt Nam có quyền: / d) Tịch thu tang vật, phương tiện được sử dụng để vi phạm hành chính;

- [x] `article:45/clause:2` — *thẩm quyền phạt tiền tính theo cá nhân; với tổ chức gấp 2 lần (nhãn của bạn)*

  > 2. Thẩm quyền xử phạt vi phạm hành chính của các chức danh quy định tại Điều 42, Điều 43 và Điều 44 của Nghị định này là thẩm quyền áp dụng đối với một hành vi vi phạm hành chính của cá nhân; trong trường hợp phạt tiền, thẩm quyền xử phạt tổ chức gấp 02 lần thẩm quyền xử phạt cá nhân.

- ~~`168 article:44/clause:4/point:đ`~~ không tính: khắc phục hậu quả không phải hình thức xử phạt (bạn đúng)

**Nhận xét:** **Chỉ duyệt cho corpus gốc.** Điều 44 khoản 4 điểm a–d đúng bốn hình thức xử phạt theo NĐ168 gốc; Điều 45 khoản 2 giải thích giới hạn phạt cá nhân/tổ chức. Nếu chỉ hỏi tên hình thức, Điều 45 khoản 2 là hỗ trợ chứ không thiết yếu; giữ theo quy tắc đã đối chiếu trong file. **Không dùng gold này cho pháp luật hiện hành:** Điều 15 NĐ238 thay toàn bộ Điều 44 từ 15/08/2026 và không còn chức danh Cục trưởng Cục Đăng kiểm Việt Nam trong điều này. Cần kiểm tra thẩm quyền theo hệ thống văn bản hiện hành khác nếu muốn trả lời ngoài corpus; không suy diễn chức danh này không có bất kỳ thẩm quyền nào.

---

### V4-043 · 168

**Câu hỏi:** Một xưởng tự lắp ráp xe ba bánh gắn động cơ để bán mà không được phép. Ngoài bị phạt tiền, xưởng này còn phải chịu biện pháp khắc phục hậu quả nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:31/clause:2` — *hành vi + mức phạt (sản xuất, lắp ráp trái phép)*

  > 2. Phạt tiền từ 40.000.000 đồng đến 50.000.000 đồng đối với cá nhân, từ 80.000.000 đồng đến 100.000.000 đồng đối với tổ chức thực hiện hành vi sản xuất biển số trái phép hoặc sản xuất, lắp ráp trái phép phương tiện giao thông cơ giới đường bộ.

- [x] `article:31/clause:4` — *khắc phục: buộc nộp lại số lợi bất hợp pháp*

  > 4. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi quy định tại khoản 1, khoản 2 Điều này còn bị áp dụng biện pháp khắc phục hậu quả buộc nộp lại số lợi bất hợp pháp có được do thực hiện vi phạm hành chính.

- ~~`168 article:31/clause:3`~~ không tính: tịch thu là hình thức xử phạt bổ sung; câu hỏi chỉ hỏi biện pháp khắc phục

**Nhận xét:** Giữ 2 node: hành vi lắp ráp trái phép và buộc nộp lại số lợi bất hợp pháp. Tịch thu ở khoản 3 là xử phạt bổ sung, không phải biện pháp khắc phục; đúng phạm vi câu hỏi.

---

### V4-044 · 168

**Câu hỏi:** Một cá nhân kinh doanh vận tải tự mình lái chiếc xe đã quá niên hạn sử dụng so với loại hình kinh doanh đã đăng ký. Ngoài bị phạt tiền, người này có bị trừ điểm giấy phép lái xe không?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:26/clause:14/point:a` — *trừ 02 điểm khi cá nhân kinh doanh vận tải trực tiếp lái*

  > 14. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm đ khoản 2; điểm b, điểm c, điểm d khoản 6; điểm b, điểm c, điểm e, điểm i khoản 7 Điều này trong trường hợp cá nhân kinh doanh vận tải là người trực tiếp điều khiển phương tiện còn bị trừ điểm giấy phép lái xe 02 điểm;

- [x] `article:26/clause:7/point:i` — *hành vi niên hạn (được khoản 14 dẫn chiếu)*

  > 7. Phạt tiền từ 5.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 10.000.000 đồng đến 12.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải thực hiện một trong các hành vi vi phạm sau đây: / i) Sử dụng phương tiện kinh doanh vận tải có niên hạn sử dụng không bảo đảm điều kiện của hình thức kinh doanh đã đăng ký.

- [x] `article:47/clause:3/point:đ` — *trùng đối tượng: xử phạt theo điểm i khoản 7 Điều 26*

  > 3. Đối với những hành vi vi phạm mà cùng được quy định tại các điều khác nhau của Chương II của Nghị định này, trong trường hợp đối tượng vi phạm trùng nhau thì xử phạt như sau: / đ) Các hành vi vi phạm quy định về niên hạn sử dụng của phương tiện quy định tại Điều 13 (điểm c khoản 5) và các hành vi vi phạm tương ứng quy định tại Điều 26 (điểm i khoản 7), trong trường hợp cá nhân kinh doanh vận tải là người trực tiếp điều khiển phương tiện thì bị xử phạt theo quy định tại điểm i khoản 7 Điều 26 của Nghị định này;


**Nhận xét:** Giữ 3 node: lỗi niên hạn, quy tắc xử phạt trùng chủ thể và trừ 2 điểm. Không cần node Điều 13 khoản 5 điểm c trong gold tối thiểu vì Điều 47 chỉ rõ điều khoản xử phạt ưu tiên.

---

### V4-045 · 151

**Câu hỏi:** Một du khách nước ngoài được miễn thị thực theo chính sách đơn phương của Việt Nam muốn tự lái chiếc ô tô của mình vào Việt Nam. Hộ chiếu của người này cần đáp ứng điều kiện gì?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:32/clause:5/point:a` — *điều kiện hộ chiếu khi miễn thị thực đơn phương*

  > 5. Điều kiện đối với người nước ngoài điều khiển xe cơ giới nước ngoài tham gia giao thông tại Việt Nam: / a) Có hộ chiếu, thị thực hoặc giấy tờ có giá trị đi lại quốc tế, giấy tờ có giá trị cư trú tại Việt Nam, trừ trường hợp được miễn thị thực và không thuộc trường hợp chưa cho nhập cảnh theo quy định của pháp luật về nhập cảnh, xuất cảnh, quá cảnh, cư trú của người nước ngoài tại Việt Nam.  / Trường hợp người nước ngoài nhập cảnh theo diện đơn phương miễn thị thực thì hộ chiếu phải còn thời hạn sử dụng ít nhất 06 tháng; người nước ngoài sử dụng thị thực điện tử phải nhập cảnh qua các cửa khẩu quốc tế do Chính phủ quyết định theo quy định của pháp luật về nhập cảnh, xuất cảnh, quá cảnh, cư trú của người nước ngoài tại Việt Nam;


**Nhận xét:** Giữ 1 node: điểm a khoản 5 Điều 32 chứa điều kiện hộ chiếu đối với miễn thị thực đơn phương. Không thêm điều kiện riêng của xe hoặc hồ sơ doanh nghiệp.

---

### V4-046 · 151 · Đã duyệt

**Câu hỏi:** Thông tin về xử lý vi phạm hành chính trong cơ sở dữ liệu về an toàn giao thông đường bộ được thu thập từ những nguồn nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

> **Kết luận duyệt:** Giữ 12 node; cảnh báo nội dung 3 node đã sửa đổi.

- [x] `article:12/clause:5/point:a` — *nguồn: các CSDL ở khoản 1, 2, 4*

  > 5. Thông tin quy định tại khoản 9 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu quy định tại điểm a, điểm b, điểm d, điểm đ khoản 1; điểm a, điểm b khoản 2; điểm b khoản 4 Điều này;

- [x] `article:12/clause:5/point:b` — *CSDL hành trình, hình ảnh người lái*

  > 5. Thông tin quy định tại khoản 9 Điều 11 của Nghị định này được thu thập từ: / b) Cơ sở dữ liệu về hành trình của phương tiện giao thông đường bộ, hình ảnh người lái xe;

- [x] `article:12/clause:5/point:c` — *CSDL thời gian lái*

  > 5. Thông tin quy định tại khoản 9 Điều 11 của Nghị định này được thu thập từ: / c) Cơ sở dữ liệu về quản lý thời gian điều khiển phương tiện của người lái xe;

- [x] `article:12/clause:5/point:d` — *CSDL tai nạn*

  > 5. Thông tin quy định tại khoản 9 Điều 11 của Nghị định này được thu thập từ: / d) Cơ sở dữ liệu về tai nạn giao thông đường bộ;

- [x] `article:12/clause:5/point:đ` — *CSDL xử lý vi phạm hành chính*

  > 5. Thông tin quy định tại khoản 9 Điều 11 của Nghị định này được thu thập từ: / đ) Cơ sở dữ liệu về xử lý vi phạm hành chính về trật tự, an toàn giao thông đường bộ.

- [x] `article:12/clause:1/point:a` — *(điểm a khoản 5 dẫn tới) CSDL dân cư*

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu quốc gia về dân cư; 

- [x] `article:12/clause:1/point:b` — *(dẫn tới) CSDL đăng kiểm*

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / b) Cơ sở dữ liệu về đăng kiểm xe cơ giới, xe máy chuyên dùng do Bộ Giao thông vận tải xây dựng, quản lý; 

- [x] `article:12/clause:1/point:d` — *(dẫn tới) CSDL đăng ký xe*

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / d) Cơ sở dữ liệu về đăng ký, quản lý xe cơ giới, xe máy chuyên dùng do Bộ Công an xây dựng, quản lý; 

- [x] `article:12/clause:1/point:đ` — *(dẫn tới) CSDL khác*

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / đ) Cơ sở dữ liệu khác có liên quan đến trật tự, an toàn giao thông đường bộ.

- [x] `article:12/clause:2/point:a` — *(dẫn tới) CSDL đào tạo, sát hạch (Bộ GTVT)*

  > 2. Thông tin quy định tại khoản 6 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu về đào tạo, sát hạch cấp giấy phép lái xe, chứng chỉ bồi dưỡng kiến thức pháp luật về trật tự, an toàn giao thông đường bộ do Bộ Giao thông vận tải xây dựng, quản lý;

- [x] `article:12/clause:2/point:b` — *(dẫn tới) CSDL đào tạo, sát hạch (Bộ Công an)*

  > 2. Thông tin quy định tại khoản 6 Điều 11 của Nghị định này được thu thập từ: / b) Cơ sở dữ liệu về đào tạo, sát hạch cấp giấy phép lái xe, chứng chỉ bồi dưỡng kiến thức pháp luật về trật tự, an toàn giao thông đường bộ trong Công an nhân dân do Bộ Công an xây dựng, quản lý;

- [x] `article:12/clause:4/point:b` — *(dẫn tới) CSDL bảo hiểm bắt buộc*

  > 4. Thông tin quy định tại khoản 8 Điều 11 của Nghị định này được thu thập từ: / b) Cơ sở dữ liệu về bảo hiểm bắt buộc trách nhiệm dân sự của chủ xe cơ giới theo quy định của Chính phủ về bảo hiểm bắt buộc trách nhiệm dân sự của chủ xe cơ giới.

- ~~`151 article:11/clause:9`~~ không tính: nội dung thông tin, không phải nguồn

**Nhận xét:**

**DUYỆT — giữ 12 node (5 trực tiếp + 7 dẫn chiếu bắt buộc).** Khoản 5 Điều 12 xác định nguồn thu thập thông tin tại khoản 9 Điều 11; điểm a chỉ liệt kê địa chỉ điều khoản. Câu hỏi hỏi “từ những nguồn nào”, không chỉ hỏi căn cứ pháp lý, do đó cần cả 7 node mà điểm a chỉ tới để gọi tên đầy đủ các nhóm CSDL. Không thêm khoản 9 Điều 11 (mô tả nội dung thông tin, không bổ sung nguồn thu thập). Không mở rộng sang những điểm không được dẫn như điểm c khoản 1, điểm c khoản 2 hoặc điểm c khoản 4.

**Cảnh báo phiên bản quan trọng:** đoạn trích trong file là nội dung NĐ151 ban đầu. Nếu corpus dùng pháp luật tại ngày 10/12/2026, cần cập nhật nội dung của ba node sau mà không đổi ID:
- `article:12/clause:1/point:b`: từ 01/07/2025 đổi tên Bộ GTVT sang Bộ Xây dựng (điểm a khoản 6 Điều 27 NĐ184); từ 01/07/2026 bổ sung CSDL thanh toán điện tử giao thông đường bộ bên cạnh CSDL đăng kiểm (khoản 1 Điều 4 NĐ236).
- `article:12/clause:2/point:a`: khoản 4 Điều 27 NĐ184 sửa nhóm CSDL đào tạo; từ 01/07/2026 khoản 2 Điều 4 NĐ236 quy định CSDL đào tạo lái xe, chứng chỉ bồi dưỡng kiến thức pháp luật về giao thông đường bộ cho người điều khiển xe máy chuyên dùng do Bộ Xây dựng quản lý.
- `article:12/clause:2/point:b`: khoản 4 Điều 27 NĐ184 thay nội dung thành CSDL sát hạch cấp giấy phép lái xe. NĐ236 bãi bỏ khoản 4 Điều 27 NĐ184 nhưng chỉ sửa trực tiếp điểm a khoản 2 Điều 12, không quy định phục hồi điểm b bản gốc. Khi hợp nhất, cần giữ nội dung điểm b đã sửa và đối chiếu nguồn pháp lý, không tự quay về nội dung năm 2024.

Khoản 5 Điều 12 vẫn dẫn chiếu đúng các ID trên tại mốc duyệt. Nhãn cấu trúc không đổi; câu trả lời về tên nguồn phải phù hợp phiên bản. Không áp dụng trước hạn các sửa đổi có hiệu lực 01/07/2027. Giữ đoạn trích gốc trong file để không âm thầm thay đổi dữ liệu benchmark.

Nguồn đối chiếu: [ND151](https://thuvienphapluat.vn/van-ban/giao-thong-van-tai/decree-151-2024-nd-cp-elaboration-of-law-on-road-traffic-order-and-safety-649173.aspx); [ND184](https://vanban.org/van-ban/nghi-dinh-184-2025-nd-cp-phan-dinh-tham-quyen-to-chuc-chinh-quyen-dia-phuong-02/phien-ban/2025-07-01); [ND236](https://vanban.org/van-ban/nghi-dinh-236-2026-nd-cp-sua-doi-151-2024-nd-cp-luat-trat-tu-an-toan-giao-thong); [ND236official](https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-236-2026-nd-cp-469899.htm).


---

### V4-047 · 151

**Câu hỏi:** Doanh nghiệp lữ hành quốc tế đưa người nước ngoài tự lái xe ô tô của họ vào Việt Nam có trách nhiệm gì về thủ tục nhập cảnh, cư trú cho những người lái xe này?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:35/clause:1` — *thủ tục mời, bảo lãnh nhập cảnh, xuất cảnh, cư trú*

  > 1. Thực hiện thủ tục mời, bảo lãnh người nước ngoài điều khiển xe cơ giới nước ngoài nhập cảnh, xuất cảnh, cư trú tại Việt Nam, trừ trường hợp được miễn thị thực; thực hiện các quy định của pháp luật về nhập cảnh, xuất cảnh, quá cảnh, cư trú của người nước ngoài tại Việt Nam và pháp luật khác có liên quan. 


**Nhận xét:** Giữ 1 node: trách nhiệm mời/bảo lãnh xuất nhập cảnh và cư trú, ngoại lệ miễn thị thực. NĐ236 sửa khoản 2 và 4 Điều 35, không phải khoản 1.

---

### V4-048 · 151

**Câu hỏi:** Ở cấp tỉnh, cơ quan nào chịu trách nhiệm quản lý nhà nước đối với cơ sở dữ liệu về an toàn giao thông đường bộ?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:15/clause:3` — *UBND cấp tỉnh quản lý nhà nước về CSDL*

  > 3. Ủy ban nhân dân các tỉnh, thành phố trực thuộc Trung ương trong phạm vi nhiệm vụ, quyền hạn được giao có trách nhiệm quản lý nhà nước về Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ theo thẩm quyền.


**Nhận xét:** Giữ 1 node: UBND tỉnh/thành phố quản lý theo thẩm quyền; không nhầm với cơ quan quản lý, vận hành cơ sở dữ liệu ở trung ương.

---

### V4-049 · 94

**Câu hỏi:** Giáo viên dạy thực hành lái xe bị mất giấy chứng nhận muốn xin cấp lại thì nộp hồ sơ ở đâu và bằng những cách nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:13/clause:2/point:a` — *nơi nộp và hình thức nộp hồ sơ*

  > 2. Trình tự thực hiện / a) Cá nhân lập 01 bộ hồ sơ gửi tại Trung tâm Phục vụ hành chính công cấp tỉnh, cấp xã bằng hình thức trực tiếp hoặc qua dịch vụ bưu chính hoặc qua cổng dịch vụ công quốc gia; 


**Nhận xét:** Giữ 1 node: điểm a khoản 2 Điều 13 nêu nơi nộp và ba cách nộp hồ sơ. Không cần thành phần hồ sơ/thời hạn vì không được hỏi.

---

### V4-050 · 94

**Câu hỏi:** Một trung tâm đào tạo lái xe ô tô chuyển sang địa điểm mới và xin điều chỉnh giấy phép đào tạo. Giấy phép mới được trả cho trung tâm dưới dạng nào, có thể yêu cầu nhận bản in trên giấy không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:20/clause:1/point:c` — *trả bản điện tử; được cấp bổ sung bản giấy nếu có nhu cầu*

  > 1. Giấy phép đào tạo lái xe ô tô được cấp lại khi điều chỉnh hạng xe đào tạo, lưu lượng đào tạo và thay đổi địa điểm đào tạo / c) Kết quả giải quyết thủ tục hành chính được trả bằng bản điện tử có giá trị như bản giấy bằng một trong các hình thức: qua VNeID, Cổng Dịch vụ công quốc gia, Hệ thống thông tin giải quyết thủ tục hành chính cấp tỉnh, cấp xã; trường hợp cá nhân có nhu cầu nhận bản giấy thì được cấp bổ sung.


**Nhận xét:** Giữ 1 node vì đúng quy định trả kết quả. **Cảnh báo chủ thể:** điểm c khoản 1 Điều 20 dùng từ “cá nhân” ở ngoại lệ nhận thêm bản giấy; đề hỏi một trung tâm (có thể là tổ chức). Chỉ khẳng định chắc chắn kết quả điện tử và ngoại lệ được nêu cho cá nhân; không khẳng định tổ chức đương nhiên có quyền nhận bản giấy. Nên giữ câu cố định nhưng ghi nhãn ambiguous/giới hạn đáp án.

---

### V4-051 · 94

**Câu hỏi:** Một trung tâm dạy lái ô tô được cấp phép đào tạo bởi cơ quan không có thẩm quyền cấp. Giấy phép đó có bị thu hồi không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:21/clause:1/point:d` — *thu hồi khi cấp không đúng thẩm quyền*

  > 1. Cơ sở đào tạo bị thu hồi giấy phép đào tạo lái xe ô tô khi vi phạm một trong các trường hợp sau: / 	d) Giấy phép được cấp không đúng với thẩm quyền hoặc sai quy định;


**Nhận xét:** Giữ 1 node: cấp không đúng thẩm quyền là căn cứ thu hồi. Không hỏi thủ tục thu hồi.

---

### V4-052 · 94

**Câu hỏi:** Chủ một sân tập lái muốn được chấp thuận dùng sân để sát hạch lái xe mô tô thì phải nộp những giấy tờ gì và gửi cho cơ quan nào?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:33/clause:1` — *thành phần hồ sơ, cách gửi*

  > 1. Tổ chức, cá nhân có sân tập lái gửi 01 bộ hồ sơ qua dịch vụ bưu chính hoặc cổng dịch vụ công quốc gia đến cơ quan có thẩm quyền quy định tại khoản 1 Điều 32 Nghị định này; hồ sơ bao gồm: / a) Văn bản đề nghị chấp thuận hoạt động của sân tập lái để sát hạch lái xe mô tô theo mẫu quy định tại Mẫu số 01 Phụ lục XVIII kèm theo Nghị định này; / b) Bản vẽ bố trí mặt bằng tổng thể, hồ sơ thiết kế kích thước hình sát hạch, loại xe cơ giới dùng để sát hạch.

- [x] `article:32/clause:1` — *cơ quan có thẩm quyền: Phòng Cảnh sát giao thông*

  > 1. Phòng Cảnh sát giao thông chấp thuận, chấp thuận lại hoạt động của sân tập lái để sát hạch lái xe mô tô trên địa bàn nếu đáp ứng đủ điều kiện quy định tại Điều 31 của Nghị định này và thu hồi chấp thuận hoạt động của sân tập lái để sát hạch lái xe mô tô trên địa bàn theo quy định tại Điều 35 của Nghị định này.


**Nhận xét:** Giữ 2 node theo ID trong corpus: khoản 1 Điều 33 nêu cả hai thành phần hồ sơ và dẫn khoản 1 Điều 32 xác định Phòng CSGT. Nếu parser thực tế tách điểm a, b của khoản 1 Điều 33 thành hai leaf node độc lập thì cần map sang đúng hai ID leaf (không tính trùng parent và leaf). Chưa có index để xác nhận granularity.

---

### V4-053 · TT38

**Câu hỏi:** Tốc độ thiết kế của đường trong khu vực đô thị được xác định dựa trên căn cứ nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:5/clause:4` — *theo QCVN 07-4:2023/BXD*

  > 	Tốc độ thiết kế đường bộ trong phạm vi đô thị được xác định theo Quy chuẩn kỹ thuật quốc gia về hệ thống công trình hạ tầng kỹ thuật QCVN 07-4:2023/BXD.


**Nhận xét:** Giữ 1 node: căn cứ QCVN 07-4:2023/BXD; không mở rộng nội dung quy chuẩn vì đề chỉ hỏi căn cứ xác định.

---

### V4-054 · TT38 · Đã đối chiếu

**Câu hỏi:** Trên đoạn đường không có biển báo tốc độ tối đa và cũng không có biển báo khoảng cách giữa hai xe, tài xế phải chạy tốc độ và giữ khoảng cách theo quy định nào?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt; đã đối chiếu pháp luật và chốt đề xuất tại bản duyệt 10/12/2026

- [x] `article:4/clause:2` — *thực hiện theo Điều 6, 7, 8, 11 Thông tư*

  > 	Tại những đoạn đường không bố trí biển báo tốc độ khai thác tối đa, không bố trí biển báo khoảng cách an toàn giữa hai xe, người điều khiển phương tiện tham gia giao thông phải thực hiện theo quy định tại Điều 6, Điều 7, Điều 8 và Điều 11 Thông tư này.

- ~~`TT38 article:6`~~ không tính: câu hỏi hỏi 'theo quy định nào'; khoản 2 Điều 4 đã trả lời bằng dẫn chiếu
- ~~`TT38 article:7`~~ không tính: như trên
- ~~`TT38 article:8`~~ không tính: như trên
- ~~`TT38 article:11`~~ không tính: như trên

**Nhận xét:**

**ĐỐI CHIẾU NHẤT QUÁN — giữ 1 node.** Khoản 2 Điều 4 TT38 đã trực tiếp trả lời câu hỏi “theo quy định nào” bằng việc chỉ ra Điều 6, 7, 8 và 11. Đề bài không yêu cầu số km/h, số mét hay các điều kiện cụ thể và cũng không đủ dữ kiện phân loại xe/đường/tốc độ để chọn các ngưỡng. Không mở rộng gold sang toàn bộ bốn điều; nếu câu hỏi được đổi thành hỏi mức tốc độ/khoảng cách cụ thể thì phải chọn các node đích phù hợp. Đối chiếu VBHN74/2026 và TT38 sau sửa đổi bởi TT09/2025: kết luận này không đổi.

Nguồn đối chiếu: [TT38](https://vanban.org/van-ban/thong-tu-38-2024-tt-bgtvt-toc-do-khoang-cach-an-toan-xe-co-gioi-xe-may/dieu-4); [VBHN74](https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Van-ban-hop-nhat-74-2026-VBHN-TT-BXD-Thong-tu-quy-dinh-toc-do-va-khoang-cach-an-toan-cua-xe-co-gioi-725402.aspx).


---

### V4-055 · TT38

**Câu hỏi:** Cơ quan nào quyết định đặt biển báo tốc độ khai thác trên quốc lộ do Bộ Giao thông vận tải quản lý?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:10/clause:3/point:b` — *Cục Đường bộ Việt Nam với quốc lộ thuộc Bộ GTVT*

  > 	Cơ quan có thẩm quyền quyết định đặt biển báo đối với các trường hợp quy định tại khoản 2 Điều này, bao gồm: / 	b) Cục Đường bộ Việt Nam đối với đường cao tốc do doanh nghiệp được Nhà nước giao quản lý, vận hành, khai thác; hệ thống quốc lộ và đường khác thuộc phạm vi quản lý của Bộ Giao thông vận tải;


**Nhận xét:** **Giữ node cũ chỉ cho corpus gốc.** Từ 01/07/2025, TT09/2025 sửa khoản 3 Điều 10 TT38: thẩm quyền Cục Đường bộ Việt Nam với quốc lộ thuộc Bộ Xây dựng nằm tại `article:10/clause:3/point:a`; điểm b hiện là UBND cấp tỉnh. Nếu đánh giá hiện hành, thay ID b bằng a và lưu ý tên Bộ trong câu hỏi đã lỗi thời. Không sửa câu hỏi cố định.

---

### V4-056 · TT38

**Câu hỏi:** Tốc độ tối đa được phép chạy trên đường cao tốc là bao nhiêu?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:9/clause:2` — *120 km/h*

  > 		Tốc độ khai thác tối đa cho phép trên đường cao tốc là 120 km/h.

- ~~`TT38 article:9/clause:4`~~ không tính: trị số cụ thể theo phương án tổ chức giao thông; có thể thêm nếu bạn muốn

**Nhận xét:** Giữ 1 node: trần 120 km/h; khoản 4 về mức cụ thể theo phương án tổ chức giao thông là bổ trợ để không hiểu rằng mọi đoạn cao tốc đều được chạy 120 km/h. Đề không hỏi mức của một tuyến cụ thể.

---

### V4-057 · TT65

**Câu hỏi:** Một người đi kiểm tra kiến thức pháp luật để được phục hồi điểm giấy phép lái xe nhưng không đạt. Muốn kiểm tra lại thì đăng ký ở đâu và có phải nộp lại đầy đủ hồ sơ không?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:7/clause:3` — *nơi đăng ký kiểm tra lại; chỉ gửi đơn nếu giấy khám sức khỏe còn giá trị*

  > 3. Người đăng ký kiểm tra có thể nộp hồ sơ cho cơ quan có thẩm quyền kiểm tra quy định tại Điều 4 Thông tư này tại nơi thường trú, tạm trú, nơi ở hiện tại.  / Người có kết quả kiểm tra không đạt yêu cầu có thể đăng ký kiểm tra lại tại cơ quan có thẩm quyền đã tổ chức kiểm tra trước đó hoặc lựa chọn cơ quan có thẩm quyền kiểm tra để đề nghị kiểm tra lại. Trường hợp đề nghị kiểm tra lại, nếu giấy khám sức khỏe còn giá trị sử dụng thì người đăng ký kiểm tra chỉ gửi đơn đề nghị kiểm tra. 

- ~~`TT65 article:6/clause:5/point:b`~~ không tính: thời điểm được kiểm tra lại (sau 07 ngày làm việc), câu hỏi không hỏi

**Nhận xét:** Giữ khoản 3 Điều 7: đăng ký lại ở nơi đã tổ chức hoặc cơ quan có thẩm quyền khác; chỉ gửi đơn khi giấy khám sức khỏe còn giá trị. Điều 2 TT105 sửa toàn bộ Điều 7 từ 01/07/2026, vẫn duy trì nội dung này, bổ sung Công an cấp xã là nơi nhận hồ sơ. Nếu yêu cầu tên cụ thể cơ quan tổ chức, Điều 4 là node hỗ trợ (không đồng nhất nơi nhận với nơi kiểm tra); không cần thời gian chờ vì đề không hỏi.

---

### V4-058 · TT65

**Câu hỏi:** Bài kiểm tra kiến thức pháp luật để phục hồi điểm giấy phép lái xe gồm những phần nội dung gì?

*Nguồn nhãn:* nháp của Claude, chờ người dùng duyệt

- [x] `article:6/clause:1/point:a` — *kiểm tra lý thuyết*

  > 1. Nội dung kiểm tra, bao gồm: / a) Kiểm tra lý thuyết kiến thức pháp luật về trật tự, an toàn giao thông đường bộ được thực hiện theo câu hỏi sát hạch lý thuyết để cấp giấy phép lái xe theo quy định của Bộ trưởng Bộ Giao thông vận tải (sau đây viết gọn là kiểm tra lý thuyết kiến thức pháp luật);

- [x] `article:6/clause:1/point:b` — *kiểm tra theo mô phỏng*

  > 1. Nội dung kiểm tra, bao gồm: / b) Kiểm tra kiến thức pháp luật về trật tự, an toàn giao thông đường bộ theo mô phỏng các tình huống giao thông trên máy tính theo quy định của Bộ trưởng Bộ Giao thông vận tải (sau đây viết gọn là kiểm tra kiến thức pháp luật theo mô phỏng).


**Nhận xét:** **Duyệt hai node chỉ cho corpus gốc trước 01/07/2026.** Điều 1 và Điều 6 TT105/2026 thay Điều 6 TT65 và chấm dứt nội dung mô phỏng từ 01/07/2026. Gold hiện hành là `article:6/clause:1` (câu hỏi lý thuyết theo hạng GPLX), không phải hai điểm a, b cũ. Không sử dụng mô phỏng như phần bắt buộc hiện hành.

---

### V4-059 · TT65

**Câu hỏi:** Cơ quan có thẩm quyền phải tổ chức các đợt kiểm tra kiến thức pháp luật về giao thông thường xuyên đến mức nào và thông báo lịch kiểm tra ở đâu?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:8/clause:4` — *tần suất tổ chức (nhãn của bạn)*

  > 4. Định kỳ trước ngày 25 của tháng, cơ quan có thẩm quyền kiểm tra thông báo công khai trên Cổng thông tin điện tử thuộc phạm vi quản lý về dự kiến ngày tổ chức kiểm tra của tháng tiếp theo để người đăng ký kiểm tra lựa chọn và đăng ký ngày kiểm tra trong mẫu số 01 Phụ lục kèm theo Thông tư này. 

- [x] `article:8/clause:5` — *công khai lịch kiểm tra*

  > 5. Tổ chức kiểm tra ít nhất 02 lần trong 01 tuần và thông báo công khai ngày kiểm tra trên Cổng thông tin điện tử thuộc phạm vi quản lý. 


**Nhận xét:** Giữ 2 node: khoản 5 trực tiếp nêu tối thiểu 2 lần/tuần và nơi công khai; khoản 4 bổ sung lịch tháng trước ngày 25. Điều 3 TT105 sửa khoản 4 từ 01/07/2026 thành công bố dự kiến thời gian, địa điểm tháng sau; ID và yêu cầu chính giữ nguyên.

---

### V4-060 · TT65

**Câu hỏi:** Phòng tổ chức kiểm tra kiến thức pháp luật về giao thông phải có hệ thống camera đáp ứng yêu cầu gì?

*Nguồn nhãn:* nhãn mù đã đối chiếu (Claude + người dùng), áp dụng quy tắc 10/12

- [x] `article:5/clause:1/point:b` — *yêu cầu hệ thống camera*

  > 1. Bảo đảm về cơ sở vật chất, thiết bị thuộc quyền sử dụng của cơ quan có thẩm quyền kiểm tra: / b) Có hệ thống camera giám sát được toàn bộ hình ảnh phòng kiểm tra, có thiết bị lưu trữ dữ liệu hình ảnh camera. Hệ thống camera giám sát phải đảm bảo tính bảo mật, ngăn chặn các truy cập trái phép từ bên ngoài;


**Nhận xét:** Giữ 1 node: camera bao quát toàn phòng, lưu dữ liệu, bảo mật và ngăn truy cập trái phép; không thêm yêu cầu hạ tầng khác.

---

