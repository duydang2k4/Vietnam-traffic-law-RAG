# Duyệt bộ câu hỏi tình huống v3 — đợt 2 (SC-030 đến SC-092)

Với mỗi câu: tick các nhãn đúng và cần thiết; ghi nhãn thiếu (node id hoặc mô tả), câu hỏi mơ hồ, hoặc nhãn bị loại nhưng thực ra cần.

---
Đợt 2 áp dụng các nguyên tắc rút ra từ lần duyệt pilot: nêu rõ tài xế không phải chủ xe khi cần, câu hỏi thẩm quyền chỉ hỏi một lực lượng cụ thể, hệ quả 'gây tai nạn' được kiểm tra cả hai bước.

---

**Phạm vi duyệt:** Đánh giá benchmark theo đúng phiên bản văn bản nguồn trong dataset, không khẳng định pháp luật hiện hành ngày 07/12/2026. Tick nhãn đúng/cần thiết theo câu hỏi hoặc theo đường dẫn F; đối với nhãn có điều kiện, cần áp dụng sửa câu hỏi trong nhận xét trước khi chốt gold. R là đầy đủ hệ quả được hỏi, không phải toàn bộ chế tài có thể phát sinh. Các đoạn trích gốc và câu hỏi được giữ nguyên để tiện đối chiếu.

**Nguồn đối chiếu:**
- [NĐ 168/2024/NĐ-CP, toàn văn Chính phủ](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm)
- [Luật 36/2024/QH15, CSDL quốc gia](https://vbpl.moj.gov.vn/hoabinh/Pages/vbpq-toanvan.aspx?ItemID=170620)
- [Luật 35/2024/QH15, CSDL quốc gia](https://vbpl.moj.gov.vn/bogiaothong/Pages/vbpq-toanvan.aspx?ItemID=172475)
- [NĐ 151/2024/NĐ-CP, CSDL quốc gia](https://vbpl.moj.gov.vn/bogiaothong/Pages/vbpq-toanvan.aspx?ItemID=174961)
- [NĐ 94/2026/NĐ-CP, toàn văn Chính phủ](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-94-2026-nd-cp-quy-dinh-ve-hoat-dong-dao-tao-va-sat-hach-lai-xe-119260413103447706.htm)
- [TT 38/2024/TT-BGTVT, Công báo](https://congbao.chinhphu.vn/van-ban/thong-tu-so-38-2024-tt-bgtvt-43378/53130.htm)

**Giới hạn:** Đã rà soát từng câu với đoạn trích trong file, tra cứu nguồn ngoài và tập trung đối chiếu các điểm nghi vấn; chưa đối chiếu độc lập từng chữ của mọi đoạn trích hoặc toàn bộ văn bản sửa đổi, chưa kiểm tra node ID trong index thực tế.

**Phân bổ câu thẩm quyền:** 8/63 câu (12,7%), trong đó 7/29 câu R (24,1%) và 1/17 câu F. Mẫu trả lời đều có xu hướng “có”, tập trung Điều 41, dễ tạo shortcut. Nên giữ 4–5 câu đa dạng chủ thể/hành vi, đổi 2–3 câu (ưu tiên SC-036, SC-040, SC-050) sang hệ quả khác nếu có căn cứ phù hợp hoặc thay tình huống; thêm câu phủ định có căn cứ và phân biệt thẩm quyền theo hành vi với thẩm quyền ra quyết định của chức danh. Không tự đổi câu/nhãn trong đợt duyệt này.

### SC-030 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Người lái máy xúc bánh lốp (xe máy chuyên dùng) quay đầu xe ngay trên cầu, chỗ không có biển hay người hướng dẫn cho phép. Người đó bị phạt bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt không?

- [x] `article:8/clause:4/point:đ` — *hành vi + mức phạt* (Điều 8. Xử phạt người điều khiển xe máy chuyên dùng vi phạm quy tắc giao thông đường bộ)

  > 4. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / đ) Quay đầu xe ở phần đường dành cho người đi bộ qua đường, trên cầu, đầu cầu, ngầm, gầm cầu vượt, trừ khi có hiệu lệnh của người điều khiển giao thông hoặc chỉ dẫn của biển báo hiệu tạm thời hoặc tổ chức giao thông tại những khu vực này có bố trí nơi quay đầu xe;

- [x] `article:41/clause:4/point:c` — *thẩm quyền Trưởng Công an cấp xã* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / c) Khoản 2; điểm b, điểm c khoản 3; điểm c, điểm d, điểm đ, điểm e khoản 4 Điều 8;

- ~~`article:8/clause:8/point:d`~~ bị loại: khoản gây tai nạn không liệt kê điểm đ khoản 4
- ~~`article:8/clause:1/point:a`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn. Phạt 1–2 triệu; có thẩm quyền theo phạm vi nhiệm vụ. Nên nói rõ trên cầu không bố trí nơi quay đầu xe và không có hiệu lệnh/biển tạm thời cho phép.

---

### SC-031 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một công ty là chủ xe cứu hộ giao thông đưa xe ra đường làm nhiệm vụ trong khi xe thiếu các dụng cụ, thiết bị chuyên dụng phục vụ cứu hộ. Công ty bị phạt bao nhiêu và buộc phải khắc phục thế nào?

- [x] `article:32/clause:7/point:o` — *hành vi + mức phạt (tổ chức là chủ xe)* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 7. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức là chủ xe ô tô (kể cả rơ moóc và sơ mi rơ moóc), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / o) Đưa xe cứu hộ giao thông đường bộ không có dụng cụ, thiết bị chuyên dùng để cứu hộ, hỗ trợ cứu hộ theo quy định tham gia giao thông.

- [x] `article:32/clause:19/point:l` — *buộc lắp đặt thiết bị* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 19. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / l) Thực hiện hành vi vi phạm quy định tại điểm o khoản 7 Điều này buộc lắp đặt dụng cụ, thiết bị chuyên dùng để cứu hộ, hỗ trợ cứu hộ trên xe theo đúng quy định.

- ~~`article:47/clause:3/point:l`~~ bị loại: chỉ áp dụng khi chủ xe trực tiếp lái

**Nhận xét:** Giữ 2 nhãn; tổ chức bị phạt 8–12 triệu và buộc lắp thiết bị đúng quy định. Nên dùng “không có dụng cụ, thiết bị chuyên dùng theo quy định” thay cho “thiếu” chung chung.

---

### SC-032 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cá nhân vừa là chủ vừa tự mình lái chiếc xe cứu hộ giao thông thiếu các dụng cụ, thiết bị chuyên dụng phục vụ cứu hộ. Người này bị xử phạt theo mức dành cho người lái hay cho chủ xe, mức phạt là bao nhiêu và buộc khắc phục thế nào?

- [x] `article:47/clause:3/point:l` — *nguyên tắc: chủ xe trực tiếp lái* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Đối với những hành vi vi phạm mà cùng được quy định tại các điều khác nhau của Chương II của Nghị định này, trong trường hợp đối tượng vi phạm trùng nhau thì xử phạt như sau: / l) Các hành vi vi phạm quy định về dụng cụ, thiết bị chuyên dùng để cứu hộ, hỗ trợ cứu hộ giao thông đường bộ quy định tại Điều 29 (khoản 2) và hành vi vi phạm tương ứng quy định tại Điều 32 (điểm o khoản 7), trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện thì bị xử phạt theo quy định tại điểm o khoản 7 Điều 32 của Nghị định này;

- [x] `article:32/clause:7/point:o` — *hành vi + mức phạt chủ xe (áp dụng)* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 7. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức là chủ xe ô tô (kể cả rơ moóc và sơ mi rơ moóc), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / o) Đưa xe cứu hộ giao thông đường bộ không có dụng cụ, thiết bị chuyên dùng để cứu hộ, hỗ trợ cứu hộ theo quy định tham gia giao thông.

- [x] `article:29/clause:2` — *hành vi tương ứng của người lái* (Điều 29. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe cứu hộ giao thông đường bộ)

  > 2. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với hành vi vi phạm điều khiển xe ô tô cứu hộ giao thông đường bộ không có dụng cụ, thiết bị chuyên dùng để cứu hộ, hỗ trợ cứu hộ theo quy định.

- [x] `article:32/clause:19/point:l` — *buộc lắp đặt thiết bị* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 19. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / l) Thực hiện hành vi vi phạm quy định tại điểm o khoản 7 Điều này buộc lắp đặt dụng cụ, thiết bị chuyên dùng để cứu hộ, hỗ trợ cứu hộ trên xe theo đúng quy định.


**Nhận xét:** Giữ cả 4 nhãn theo tiêu chí truy xuất chuỗi như SC-017. Áp dụng 47/3/l để chọn 32/7/o (4–6 triệu), không cộng mức 2–3 triệu ở 29/2; 29/2 là căn cứ so sánh, 32/19/l là khắc phục. Nên mô tả rõ không có thiết bị bắt buộc theo quy định. Có thể gắn thêm thuộc tính hỗn hợp R+F, giữ nhóm R chính.

---

### SC-033 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế (không phải chủ xe) lái xe khách mà hành lý buộc trên nóc vượt ra ngoài kích thước bao ngoài của xe. Tài xế bị phạt bao nhiêu và bị trừ mấy điểm giấy phép lái xe?

- [x] `article:20/clause:3/point:e` — *hành vi + mức phạt* (Điều 20. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô chở hành khách, ô tô chở người và các loại xe tương tự xe ô tô chở hành khách vi phạm quy định về bảo đảm trật trị, an toàn giao thông)

  > 3. Phạt tiền từ 600.000 đồng đến 800.000 đồng đối với một trong các hành vi vi phạm sau đây: / e) Chở hành lý, hàng hóa vượt quá kích thước bao ngoài của xe;

- [x] `article:20/clause:10/point:a` — *trừ điểm* (Điều 20. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô chở hành khách, ô tô chở người và các loại xe tương tự xe ô tô chở hành khách vi phạm quy định về bảo đảm trật trị, an toàn giao thông)

  > 10. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm c, điểm d, điểm e khoản 3; điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g, điểm h, điểm i, điểm k, điểm m khoản 5; khoản 6; khoản 7 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- ~~`article:32/clause:7/point:đ`~~ bị loại: xử phạt chủ xe

**Nhận xét:** Giữ 2 nhãn: 600–800 nghìn, trừ 2 điểm. Đã loại trừ vai trò chủ xe.

---

### SC-034 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người lái mô tô phân khối lớn 300 cm3 nhưng chỉ có bằng lái dành cho xe đến 125 cm3. Người này bị phạt bao nhiêu và có thể bị tạm giữ xe trước khi ra quyết định xử phạt không?

- [x] `article:18/clause:7/point:a` — *hành vi + mức phạt* (Điều 18. Xử phạt, trừ điểm giấy phép lái xe các hành vi vi phạm quy định về điều kiện của người điều khiển xe cơ giới)

  > 7. Phạt tiền từ 6.000.000 đồng đến 8.000.000 đồng đối với người điều khiển xe mô tô hai bánh có dung tích xi-lanh trên 125 cm3 trở lên hoặc có công suất động cơ điện trên 11 kW, xe mô tô ba bánh thực hiện một trong các hành vi vi phạm sau đây: / a) Có giấy phép lái xe nhưng không phù hợp với loại xe đang điều khiển;

- [x] `article:48/clause:1/point:i` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / i) Khoản 1; điểm a khoản 4; khoản 5; khoản 6; khoản 7; khoản 8; khoản 9 Điều 18;

- ~~`article:48/clause:4`~~ bị loại: chi phí tạm giữ, câu hỏi không hỏi

**Nhận xét:** Giữ 2 nhãn: 6–8 triệu; có thể tạm giữ, không phải bắt buộc. Nên ghi GPLX hạng A1 cấp theo Luật 36 (không phải A1 cũ có phạm vi khác), hoặc ghi rõ GPLX chỉ cho phép điều khiển mô tô đến 125 cm³ như hiện tại.

---

### SC-035 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người đi xe máy vừa lái vừa mang vác một tấm kính lớn cồng kềnh. Người đó bị phạt bao nhiêu? Nếu vì thế mà gây tai nạn thì bị phạt và trừ điểm giấy phép lái xe ra sao?

- [x] `article:7/clause:3/point:e` — *hành vi + mức phạt* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 3. Phạt tiền từ 600.000 đồng đến 800.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / e) Người đang điều khiển xe hoặc chở người ngồi trên xe bám, kéo, đẩy xe khác, vật khác, dẫn dắt vật nuôi, mang vác vật cồng kềnh; chở người đứng trên yên, giá đèo hàng hoặc ngồi trên tay lái của xe;

- [x] `article:7/clause:10/point:b` — *mức phạt khi gây tai nạn* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 10. Phạt tiền từ 10.000.000 đồng đến 14.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / b) Vi phạm quy định tại một trong các điểm, khoản sau của Điều này mà gây tai nạn giao thông: điểm a, điểm d, điểm đ, điểm g, điểm h, điểm i, điểm k khoản 1; điểm c, điểm đ, điểm g khoản 2; điểm b, điểm e, điểm g, điểm h, điểm k khoản 3; điểm đ khoản 4; điểm c, điểm d khoản 6; điểm c, điểm d, điểm đ khoản 7; điểm a, điểm b, điểm h, điểm k khoản 9 Điều này.

- [x] `article:7/clause:13/point:d` — *trừ điểm khi gây tai nạn (qua khoản 10)* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / d) Thực hiện hành vi quy định tại điểm b khoản 8, khoản 10 Điều này bị trừ điểm giấy phép lái xe 10 điểm.

- ~~`article:41/clause:3/point:b`~~ bị loại: thẩm quyền
- ~~`article:41/clause:4/point:b`~~ bị loại: thẩm quyền

**Nhận xét:** Giữ 3 nhãn: 600–800 nghìn; nếu gây tai nạn 10–14 triệu, trừ 10 điểm. Nên ghi “xe mô tô” thay “xe máy” để bảo đảm có GPLX bị trừ điểm.

---

### SC-036 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế ô tô dừng xe giữa làn xe chạy trên một đoạn đường ngoài khu đô thị, dù bên cạnh có lề đường rộng. Người này bị phạt bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt không?

- [x] `article:6/clause:2/point:d` — *hành vi + mức phạt* (Điều 6. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô vi phạm quy tắc giao thông đường bộ)

  > 2. Phạt tiền từ 600.000 đồng đến 800.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / d) Dừng xe, đỗ xe trên phần đường xe chạy ở đoạn đường ngoài đô thị nơi có lề đường rộng; dừng xe, đỗ xe không sát mép đường phía bên phải theo chiều đi ở nơi đường có lề đường hẹp hoặc không có lề đường; dừng xe, đỗ xe ngược với chiều lưu thông của làn đường; dừng xe, đỗ xe trên dải phân cách cố định ở giữa hai phần đường xe chạy; đỗ xe trên dốc không chèn bánh;

- [x] `article:41/clause:4/point:a` — *thẩm quyền Trưởng Công an cấp xã* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / a) Điểm đ khoản 1; điểm d, điểm đ khoản 2; điểm b, điểm d, điểm đ, điểm e, điểm g khoản 3 Điều 6;

- ~~`article:6/clause:10/point:b`~~ bị loại: khoản gây tai nạn chỉ liệt kê điểm c khoản 2
- ~~`article:6/clause:1/point:a`~~ bị loại: câu loại trừ
- ~~`article:41/clause:3/point:a`~~ bị loại: thẩm quyền lực lượng khác

**Nhận xét:** Giữ 2 nhãn: 600–800 nghìn; có thẩm quyền trong phạm vi nhiệm vụ. Nên ghi dừng xe chủ động, không do sự cố hay tình huống bắt buộc.

---

### SC-037 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế (không phải chủ xe) lái xe tải có tổng trọng lượng vượt tải trọng cho phép của đường khoảng 15% mà không có giấy phép lưu hành. Tài xế bị phạt bao nhiêu, tại chỗ phải xử lý hàng hóa thế nào, và nếu làm hư hại cầu, đường thì sao?

- [x] `article:34/clause:2` — *hành vi + mức phạt* (Điều 34. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành đường bộ (kể cả xe ô tô chở hành khách))

  > 2. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với hành vi điều khiển xe mà tổng trọng lượng (khối lượng toàn bộ) của xe vượt quá tải trọng cho phép của đường bộ trên 10% đến 20%, trừ trường hợp có giấy phép lưu hành còn giá trị sử dụng.

- [x] `article:47/clause:5/point:e` — *buộc hạ tải tại chỗ* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / e) Thực hiện hành vi vi phạm quy định tại khoản 1; khoản 2; điểm a, điểm c, điểm d khoản 3; khoản 4; khoản 5 Điều 34 thì buộc hạ phần hàng quá tải, dỡ phần hàng quá khổ theo hướng dẫn của lực lượng chức năng tại nơi phát hiện vi phạm;

- [x] `article:34/clause:6` — *khôi phục khi hư hại cầu đường* (Điều 34. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành đường bộ (kể cả xe ô tô chở hành khách))

  > 6. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều này nếu gây hư hại cầu, đường còn bị áp dụng biện pháp khắc phục hậu quả buộc khôi phục lại tình trạng ban đầu đã bị thay đổi do vi phạm hành chính gây ra.

- ~~`article:32/clause:11/point:c`~~ bị loại: xử phạt chủ xe
- ~~`article:32/clause:19/point:e`~~ bị loại: áp dụng cho chủ xe
- ~~`article:47/clause:5/point:đ`~~ bị loại: áp dụng cho Điều 32

**Nhận xét:** Giữ 3 nhãn: 4–6 triệu; hạ phần hàng quá tải tại nơi phát hiện theo hướng dẫn; nếu hư hại cầu đường, khôi phục tình trạng ban đầu. Không nhầm tải trọng đường với tải trọng xe.

---

### SC-038 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một doanh nghiệp vận tải (tổ chức) đã từng bị xử phạt vì không truyền dữ liệu của thiết bị giám sát hành trình, nay lại tái phạm đúng hành vi đó. Doanh nghiệp bị phạt bao nhiêu và buộc phải làm gì?

- [x] `article:26/clause:11` — *mức phạt khi tái phạm* (Điều 26. Xử phạt các hành vi vi phạm quy định về trật tự, an toàn giao thông đường bộ trong vận tải đường bộ, dịch vụ hỗ trợ vận tải đường bộ)

  > 11. Phạt tiền từ 40.000.000 đồng đến 50.000.000 đồng đối với cá nhân, từ 80.000.000 đồng đến 100.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải tái phạm hành vi quy định tại điểm a, điểm h khoản 7 Điều này.

- [x] `article:26/clause:7/point:a` — *hành vi gốc* (Điều 26. Xử phạt các hành vi vi phạm quy định về trật tự, an toàn giao thông đường bộ trong vận tải đường bộ, dịch vụ hỗ trợ vận tải đường bộ)

  > 7. Phạt tiền từ 5.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 10.000.000 đồng đến 12.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải thực hiện một trong các hành vi vi phạm sau đây: / a) Không thực hiện việc cung cấp, cập nhật, truyền, lưu trữ, quản lý thông tin, dữ liệu từ thiết bị giám sát hành trình theo quy định;

- [x] `article:26/clause:13/point:d` — *biện pháp khắc phục* (Điều 26. Xử phạt các hành vi vi phạm quy định về trật tự, an toàn giao thông đường bộ trong vận tải đường bộ, dịch vụ hỗ trợ vận tải đường bộ)

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / d) Thực hiện hành vi quy định tại điểm a, điểm h khoản 7; khoản 11 Điều này buộc cung cấp, cập nhật, truyền dẫn, lưu trữ, quản lý thông tin, dữ liệu thu thập từ thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe lắp trên xe ô tô theo quy định;


**Nhận xét:** Giữ 3 nhãn: 80–100 triệu và buộc thực hiện nghĩa vụ dữ liệu. Cần xác định tái phạm theo nghĩa pháp lý (chưa hết thời hạn được coi là chưa bị xử lý VPHC), không chỉ từng bị phạt; không cộng mức phạt lần đầu.

---

### SC-039 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một trung tâm đào tạo lái xe tuyển và đào tạo số học viên vượt quá lưu lượng ghi trong giấy phép đào tạo. Trung tâm bị phạt bao nhiêu và có bị đình chỉ tuyển sinh không, trong bao lâu?

- [x] `article:39/clause:4/point:a` — *hành vi + mức phạt* (Điều 39. Xử phạt các hành vi vi phạm quy định về đào tạo, sát hạch lái xe)

  > 4. Phạt tiền từ 10.000.000 đồng đến 20.000.000 đồng đối với cơ sở đào tạo lái xe, trung tâm sát hạch lái xe thực hiện một trong các hành vi vi phạm sau đây: / a) Cơ sở đào tạo lái xe tổ chức tuyển sinh, đào tạo vượt quá lưu lượng quy định trong giấy phép đào tạo lái xe;

- [x] `article:39/clause:9/point:a` — *đình chỉ tuyển sinh* (Điều 39. Xử phạt các hành vi vi phạm quy định về đào tạo, sát hạch lái xe)

  > 9. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các hình thức xử phạt bổ sung sau đây: / a) Cơ sở đào tạo lái xe thực hiện hành vi quy định tại điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e khoản 3; điểm a, điểm b, điểm d, điểm đ, điểm e, điểm g khoản 4 Điều này bị đình chỉ tuyển sinh từ 01 tháng đến 03 tháng;

- ~~`article:39/clause:3/point:g`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn: 10–20 triệu; đình chỉ tuyển sinh 1–3 tháng. Ghi rõ cơ sở đào tạo, không phải trung tâm chỉ làm sát hạch.

---

### SC-040 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người dựng xe đạp dưới lòng đường gây cản trở các xe khác. Người đó bị phạt bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt không?

- [x] `article:9/clause:1/point:k` — *hành vi + mức phạt* (Điều 9. Xử phạt người điều khiển xe đạp, xe đạp máy, người điều khiển xe thô sơ khác vi phạm quy tắc giao thông đường bộ)

  > 1. Phạt tiền từ 100.000 đồng đến 200.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / k) Để xe ở lòng đường, vỉa hè trái phép; đỗ xe ở lòng đường gây cản trở giao thông, đỗ xe trên cầu gây cản trở giao thông;

- [x] `article:41/clause:4/point:d` — *thẩm quyền Trưởng Công an cấp xã* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / d) Điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g, điểm h, điểm i, điểm k, điểm l, điểm m, điểm n, điểm o khoản 1; khoản 2; điểm a, điểm b, điểm c khoản 3; điểm d, điểm đ khoản 4 Điều 9;

- ~~`article:41/clause:3/point:d`~~ bị loại: thẩm quyền lực lượng khác

**Nhận xét:** Giữ 2 nhãn: 100–200 nghìn; có thẩm quyền trong phạm vi nhiệm vụ.

---

### SC-041 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế ô tô tải đổ trộm đất đá, phế thải xây dựng ra đường phố. Tài xế bị phạt bao nhiêu, có bị trừ điểm giấy phép lái xe không, và tại chỗ buộc phải làm gì?

- [x] `article:17/clause:4` — *hành vi + mức phạt* (Điều 17. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, máy kéo và các loại xe tương tự xe ô tô vi phạm quy định về bảo vệ môi trường khi tham gia giao thông)

  > 4. Phạt tiền từ 10.000.000 đồng đến 15.000.000 đồng đối với người điều khiển xe thực hiện hành vi đổ trái phép rác, đất, cát, đá, vật liệu, chất phế thải ra đường phố.

- [x] `article:17/clause:5` — *trừ điểm* (Điều 17. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, máy kéo và các loại xe tương tự xe ô tô vi phạm quy định về bảo vệ môi trường khi tham gia giao thông)

  > 5. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện (khi điều khiển xe ô tô) thực hiện hành vi vi phạm quy định tại khoản 3, khoản 4 Điều này còn bị trừ điểm giấy phép lái xe 02 điểm.

- [x] `article:47/clause:5/point:b` — *buộc thu dọn* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / b) Thực hiện hành vi vi phạm quy định tại khoản 2, khoản 3, khoản 4 Điều 17 thì buộc thu dọn rác, chất phế thải, vật liệu, hàng hóa theo hướng dẫn của lực lượng chức năng tại nơi phát hiện vi phạm;


**Nhận xét:** Giữ 3 nhãn: 10–15 triệu, trừ 2 điểm, thu dọn theo hướng dẫn tại nơi phát hiện. Phân biệt đổ trái phép với lôi kéo bùn đất.

---

### SC-042 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người để trâu kéo xe đi trên đường mà không có ai điều khiển. Người này bị phạt bao nhiêu và Cảnh sát cơ động có thẩm quyền xử phạt hành vi này không?

- [x] `article:11/clause:1/point:e` — *hành vi + mức phạt* (Điều 11. Xử phạt người điều khiển, dẫn dắt vật nuôi, điều khiển xe vật nuôi kéo vi phạm quy tắc giao thông đường bộ)

  > 1. Phạt tiền từ 150.000 đồng đến 250.000 đồng đối với một trong các hành vi vi phạm sau đây: / e) Để vật nuôi kéo xe mà không có người điều khiển;

- [x] `article:41/clause:3/point:e` — *thẩm quyền Cảnh sát cơ động* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Cảnh sát trật tự, Cảnh sát phản ứng nhanh, Cảnh sát cơ động, Cảnh sát quản lý hành chính về trật tự xã hội trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / e) Khoản 1, khoản 2 Điều 11;

- ~~`article:41/clause:4/point:e`~~ bị loại: thẩm quyền Trưởng Công an xã, câu hỏi không hỏi

**Nhận xét:** Giữ 2 nhãn: 150–250 nghìn; CSCĐ có thẩm quyền theo phạm vi nhiệm vụ.

---

### SC-043 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người lái chiếc xe máy chuyên dùng do xưởng tự lắp ráp, cải tạo trái quy định ra đường. Người đó bị xử lý thế nào đối với chiếc xe, và xe có thể bị tạm giữ trước khi ra quyết định xử phạt không?

- [x] `article:16/clause:3` — *tịch thu phương tiện* (Điều 16. Xử phạt người điều khiển xe máy chuyên dùng (kể cả rơ moóc được kéo theo) vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 3. Tịch thu phương tiện đối với hành vi điều khiển xe máy chuyên dùng sản xuất, lắp ráp hoặc cải tạo trái quy định tham gia giao thông.

- [x] `article:48/clause:1/point:h` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / h) Điểm a, điểm đ khoản 1; điểm b, điểm c, điểm d, điểm đ khoản 2; khoản 3 Điều 16;

- ~~`article:48/clause:4`~~ bị loại: chi phí tạm giữ

**Nhận xét:** Giữ 2 nhãn: tịch thu xe, có thể tạm giữ trước quyết định. Không đồng nhất tạm giữ với tịch thu.

---

### SC-044 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cơ sở đăng kiểm giao việc của đăng kiểm viên cho người không đủ điều kiện. Cơ sở này bị phạt bao nhiêu và có bị tước giấy chứng nhận đủ điều kiện hoạt động không, trong bao lâu?

- [x] `article:40/clause:2/point:c` — *hành vi + mức phạt* (Điều 40. Xử phạt các hành vi vi phạm quy định về hoạt động đăng kiểm xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới)

  > 2. Phạt tiền từ 10.000.000 đồng đến 15.000.000 đồng đối với cơ sở đăng kiểm thực hiện một trong các hành vi vi phạm sau đây: / c) Phân công người không đủ điều kiện thực hiện nhiệm vụ của đăng kiểm viên, nhân viên nghiệp vụ;

- [x] `article:40/clause:6/point:b` — *tước giấy chứng nhận* (Điều 40. Xử phạt các hành vi vi phạm quy định về hoạt động đăng kiểm xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới)

  > 6. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng hình thức xử phạt bổ sung sau đây: / b) Thực hiện hành vi quy định tại điểm a, điểm b, điểm c, điểm d, điểm g khoản 2; khoản 4 Điều này bị tước quyền sử dụng giấy chứng nhận đủ điều kiện hoạt động kiểm định xe cơ giới từ 01 tháng đến 03 tháng.


**Nhận xét:** Giữ 2 nhãn: 10–15 triệu; tước giấy chứng nhận 1–3 tháng.

---

### SC-045 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một nhóm thanh niên đá bóng trên đường bộ. Mỗi người bị phạt bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt không?

- [x] `article:12/clause:2/point:b` — *hành vi + mức phạt* (Điều 12. Xử phạt, trừ điểm giấy phép lái xe các hành vi vi phạm khác về quy tắc giao thông đường bộ; sử dụng lòng đường, vỉa hè vào mục đích khác)

  > 2. Phạt tiền từ 200.000 đồng đến 250.000 đồng đối với cá nhân thực hiện một trong các hành vi vi phạm sau đây: / b) Đá bóng, đá cầu, chơi cầu lông hoặc các hoạt động thể thao khác trái phép trên đường bộ; sử dụng bàn trượt, pa-tanh, các thiết bị tương tự trên phần đường xe chạy;

- [x] `article:41/clause:4/point:g` — *thẩm quyền Trưởng Công an cấp xã* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / g) Khoản 1; khoản 2; khoản 3; khoản 5; điểm c, điểm d khoản 6 Điều 12;

- ~~`article:41/clause:3/point:g`~~ bị loại: thẩm quyền lực lượng khác

**Nhận xét:** Giữ 2 nhãn. Sửa câu hỏi thành nhóm người đủ 18 tuổi đá bóng trái phép trên đường bộ; 200–250 nghìn/người, có thẩm quyền. Nếu không xác định tuổi và tính trái phép thì mức phạt không chắc chắn.

---

### SC-046 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người đi chiếc xe máy do cơ sở không phép tự sản xuất, lắp ráp trái quy định. Chiếc xe bị xử lý thế nào, và cảnh sát có được tạm giữ xe trước khi ra quyết định xử phạt không?

- [x] `article:14/clause:4` — *tịch thu phương tiện* (Điều 14. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 4. Tịch thu phương tiện đối với hành vi điều khiển loại xe sản xuất, lắp ráp trái quy định tham gia giao thông.

- [x] `article:48/clause:1/point:g` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / g) Điểm a, điểm b khoản 2; điểm a khoản 3; khoản 4 Điều 14;

- ~~`article:48/clause:4`~~ bị loại: chi phí tạm giữ

**Nhận xét:** Giữ 2 nhãn: tịch thu xe, có thể tạm giữ. Nên ghi rõ điều khiển xe tham gia giao thông đường bộ.

---

### SC-047 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế được bệnh viện thuê (không phải chủ xe) lái xe cứu thương mà thiết bị giám sát hành trình trên xe không hoạt động. Tài xế bị phạt bao nhiêu và có bị trừ điểm giấy phép lái xe không?

- [x] `article:30/clause:2` — *hành vi + mức phạt* (Điều 30. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe cứu thương)

  > 2. Phạt tiền từ 3.000.000 đồng đến 5.000.000 đồng đối với hành vi vi phạm điều khiển xe ô tô cứu thương không lắp thiết bị giám sát hành trình hoặc có lắp thiết bị giám sát hành trình nhưng không có tác dụng trong quá trình xe tham gia giao thông theo quy định hoặc làm sai lệch dữ liệu của thiết bị giám sát hành trình lắp trên xe ô tô.

- [x] `article:30/clause:3` — *trừ điểm* (Điều 30. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe cứu thương)

  > 3. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi quy định tại khoản 2 Điều này bị trừ điểm giấy phép lái xe 02 điểm.

- ~~`article:47/clause:3/point:h`~~ bị loại: chỉ áp dụng khi chủ xe trực tiếp lái

**Nhận xét:** Giữ 2 nhãn: 3–5 triệu, trừ 2 điểm. Đã xác định không phải chủ xe.

---

### SC-048 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế (làm thuê) lái xe ô tô kinh doanh vận tải đưa đón học sinh nhưng xe không gắn biển báo dấu hiệu nhận biết xe chở học sinh. Tài xế bị phạt bao nhiêu và bị trừ mấy điểm giấy phép lái xe?

- [x] `article:27/clause:3/point:d` — *hành vi + mức phạt* (Điều 27. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh, xe ô tô kinh doanh vận tải kết hợp với hoạt động đưa đón trẻ em mầm non, học sinh)

  > 3. Phạt tiền từ 3.000.000 đồng đến 5.000.000 đồng đối với người điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh, xe ô tô kinh doanh vận tải kết hợp với hoạt động đưa đón trẻ em mầm non, học sinh thực hiện một trong các hành vi vi phạm sau đây: / d) Điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh, xe ô tô kinh doanh vận tải kết hợp với hoạt động đưa đón trẻ em mầm non, học sinh không có biển báo dấu hiệu nhận biết là xe chở trẻ em mầm non, học sinh theo quy định.

- [x] `article:27/clause:4` — *trừ điểm* (Điều 27. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô kinh doanh vận tải chở trẻ em mầm non, học sinh, xe ô tô kinh doanh vận tải kết hợp với hoạt động đưa đón trẻ em mầm non, học sinh)

  > 4. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi quy định tại khoản 2, khoản 3 Điều này bị trừ điểm giấy phép lái xe 02 điểm.

- ~~`article:47/clause:3/point:n`~~ bị loại: chỉ áp dụng khi cá nhân kinh doanh vận tải trực tiếp lái

**Nhận xét:** Giữ 2 nhãn: 3–5 triệu, trừ 2 điểm. Nên ghi rõ tài xế không phải cá nhân kinh doanh vận tải trực tiếp điều khiển.

---

### SC-049 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế lái ô tô đã tháo bộ phận giảm thanh, xe xả khói và gây ồn vượt quy chuẩn môi trường. Tài xế bị phạt bao nhiêu và buộc phải khắc phục thế nào?

- [x] `article:13/clause:2/point:c` — *hành vi + mức phạt* (Điều 13. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tư xe ô tô vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 2. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với một trong các hành vi vi phạm sau đây: / c) Điều khiển xe không có bộ phận giảm thanh, giảm khói hoặc có nhưng không có tác dụng, không bảo đảm quy chuẩn môi trường về khí thải, tiếng ồn.

- [x] `article:13/clause:11/point:a` — *buộc lắp, khôi phục thiết bị* (Điều 13. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tư xe ô tô vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 11. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / a) Thực hiện hành vi quy định tại khoản 1; khoản 2; điểm b, điểm c khoản 3; điểm b khoản 4; điểm b, điểm d khoản 5; điểm b khoản 8 Điều này buộc lắp đầy đủ thiết bị hoặc thay thế thiết bị đủ tiêu chuẩn, quy chuẩn an toàn kỹ thuật hoặc khôi phục lại tính năng kỹ thuật của thiết bị theo quy định; buộc thực hiện đúng quy định về biển số hoặc khôi phục lại tình trạng ban đầu đã bị thay đổi do vi phạm hành chính gây ra;


**Nhận xét:** Giữ 2 nhãn: 400–600 nghìn; lắp/thay thế/khôi phục thiết bị đúng quy định. Không liệt kê các biện pháp về biển số không liên quan. Nên ghi tài xế không phải chủ xe nếu muốn loại trừ tình huống trùng đối tượng.

---

### SC-050 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người đi bộ trèo qua dải phân cách để sang đường. Người đó bị phạt bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt không?

- [x] `article:10/clause:1/point:a` — *hành vi + mức phạt* (Điều 10. Xử phạt người đi bộ vi phạm quy tắc giao thông đường bộ)

  > 1. Phạt tiền từ 150.000 đồng đến 250.000 đồng đối với người đi bộ thực hiện một trong các hành vi vi phạm sau đây: / a) Không đi đúng phần đường quy định; vượt qua dải phân cách; đi qua đường không đúng nơi quy định; đi qua đường không có tín hiệu bằng tay theo quy định;

- [x] `article:41/clause:4/point:đ` — *thẩm quyền Trưởng Công an cấp xã* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / đ) Khoản 1; điểm b, điểm c khoản 2 Điều 10;

- ~~`article:41/clause:3/point:đ`~~ bị loại: thẩm quyền lực lượng khác

**Nhận xét:** Giữ 2 nhãn: 150–250 nghìn; có thẩm quyền trong phạm vi nhiệm vụ.

---

### SC-051 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một ô tô biển số nước ngoài vào Việt Nam theo diện tạm nhập nhưng tiếp tục lưu hành quá thời hạn cho phép. Người điều khiển bị phạt bao nhiêu và phải chịu biện pháp khắc phục hậu quả nào?

- [x] `article:37/clause:6` — *hành vi + mức phạt* (Điều 37. Xử phạt người điều khiển phương tiện giao thông cơ giới đường bộ gắn biển số nước ngoài)

  > 6. Phạt tiền từ 30.000.000 đồng đến 35.000.000 đồng đối với hành vi lưu hành phương tiện trên lãnh thổ Việt Nam quá thời hạn quy định.

- [x] `article:37/clause:7` — *buộc tái xuất* (Điều 37. Xử phạt người điều khiển phương tiện giao thông cơ giới đường bộ gắn biển số nước ngoài)

  > 7. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm quy định tại khoản 2; điểm b, điểm c khoản 3; điểm a khoản 4; khoản 6 Điều này còn bị áp dụng biện pháp khắc phục hậu quả buộc tái xuất phương tiện khỏi Việt Nam.

- ~~`article:37/clause:3/point:c`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn: 30–35 triệu và buộc tái xuất. Ghi rõ quá thời hạn lưu hành tại Việt Nam.

---

### SC-052 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người tham gia đua mô tô trái phép trên đường giao thông. Chiếc xe bị xử lý thế nào, người này có bị tước giấy phép lái xe không, và xe có bị tạm giữ ngay không?

- [x] `article:35/clause:3/point:b` — *tịch thu phương tiện* (Điều 35. Xử phạt, trừ điểm giấy phép lái xe đối với người đua xe trái phép, tổ chức đua xe, xúi giục, cổ vũ đua xe trái phép)

  > 3. Tịch thu phương tiện đối với người điều khiển phương tiện thực hiện một trong các hành vi vi phạm sau đây: / b) Đua xe ô tô, mô tô trái phép trên đường giao thông.

- [x] `article:35/clause:4` — *tước giấy phép lái xe* (Điều 35. Xử phạt, trừ điểm giấy phép lái xe đối với người đua xe trái phép, tổ chức đua xe, xúi giục, cổ vũ đua xe trái phép)

  > 4. Ngoài việc bị tịch thu phương tiện, người điều khiển phương tiện thực hiện hành vi quy định tại điểm b khoản 3 Điều này bị áp dụng hình thức xử phạt bổ sung tước quyền sử dụng giấy phép lái xe từ 22 tháng đến 24 tháng.

- [x] `article:48/clause:1/point:n` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / n) Khoản 3 Điều 35;

- ~~`article:48/clause:4`~~ bị loại: chi phí tạm giữ

**Nhận xét:** Giữ 3 nhãn: tịch thu, tước GPLX 22–24 tháng, có thể tạm giữ. Sửa thành “người trực tiếp điều khiển mô tô đua trái phép, hành vi chỉ bị xử lý hành chính”; không khẳng định bắt buộc tạm giữ ngay hoặc bỏ qua khả năng truy cứu hình sự.

---

### SC-053 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế (không phải chủ xe) chở hàng siêu trọng có giấy phép lưu hành còn hạn nhưng đi sai tuyến đường ghi trong giấy phép. Tài xế bị phạt bao nhiêu, bị trừ mấy điểm, và nếu làm hư hại cầu, đường thì sao?

- [x] `article:22/clause:3/point:c` — *hành vi + mức phạt* (Điều 22. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển hàng siêu trường, siêu trọng)

  > 3. Phạt tiền từ 13.000.000 đồng đến 15.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / c) Chở hàng siêu trường, siêu trọng có giấy phép lưu hành còn giá trị sử dụng nhưng đi không đúng tuyến đường quy định trong giấy phép lưu hành;

- [x] `article:22/clause:6/point:b` — *trừ điểm* (Điều 22. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển hàng siêu trường, siêu trọng)

  > 6. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / b) Thực hiện hành vi quy định tại khoản 2, khoản 3 Điều này bị trừ điểm giấy phép lái xe 04 điểm.

- [x] `article:22/clause:4` — *khôi phục khi hư hại cầu đường* (Điều 22. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển hàng siêu trường, siêu trọng)

  > 4. Ngoài việc bị áp dụng hình thức xử phạt, người thực hiện hành vi vi phạm quy định tại khoản 1, khoản 2, khoản 3 Điều này nếu gây hư hại cầu, đường còn bị áp dụng biện pháp khắc phục hậu quả buộc khôi phục lại tình trạng ban đầu đã bị thay đổi do hành vi vi phạm hành chính gây ra.

- ~~`article:22/clause:1/point:b`~~ bị loại: câu loại trừ
- ~~`article:21/clause:6/point:đ`~~ bị loại: câu loại trừ
- ~~`article:32/clause:14/point:c`~~ bị loại: xử phạt chủ xe

**Nhận xét:** Giữ 3 nhãn: 13–15 triệu, trừ 4 điểm, khôi phục nếu gây hư hại cầu đường.

---

### SC-054 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế xe điện bốn bánh chở khách du lịch chở nhiều người hơn số chỗ cho phép. Tài xế bị phạt bao nhiêu và Cảnh sát trật tự có thẩm quyền xử phạt không?

- [x] `article:28/clause:1` — *hành vi + mức phạt* (Điều 28. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ)

  > 1. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với hành vi chở quá số người quy định được phép chở của phương tiện.

- [x] `article:41/clause:3/point:m` — *thẩm quyền Cảnh sát trật tự* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Cảnh sát trật tự, Cảnh sát phản ứng nhanh, Cảnh sát cơ động, Cảnh sát quản lý hành chính về trật tự xã hội trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / m) Khoản 1, khoản 3 Điều 28;


**Nhận xét:** Giữ 2 nhãn có điều kiện. Không phải mọi xe điện bốn bánh du lịch đều mặc nhiên thuộc nhóm này. Luật 36, 34/1/d yêu cầu xe được thiết kế sản xuất để hoạt động trên đường bộ, có kết cấu chở người, vận tốc thiết kế ≤30 km/h, tối đa 15 khách không kể lái xe. Sửa câu hỏi ghi rõ xe thuộc loại xe chở người bốn bánh có gắn động cơ theo Luật 36; khi đó 1–2 triệu, Cảnh sát trật tự có thẩm quyền trong phạm vi nhiệm vụ. Nếu giữ cách gọi hiện tại, cần làm rõ thông số và thêm nhãn liên văn bản 34/1/d. Không cần thêm nhãn nếu đã xác định loại xe ngay trong câu hỏi.

---

### SC-055 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế (không phải chủ xe) lái xe tải chở hàng vượt khoảng 70% khối lượng hàng cho phép ghi trong giấy chứng nhận kiểm định. Tài xế bị phạt bao nhiêu, bị trừ mấy điểm và tại chỗ phải làm gì với số hàng?

- [x] `article:21/clause:6/point:a` — *hành vi + mức phạt* (Điều 21. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô tải, máy kéo (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo) và các loại xe tương tự xe ô tô vận chuyển hàng hóa vi phạm quy định về bảo đảm trật tự, an toàn giao thông đường bộ với xe ô tô vận chuyển hàng hóa)

  > 6. Phạt tiền từ 5.000.000 đồng đến 7.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển xe (kể cả rơ moóc và sơ mi rơ moóc) chở hàng vượt trọng tải (khối lượng hàng chuyên chở) cho phép tham gia giao thông được ghi trong giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường của xe trên 50% đến 100%;

- [x] `article:21/clause:13/point:b` — *trừ điểm* (Điều 21. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô tải, máy kéo (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo) và các loại xe tương tự xe ô tô vận chuyển hàng hóa vi phạm quy định về bảo đảm trật tự, an toàn giao thông đường bộ với xe ô tô vận chuyển hàng hóa)

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / b) Thực hiện hành vi quy định tại điểm a, điểm b khoản 6; điểm c, điểm d, điểm đ khoản 8; khoản 10 Điều này bị trừ điểm giấy phép lái xe 04 điểm;

- [x] `article:47/clause:5/point:c` — *buộc hạ tải* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / c) Thực hiện hành vi vi phạm quy định tại điểm a, điểm b, điểm d khoản 2; điểm a, điểm d khoản 5; điểm a, điểm b khoản 6; khoản 7; điểm a, điểm b khoản 8 Điều 21 thì buộc hạ phần hàng quá tải, dỡ phần hàng vượt quá kích thước quy định theo hướng dẫn của lực lượng chức năng tại nơi phát hiện vi phạm;

- ~~`article:32/clause:13/point:a`~~ bị loại: xử phạt chủ xe

**Nhận xét:** Giữ 3 nhãn: 5–7 triệu, trừ 4 điểm, hạ hàng quá tải tại chỗ. Nên dùng con số 70% thay “khoảng”.

---

### SC-056 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế ô tô chở thịt tươi sống không tuân thủ yêu cầu về vệ sinh, phòng dịch khi vận chuyển. Tài xế bị phạt bao nhiêu và có bị trừ điểm giấy phép lái xe không?

- [x] `article:24/clause:2` — *hành vi + mức phạt* (Điều 24. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển động vật sống, thực phẩm tươi sống)

  > 2. Phạt tiền từ 3.000.000 đồng đến 5.000.000 đồng đối với hành vi vi phạm vận chuyển thực phẩm tươi sống không chấp hành quy định về an toàn thực phẩm, vệ sinh dịch tễ, phòng dịch và bảo đảm vệ sinh môi trường theo quy định.

- [x] `article:24/clause:3` — *trừ điểm* (Điều 24. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển động vật sống, thực phẩm tươi sống)

  > 3. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm quy định tại khoản 2 Điều này còn bị trừ điểm giấy phép lái xe 02 điểm.


**Nhận xét:** Giữ 2 nhãn: 3–5 triệu, trừ 2 điểm.

---

### SC-057 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người lái máy lu (xe máy chuyên dùng) trên đường mà không có bằng hay chứng chỉ điều khiển xe máy chuyên dùng. Người này bị phạt bao nhiêu và có thể bị tạm giữ phương tiện không?

- [x] `article:19/clause:2` — *hành vi + mức phạt* (Điều 19. Xử phạt các hành vi vi phạm quy định về điều kiện của người điều khiển xe máy chuyên dùng)

  > 2. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với người điều khiển xe máy chuyên dùng không có bằng (hoặc chứng chỉ) điều khiển xe máy chuyên dùng, không có giấy phép lái xe (hoặc sử dụng giấy phép lái xe đã bị trừ hết điểm, giấy phép lái xe không do cơ quan có thẩm quyền cấp, giấy phép lái xe bị tẩy xóa, giấy phép lái xe không còn hiệu lực) hoặc không có chứng chỉ bồi dưỡng kiến thức pháp luật về giao thông đường bộ.

- [x] `article:48/clause:1/point:k` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / k) Khoản 2 Điều 19;

- ~~`article:48/clause:4`~~ bị loại: chi phí tạm giữ

**Nhận xét:** Giữ 2 nhãn: 4–6 triệu, có thể tạm giữ phương tiện.

---

### SC-058 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế ô tô lạng lách, đánh võng trên đường. Người này bị phạt bao nhiêu, có bị tước bằng lái không, xe có bị tạm giữ không, và nếu tái phạm thì sao?

- [x] `article:6/clause:12` — *hành vi + mức phạt* (Điều 6. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô vi phạm quy tắc giao thông đường bộ)

  > 12. Phạt tiền từ 40.000.000 đồng đến 50.000.000 đồng đối với người điều khiển xe thực hiện hành vi điều khiển xe lạng lách, đánh võng trên đường bộ; chạy quá tốc độ đuổi nhau trên đường bộ; dùng chân điều khiển vô lăng xe khi xe đang chạy trên đường bộ.

- [x] `article:6/clause:15/point:b` — *tước giấy phép lái xe* (Điều 6. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô vi phạm quy tắc giao thông đường bộ)

  > 15. Ngoài việc bị phạt tiền, người điều khiển xe thực hiện hành vi vi phạm còn bị áp dụng các hình thức xử phạt bổ sung sau đây: / b) Thực hiện hành vi quy định tại khoản 12 Điều này bị tước quyền sử dụng giấy phép lái xe từ 10 tháng đến 12 tháng;

- [x] `article:48/clause:1/point:a` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / a) Điểm g khoản 5; điểm c khoản 6; điểm b khoản 7; điểm a khoản 9; điểm a, điểm b, điểm c, điểm d khoản 11; khoản 12; khoản 14 Điều 6;

- [x] `article:6/clause:14` — *tái phạm: tịch thu phương tiện* (Điều 6. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô vi phạm quy tắc giao thông đường bộ)

  > 14. Tịch thu phương tiện đối với người điều khiển xe tái phạm hành vi điều khiển xe lạng lách, đánh võng quy định tại khoản 12 Điều này.

- ~~`article:6/clause:13`~~ bị loại: chỉ khi gây tai nạn, câu hỏi không hỏi
- ~~`article:41/clause:3/point:a`~~ bị loại: thẩm quyền

**Nhận xét:** Giữ cả 4 nhãn; không thêm 6/13 vì không hỏi gây tai nạn. Phạt 40–50 triệu, tước 10–12 tháng, có thể tạm giữ; tái phạm lạng lách, đánh võng thì tịch thu phương tiện. Nên nói rõ trường hợp thông thường không gây tai nạn và tái phạm theo nghĩa pháp lý; không suy diễn rằng mọi lần tái phạm đều cộng tất cả chế tài nêu trên. Nếu mở rộng hỏi gây tai nạn, phải rà soát thêm 6/13 và chế tài liên quan.

---

### SC-059 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Chánh Thanh tra Sở Giao thông vận tải được quyền áp dụng biện pháp buộc khôi phục lại tình trạng ban đầu bị thay đổi do vi phạm giao thông gây ra không?

- [x] `article:44/clause:2/point:đ` — *nguồn: quyền áp dụng biện pháp* (Điều 44. Thẩm quyền xử phạt của Thanh tra chuyên ngành)

  > 2. Chánh Thanh tra Sở Giao thông vận tải có quyền: / đ) Áp dụng các biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 của Nghị định này.

- [x] `article:3/clause:3/point:a` — *đích: biện pháp khôi phục* (Điều 3. Hình thức xử phạt vi phạm hành chính, biện pháp khắc phục hậu quả; thu hồi giấy phép, chứng chỉ hành nghề)

  > 3. Các biện pháp khắc phục hậu quả vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ bao gồm: / a) Buộc khôi phục lại tình trạng ban đầu đã bị thay đổi do vi phạm hành chính gây ra, trừ các biện pháp khắc phục hậu quả quy định tại điểm e, điểm n, điểm p khoản này;


**Nhận xét:** Giữ 2 nhãn theo bản gốc: có thẩm quyền đối với biện pháp tại 3/3/a, trong phạm vi thẩm quyền; lưu ý các ngoại lệ e, n, p. Chức danh lịch sử, không hỏi như pháp luật hiện hành.

---

### SC-060 · loại F · luat_35_2024_qh15_v1

**Câu hỏi:** Khi đấu nối một tuyến đường khác vào đường cao tốc thì vị trí đấu nối phải đáp ứng những yêu cầu gì?

- [x] `article:30/clause:3/point:b` — *nguồn* (Điều 30. Kết nối giao thông đường bộ)

  > 3. Việc kết nối đường nhánh vào đường chính và giữa các tuyến đường với nhau, được thực hiện tại vị trí đấu nối và phải bảo đảm các yêu cầu sau đây: / b) Trường hợp đấu nối đường khác với đường cao tốc, ngoài việc thực hiện quy định tại điểm a và điểm c khoản này, khoảng cách giữa các vị trí đấu nối phải tuân thủ quy chuẩn, tiêu chuẩn kỹ thuật về thiết kế đường cao tốc;

- [x] `article:30/clause:3/point:a` — *đích* (Điều 30. Kết nối giao thông đường bộ)

  > 3. Việc kết nối đường nhánh vào đường chính và giữa các tuyến đường với nhau, được thực hiện tại vị trí đấu nối và phải bảo đảm các yêu cầu sau đây: /  a) Vị trí đấu nối được thiết kế, xây dựng tuân thủ quy chuẩn, tiêu chuẩn kỹ thuật; phù hợp với cấp đường và bảo đảm an toàn giao thông, năng lực thông hành của tuyến đường;

- [x] `article:30/clause:3/point:c` — *đích* (Điều 30. Kết nối giao thông đường bộ)

  > 3. Việc kết nối đường nhánh vào đường chính và giữa các tuyến đường với nhau, được thực hiện tại vị trí đấu nối và phải bảo đảm các yêu cầu sau đây: / c) Việc kết nối giao thông đường bộ thực hiện theo quy định của Chính phủ.


**Nhận xét:** Giữ 3 nhãn. Yêu cầu vị trí, khoảng cách đấu nối và quy định của Chính phủ; không cần truy tiếp văn bản dưới luật nếu chỉ hỏi theo Luật 35.

---

### SC-061 · loại F · nghi_dinh_151_2024_nd_cp

**Câu hỏi:** Thông tin về sức khỏe của tài xế và người lái xe máy chuyên dùng (nơi khám, thời gian và kết quả khám) trong cơ sở dữ liệu trật tự an toàn giao thông được thu thập từ những nguồn nào?

- [x] `article:12/clause:9` — *nguồn* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 9. Thông tin quy định tại khoản 13 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu quy định tại điểm a, điểm đ khoản 1 Điều này; / b) Cơ sở dữ liệu về sức khỏe của người lái xe, người điều khiển xe máy chuyên dùng do Bộ Y tế xây dựng, quản lý.

- [x] `article:12/clause:1/point:a` — *đích* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu quốc gia về dân cư; 

- [x] `article:12/clause:1/point:đ` — *đích* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / đ) Cơ sở dữ liệu khác có liên quan đến trật tự, an toàn giao thông đường bộ.

- [x] `article:11/clause:13` — *nhóm thông tin được thu thập* (Điều 11. Thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 13. Thông tin về sức khỏe của người lái xe, người điều khiển xe máy chuyên dùng: họ, tên; số định danh cá nhân; ngày, tháng, năm sinh; hành nghề lái xe ô tô hoặc không hành nghề lái xe ô tô; nơi làm việc (đối với người hành nghề lái xe ô tô); nơi khám sức khỏe; thời gian khám sức khỏe; kết quả khám lâm sàng; kết quả khám cận lâm sàng; kết luận về sức khỏe của người lái xe, người điều khiển xe máy chuyên dùng.


**Nhận xét:** Giữ 4 nhãn. 11/13 xác định nhóm thông tin, 12/9 dẫn đến 12/1/a, đ và nguồn sức khỏe do Bộ Y tế quản lý. Phù hợp F.

---

### SC-062 · loại F · luat_36_2024_qh15_v1

**Câu hỏi:** Xe cơ giới chạy thử nghiệm để nghiên cứu phát triển muốn ra đường thì được cấp đăng ký, biển số tạm thời khi nào, và ai quy định yêu cầu kỹ thuật cho loại xe này?

- [x] `article:39/clause:5/point:c` — *nguồn* (Điều 39. Cấp, thu hồi chứng nhận đăng ký xe và biển số xe cơ giới, xe máy chuyên dùng tham gia giao thông đường bộ)

  > 5. Xe cơ giới, xe máy chuyên dùng được cấp biển số xe và đăng ký tạm thời trong các trường hợp sau đây: / c) Xe chạy thử nghiệm thuộc đối tượng nghiên cứu phát triển có nhu cầu tham gia giao thông đường bộ đáp ứng quy định tại điểm h khoản 5 Điều 42 của Luật này.

- [x] `article:42/clause:5/point:h` — *đích* (Điều 42. Bảo đảm an toàn kỹ thuật và bảo vệ môi trường của xe cơ giới, xe máy chuyên dùng tham gia giao thông đường bộ)

  > 5. Bộ trưởng Bộ Giao thông vận tải quy định nội dung sau đây: / h) Yêu cầu kỹ thuật đối với xe cơ giới, xe máy chuyên dùng thuộc đối tượng nghiên cứu phát triển có nhu cầu tham gia giao thông đường bộ.


**Nhận xét:** Giữ 2 nhãn. Xe nghiên cứu phát triển có nhu cầu lưu hành và đáp ứng yêu cầu kỹ thuật; theo v1 Bộ trưởng Bộ GTVT quy định. Ghi rõ phiên bản lịch sử.

---

### SC-063 · loại F · luat_36_2024_qh15_v1

**Câu hỏi:** Tôi đã bán xe ô tô cho người khác nhưng chưa làm thủ tục thu hồi giấy đăng ký và biển số. Tôi có còn phải chịu trách nhiệm của chủ xe không?

- [x] `article:43/clause:2/point:c` — *nguồn* (Điều 43. Trách nhiệm của cơ sở đăng kiểm, chủ xe cơ giới, xe máy chuyên dùng và người điều khiển xe cơ giới, xe máy chuyên dùng)

  > 2. Trách nhiệm của chủ xe cơ giới, xe máy chuyên dùng và người điều khiển xe cơ giới, xe máy chuyên dùng được quy định như sau: / c) Tổ chức, cá nhân đứng tên trong giấy chứng nhận đăng ký xe tiếp tục chịu trách nhiệm của chủ xe khi chưa thực hiện thu hồi chứng nhận đăng ký xe, biển số xe đối với trường hợp phải thu hồi theo quy định tại khoản 6 Điều 39 của Luật này;

- [x] `article:39/clause:6/point:a` — *đích: trường hợp chuyển quyền sở hữu* (Điều 39. Cấp, thu hồi chứng nhận đăng ký xe và biển số xe cơ giới, xe máy chuyên dùng tham gia giao thông đường bộ)

  > 6. Các trường hợp thu hồi chứng nhận đăng ký xe, biển số xe cơ giới, xe máy chuyên dùng bao gồm: / a) Chuyển quyền sở hữu xe; trường hợp chuyển nhượng, trao đổi, tặng cho, để thừa kế xe gắn với biển số xe trúng đấu giá thì chỉ thu hồi chứng nhận đăng ký xe;


**Nhận xét:** Giữ 2 nhãn. Người đứng tên đăng ký vẫn chịu trách nhiệm của chủ xe cho đến khi thu hồi theo quy định; không suy diễn chịu mọi trách nhiệm của người lái. Nên xác định người hỏi đứng tên đăng ký.

---

### SC-064 · loại F · nghi_dinh_94_2026_nd_cp

**Câu hỏi:** Trung tâm sát hạch lái xe bị mất giấy phép sát hạch thì phải gửi văn bản đề nghị cấp lại đến cơ quan nào?

- [x] `article:29/clause:2/point:a` — *nguồn* (Điều 29. Thủ tục cấp lại giấy phép sát hạch)

  > 2. Giấy phép sát hạch được cấp lại khi bị hỏng, mất, thay đổi tên của trung tâm sát hạch lái xe ngoài các nội dung quy định tại khoản 1 Điều này. / a) Trung tâm sát hạch lái xe có văn bản đề nghị cấp lại giấy phép sát hạch theo mẫu quy định tại Mẫu số 02 Phụ lục XV kèm theo Nghị định này và nêu rõ lý do hỏng hoặc mất hoặc nội dung thay đổi, gửi đến cơ quan có thẩm quyền quy định tại khoản 1 Điều 26 Nghị định này bằng một trong các hình thức: qua dịch vụ bưu chính, cổng dịch vụ công quốc gia;

- [x] `article:26/clause:1` — *đích: cơ quan có thẩm quyền* (Điều 26. Giấy phép sát hạch, thẩm quyền cấp, cấp lại và thu hồi giấy phép sát hạch)

  > 1. Phòng Cảnh sát giao thông cấp, cấp lại giấy phép sát hạch cho trung tâm sát hạch lái xe trên địa bàn nếu đáp ứng đủ điều kiện quy định tại Điều 23, Điều 24, Điều 25 của Nghị định này và có thẩm quyền thu hồi giấy phép sát hạch của trung tâm sát hạch lái xe trên địa bàn theo quy định tại Điều 30 của Nghị định này;  / Trường hợp trung tâm sát hạch lái xe chưa cung cấp dịch vụ để sát hạch các hạng giấy phép lái xe quy định tại khoản 4 Điều 3 của Nghị định này, thì được cấp giấy phép sát hạch để sát hạch đối với các hạng giấy phép lái xe đáp ứng đủ điều kiện; trung tâm sát hạch lái xe loại 1 phải cung cấp dịch vụ để sát hạch tối thiểu các hạng giấy phép lái xe A1, A, B, C1, C, D2, D.


**Nhận xét:** Giữ 2 nhãn: gửi Phòng CSGT trên địa bàn. Không cần phụ lục mẫu vì không hỏi biểu mẫu.

---

### SC-065 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cá nhân là chủ xe cứu thương tự mình lái chiếc xe chưa gắn thiết bị ghi nhận hình ảnh người lái. Người này bị xử phạt theo mức dành cho người lái hay cho chủ xe, và mức phạt là bao nhiêu?

- [x] `article:47/clause:3/point:h` — *nguồn: nguyên tắc chủ xe trực tiếp lái* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Đối với những hành vi vi phạm mà cùng được quy định tại các điều khác nhau của Chương II của Nghị định này, trong trường hợp đối tượng vi phạm trùng nhau thì xử phạt như sau: / h) Các hành vi vi phạm quy định về lắp, sử dụng thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe trên xe ô tô quy định tại Điều 29 (khoản 1, khoản 3), Điều 30 (khoản 1, khoản 2) và các hành vi vi phạm tương ứng quy định tại Điều 32 (điểm m, điểm n khoản 7), trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện thì bị xử phạt theo quy định tại các điểm, khoản tương ứng của Điều 32 của Nghị định này;

- [x] `article:30/clause:1` — *đích: hành vi của người lái* (Điều 30. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe cứu thương)

  > 1. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với hành vi vi phạm điều khiển xe ô tô cứu thương không lắp thiết bị ghi nhận hình ảnh người lái xe hoặc có lắp thiết bị ghi nhận hình ảnh người lái xe nhưng không có tác dụng trong quá trình xe tham gia giao thông theo quy định hoặc làm sai lệch dữ liệu của thiết bị ghi nhận hình ảnh người lái xe lắp trên xe ô tô.

- [x] `article:32/clause:7/point:n` — *hành vi tương ứng của chủ xe, mức phạt áp dụng* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 7. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức là chủ xe ô tô (kể cả rơ moóc và sơ mi rơ moóc), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / n) Đưa xe cứu hộ giao thông đường bộ, xe cứu thương không lắp thiết bị ghi nhận hình ảnh người lái xe theo quy định hoặc có lắp thiết bị ghi nhận hình ảnh người lái xe nhưng không ghi, không lưu trữ được dữ liệu trên xe trong quá trình xe tham gia giao thông theo quy định hoặc làm sai lệch dữ liệu của thiết bị ghi nhận hình ảnh người lái xe lắp trên xe ô tô tham gia giao thông;


**Nhận xét:** Giữ 3 nhãn như SC-017: xử phạt theo chủ xe 4–6 triệu, 30/1 là căn cứ đối chiếu không cộng mức phạt người lái. Không thêm hệ quả không được hỏi.

---

### SC-066 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Cảnh sát cơ động có thẩm quyền xử phạt người đi xe máy vượt đèn đỏ không, và mức phạt cho hành vi này là bao nhiêu?

- [x] `article:41/clause:3/point:b` — *nguồn: thẩm quyền* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Cảnh sát trật tự, Cảnh sát phản ứng nhanh, Cảnh sát cơ động, Cảnh sát quản lý hành chính về trật tự xã hội trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / b) Điểm e, điểm g, điểm i, điểm k khoản 1; điểm a, điểm c, điểm d, điểm e, điểm g, điểm h, điểm i, điểm k khoản 2; điểm b, điểm c, điểm d, điểm e, điểm g, điểm k khoản 3; điểm b, điểm d, điểm đ khoản 4; điểm b, điểm c khoản 5; điểm a, điểm b, điểm c khoản 6; điểm a, điểm c, điểm d khoản 7; điểm b khoản 8; điểm a, điểm b, điểm d, điểm đ, điểm e, điểm g, điểm h, điểm i, điểm k khoản 9; khoản 11 Điều 7;

- [x] `article:7/clause:7/point:c` — *đích: hành vi + mức phạt* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 7. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / c) Không chấp hành hiệu lệnh của đèn tín hiệu giao thông;


**Nhận xét:** Giữ 2 nhãn: CSCĐ có thẩm quyền theo phạm vi nhiệm vụ, mức phạt 4–6 triệu. Phân biệt thẩm quyền theo loại hành vi với giới hạn phạt tiền của từng chức danh; nếu hỏi một chiến sĩ cụ thể có được ra quyết định mức này không, cần thêm Điều 43. Không hỏi trừ điểm nên không thêm.

---

### SC-067 · loại F · luat_36_2024_qh15_v1

**Câu hỏi:** Khi xe quá tải trọng được cho phép lưu hành mà gây hư hỏng cầu, đường thì những ai phải bồi thường, và ai chịu chi phí gia cường công trình trước đó?

- [x] `article:52/clause:4/point:d` — *nguồn* (Điều 52. Bảo đảm trật tự, an toàn giao thông đường bộ đối với xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ)

  > 4. Việc bảo vệ công trình đường bộ khi cho phép xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ được quy định như sau: / d) Cơ quan, tổ chức, cá nhân quy định tại các điểm a, b và c khoản này có trách nhiệm bồi thường khi xảy ra thiệt hại đối với công trình đường bộ;

- [x] `article:52/clause:4/point:a` — *đích* (Điều 52. Bảo đảm trật tự, an toàn giao thông đường bộ đối với xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ)

  > 4. Việc bảo vệ công trình đường bộ khi cho phép xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ được quy định như sau: / a) Trường hợp xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích vượt quá tải trọng, khổ giới hạn của công trình đường bộ thì tổ chức, cá nhân có nhu cầu lưu hành xe chịu trách nhiệm khảo sát, thiết kế, gia cường công trình đường bộ;

- [x] `article:52/clause:4/point:b` — *đích* (Điều 52. Bảo đảm trật tự, an toàn giao thông đường bộ đối với xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ)

  > 4. Việc bảo vệ công trình đường bộ khi cho phép xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ được quy định như sau: / b) Việc khảo sát, thiết kế, gia cường công trình đường bộ do đơn vị đủ điều kiện năng lực hoạt động theo quy định của pháp luật về xây dựng thực hiện;

- [x] `article:52/clause:4/point:c` — *đích* (Điều 52. Bảo đảm trật tự, an toàn giao thông đường bộ đối với xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ)

  > 4. Việc bảo vệ công trình đường bộ khi cho phép xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ được quy định như sau: / c) Tổ chức, cá nhân lưu hành xe có trách nhiệm chi trả toàn bộ chi phí để khảo sát, thiết kế, gia cường công trình đường bộ quy định tại điểm b khoản này;


**Nhận xét:** Giữ 4 nhãn. Chủ thể tại a, b, c chịu trách nhiệm bồi thường khi xảy ra thiệt hại; tổ chức/cá nhân lưu hành xe chịu toàn bộ chi phí khảo sát, thiết kế, gia cường; không suy diễn tất cả luôn liên đới bồi thường bất kể trách nhiệm thực tế.

---

### SC-068 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Bằng lái ô tô của tôi chỉ còn hạn hai tháng nhưng tôi bị tước ba tháng thì có bị ra quyết định tước không? Nếu bằng của tôi là loại tích hợp mô tô và ô tô và tôi bị tước khi đang lái xe máy thì phần nào bị tước?

- [x] `article:5/clause:5` — *nguồn* (Điều 5. Tước quyền sử dụng giấy phép, chứng chỉ hành nghề có thời hạn)

  > 5. Trường hợp cá nhân, tổ chức vi phạm hành chính bị áp dụng hình thức xử phạt tước quyền sử dụng giấy phép, chứng chỉ hành nghề nhưng thời hạn sử dụng còn lại của giấy phép, chứng chỉ hành nghề đó ít hơn thời hạn bị tước thì người có thẩm quyền vẫn ra quyết định xử phạt có áp dụng hình thức tước quyền sử dụng giấy phép, chứng chỉ hành nghề theo quy định đối với hành vi vi phạm. Trong thời gian bị tước quyền sử dụng giấy phép, chứng chỉ hành nghề, cá nhân, tổ chức không được làm thủ tục cấp mới, đổi, cấp lại giấy phép, chứng chỉ hành nghề, trừ trường hợp quy định tại khoản 6 Điều này.

- [x] `article:5/clause:6` — *đích* (Điều 5. Tước quyền sử dụng giấy phép, chứng chỉ hành nghề có thời hạn)

  > 6. Trường hợp tước quyền sử dụng giấy phép lái xe tích hợp giấy phép lái xe không thời hạn (xe mô tô, xe tương tự xe mô tô) và giấy phép lái xe có thời hạn (xe ô tô, xe tương tự xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ) thì người có thẩm quyền xử phạt áp dụng tước quyền sử dụng đối với giấy phép lái xe không thời hạn khi người điều khiển xe mô tô, xe tương tự xe mô tô hoặc tước quyền sử dụng đối với giấy phép lái xe có thời hạn khi người điều khiển xe ô tô, xe tương tự xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ thực hiện hành vi vi phạm hành chính có quy định bị tước quyền sử dụng giấy phép lái xe. Trong thời gian bị tước quyền sử dụng, người có giấy phép lái xe tích hợp được cấp, đổi giấy phép lái xe đối với giấy phép lái xe không bị tước quyền sử dụng.


**Nhận xét:** Giữ 2 nhãn. Tình huống 1: vẫn ra quyết định tước đủ 3 tháng dù GPLX ô tô chỉ còn hạn 2 tháng; trong thời gian tước không được cấp mới/đổi/cấp lại phần bị tước. Tình huống 2: nếu điều khiển mô tô và vi phạm có chế tài tước GPLX, chỉ tước phần GPLX không thời hạn; phần ô tô không bị tước có thể cấp/đổi. Không phải ô tô tự động được kéo dài hiệu lực. Nên tách câu thành hai tình huống độc lập trong cùng một câu F và dùng “mô tô” thay “xe máy”.

---

### SC-069 · loại F · nghi_dinh_94_2026_nd_cp

**Câu hỏi:** Một trung tâm sát hạch lái xe đã hai lần bị tước giấy phép sát hạch trong vòng một năm. Trung tâm có bị thu hồi giấy phép không, và cơ quan có thẩm quyền phải ra quyết định trong thời hạn bao lâu?

- [x] `article:30/clause:2/point:a` — *nguồn: trình tự thu hồi* (Điều 30. Thu hồi giấy phép sát hạch)

  > 2. Trình tự thực hiện thu hồi: / a) Trong thời hạn 03 ngày làm việc kể từ ngày phát hiện hành vi vi phạm quy định tại khoản 1 Điều này hoặc giải thể hoạt động sát hạch, cơ quan có thẩm quyền quy định tại khoản 1 Điều 26 Nghị định này ban hành quyết định thu hồi giấy phép sát hạch và công bố trên Cổng Dịch vụ công quốc gia, đồng thời cập nhật hết hiệu lực đối với giấy phép sát hạch cấp bằng hình thức điện tử. Trong thời hạn 05 ngày làm việc kể từ ngày ban hành quyết định thu hồi giấy phép sát hạch, cơ quan có thẩm quyền Nghị định này gửi Cục Cảnh sát giao thông bản sao quyết định để theo dõi, quản lý; 

- [x] `article:30/clause:1` — *đích: các trường hợp thu hồi* (Điều 30. Thu hồi giấy phép sát hạch)

  > 1. Trung tâm sát hạch lái xe bị thu hồi giấy phép sát hạch trong các trường hợp sau: / a) Có hành vi gian lận để được cấp giấy phép sát hạch; / b) Không triển khai hoạt động sát hạch lái xe sau thời hạn 24 tháng, kể từ ngày được cấp giấy phép sát hạch; / c) Bị tước quyền sử dụng giấy phép sát hạch từ 02 lần trở lên trong thời gian 18 tháng; / d) Giấy phép sát hạch được cấp không đúng thẩm quyền hoặc sai quy định; / đ) Tẩy xóa, sửa chữa làm sai lệch nội dung trên giấy phép sát hạch được cấp; / e) Trung tâm sát hạch lái xe giải thể theo quy định của pháp luật; / g) Cố ý can thiệp vào thiết bị, phương tiện, phần mềm sát hạch làm sai lệch kết quả sát hạch.


**Nhận xét:** Giữ 2 nhãn nếu benchmark hỗ trợ chunk cấp khoản. Hai lần trong 12 tháng nằm trong 18 tháng; thu hồi, ban hành quyết định trong 3 ngày làm việc kể từ phát hiện hành vi thuộc trường hợp thu hồi. Nếu index theo điểm, thay 30/1 bằng 30/1/c; nếu hỏi cơ quan cụ thể thì thêm 26/1.

---

### SC-070 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Chủ tịch Ủy ban nhân dân cấp huyện được quyền áp dụng biện pháp buộc tái xuất phương tiện khỏi Việt Nam đối với vi phạm giao thông đường bộ không?

- [x] `article:42/clause:2/point:đ` — *nguồn* (Điều 42. Thẩm quyền xử phạt của Chủ tịch Ủy ban nhân dân các cấp)

  > 2. Chủ tịch Ủy ban nhân dân cấp huyện có quyền: / đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 (trừ điểm c khoản 3 Điều 3) của Nghị định này.

- [x] `article:3/clause:3/point:c` — *đích: buộc tái xuất* (Điều 3. Hình thức xử phạt vi phạm hành chính, biện pháp khắc phục hậu quả; thu hồi giấy phép, chứng chỉ hành nghề)

  > 3. Các biện pháp khắc phục hậu quả vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ bao gồm: / c) Buộc tái xuất phương tiện khỏi Việt Nam;


**Nhận xét:** Giữ 2 nhãn theo bản gốc: không có thẩm quyền buộc tái xuất. Chức danh cấp huyện là lịch sử; cần ghi rõ hỏi theo bản gốc.

---

### SC-071 · loại F · luat_35_2024_qh15_v1

**Câu hỏi:** Một tuyến cao tốc đã khai thác từ trước khi Luật Đường bộ có hiệu lực nhưng chưa có đường gom, trạm dừng nghỉ. Việc đầu tư bổ sung các công trình này theo lộ trình do ai quy định?

- [x] `article:86/clause:2` — *nguồn* (Điều 86. Quy định chuyển tiếp)

  > 2. Đối với đường cao tốc đưa vào khai thác trước ngày Luật này có hiệu lực thi hành mà chưa đáp ứng quy định tại khoản 1 Điều 45, khoản 2 Điều 47 của Luật này và các tuyến đường cao tốc quy định tại khoản 1 Điều này thì lộ trình đầu tư xây dựng đáp ứng quy định của Luật này thực hiện theo quy định của Chính phủ.  / 

- [x] `article:47/clause:2` — *đích: các công trình phải đầu tư đồng bộ* (Điều 47. Đầu tư, xây dựng, phát triển đường cao tốc)

  > 2. Đường cao tốc được đầu tư, xây dựng phù hợp với quy hoạch quy định tại khoản 2 Điều 44 của Luật này và đầu tư, xây dựng đồng bộ các công trình sau đây: / a) Đường gom hoặc đường bên; / b) Trung tâm quản lý, điều hành giao thông tuyến đường cao tốc;  / c) Trạm dừng nghỉ, điểm dừng xe, đỗ xe; / d) Hệ thống thu phí điện tử không dừng đối với tuyến đường có thu tiền sử dụng đường bộ; / đ) Công trình kiểm soát tải trọng xe.


**Nhận xét:** Giữ 2 nhãn. Chính phủ quy định lộ trình; 47/2 xác định đường gom/đường bên và trạm dừng nghỉ thuộc các công trình đồng bộ. Không thêm 45/1 vì không hỏi yêu cầu khác. Nên dùng “chưa có đường gom hoặc đường bên” thay vì chỉ đường gom.

---

### SC-072 · loại F · luat_35_2024_qh15_v1

**Câu hỏi:** Một công ty dùng ô tô của mình chở công nhân đi làm, không thu tiền, chi phí tính vào chi phí sản xuất. Đây có phải là kinh doanh vận tải không?

- [x] `article:56/clause:5` — *nguồn: định nghĩa kinh doanh vận tải, trừ vận tải nội bộ* (Điều 56. Hoạt động vận tải đường bộ)

  > 5. Kinh doanh vận tải bằng xe ô tô, bằng xe bốn bánh có gắn động cơ gồm kinh doanh vận tải hành khách và kinh doanh vận tải hàng hoá. Kinh doanh vận tải bằng xe ô tô, bằng xe bốn bánh có gắn động cơ là việc tổ chức, cá nhân thực hiện ít nhất một trong các công đoạn gồm: điều hành phương tiện và lái xe hoặc quyết định giá cước vận tải để vận tải hành khách, hàng hóa trên đường bộ nhằm mục đích sinh lợi, trừ các hoạt động vận tải nội bộ được quy định tại khoản 12 Điều này. 

- [x] `article:56/clause:12` — *đích: vận tải nội bộ* (Điều 56. Hoạt động vận tải đường bộ)

  > 12. Hoạt động vận tải nội bộ bằng xe ô tô, bằng xe bốn bánh có gắn động cơ là hoạt động vận tải không kinh doanh, không thu tiền cước, chi phí vận tải được tính vào chi phí quản lý, sản xuất, tiêu thụ sản phẩm hoặc dịch vụ của người vận tải; bao gồm hoạt động vận tải người nội bộ và hoạt động vận tải hàng hoá nội bộ và được quy định như sau: / a) Hoạt động vận tải người nội bộ bằng xe ô tô, bằng xe bốn bánh có gắn động cơ là việc cơ quan, tổ chức sử dụng xe ô tô, xe bốn bánh có gắn động cơ để vận tải cán bộ, công nhân viên, người lao động hoặc trẻ em mầm non, học sinh, sinh viên của cơ quan, tổ chức đó; / b) Hoạt động vận tải hàng hoá nội bộ bằng xe ô tô, bằng xe bốn bánh có gắn động cơ là việc cơ quan, tổ chức, cá nhân sử dụng xe ô tô chở hàng, xe ô tô chuyên dùng, xe bốn bánh có gắn động cơ để vận tải sản phẩm, hàng hóa do cơ quan, tổ chức, cá nhân đó sản xuất hoặc trang thiết bị, dụng cụ, nguyên vật liệu, nhiên liệu để phục vụ quá trình sản xuất, tiêu thụ sản phẩm hoặc dịch vụ của cơ quan, tổ chức, cá nhân đó. 


**Nhận xét:** Giữ 2 nhãn: vận tải nội bộ, không phải kinh doanh vận tải. Nên ghi rõ chở người lao động của chính công ty.

---

### SC-073 · loại F · nghi_dinh_94_2026_nd_cp

**Câu hỏi:** Sau khi kết thúc khóa tập huấn, cơ sở đào tạo phải gửi văn bản đề nghị kiểm tra để cấp giấy chứng nhận cho giáo viên dạy lái xe thực hành trong thời hạn bao lâu, kèm hồ sơ gồm những gì?

- [x] `article:12/clause:2/point:b` — *nguồn* (Điều 12. Thủ tục cấp giấy chứng nhận giáo viên dạy thực hành lái xe)

  >  2. Trình tự thực hiện / b) Kiểm tra, đánh giá cấp giấy chứng nhận giáo viên dạy thực hành lái xe / Trong thời hạn không quá 02 ngày làm việc kể từ ngày kết thúc chương trình tập huấn, cơ sở đào tạo có văn bản đề nghị kiểm tra cấp giấy chứng nhận giáo viên dạy thực hành lái xe theo mẫu quy định tại Phụ lục V kèm theo Nghị định này và hồ sơ của cá nhân tham dự tập huấn quy định tại khoản 1 Điều này gửi Trung tâm Phục vụ hành chính công cấp tỉnh, cấp xã bằng hình thức trực tiếp hoặc qua dịch vụ bưu chính hoặc qua cổng dịch vụ công quốc gia. / Cơ quan có thẩm quyền cấp giấy chứng nhận giáo viên dạy thực hành lái xe tiếp nhận danh sách do cơ sở đào tạo lập và hồ sơ cá nhân; trường hợp hồ sơ chưa đầy đủ, chính xác, trong thời hạn không quá 02 ngày làm việc (kể cả thời gian xác thực điện tử thông tin về giấy phép lái xe) phải có văn bản nêu rõ nội dung, lý do đề nghị cơ sở đào tạo lái xe bổ sung đầy đủ, chính xác; trường hợp hồ sơ đầy đủ, chính xác, trong thời hạn không quá 03 ngày làm việc (kể cả thời gian xác thực điện tử thông tin về giấy phép lái xe), phải tổ chức kiểm tra, đánh giá theo quy trình quy định tại Phụ lục II kèm theo Nghị định này. Trường hợp cá nhân không đạt kết quả kiểm tra, cơ quan có thẩm quyền cấp giấy chứng nhận giáo viên dạy thực hành lái xe phải đăng tải kết quả trên Hệ thống thông tin giải quyết thủ tục hành chính cấp tỉnh, cấp xã; trường hợp cá nhân đạt kết quả kiểm tra, trong thời hạn không quá 02 ngày làm việc, cơ quan có thẩm quyền cấp giấy chứng nhận giáo viên dạy thực hành lái xe cấp giấy chứng nhận giáo viên dạy thực hành lái xe và vào sổ theo dõi theo mẫu quy định tại Phụ lục VI kèm theo Nghị định này.  / Kết quả giải quyết thủ tục hành chính được trả bằng bản điện tử có giá trị như bản giấy bằng một trong các hình thức: qua VNeID, Cổng Dịch vụ công quốc gia, Hệ thống thông tin giải quyết thủ tục hành chính cấp tỉnh, cấp xã; trường hợp cá nhân có nhu cầu nhận bản giấy thì được cấp bổ sung.

- [x] `article:12/clause:1` — *đích: thành phần hồ sơ* (Điều 12. Thủ tục cấp giấy chứng nhận giáo viên dạy thực hành lái xe)

  > 1. Hồ sơ cấp giấy chứng nhận giáo viên dạy thực hành lái xe bao gồm: / a) Đơn đề nghị theo mẫu quy định tại Phụ lục IV kèm theo Nghị định này; / b) Bằng tốt nghiệp trung cấp chuyên nghiệp hoặc trung cấp nghề trở lên (bản sao kèm bản chính để đối chiếu hoặc bản sao có chứng thực hoặc bản sao điện tử được chứng thực từ bản chính hoặc bản sao điện tử từ sổ gốc hoặc dữ liệu điện tử); / c) Văn bằng, chứng chỉ về trình độ nghiệp vụ sư phạm (bản sao kèm bản chính để đối chiếu hoặc bản sao có chứng thực hoặc bản sao điện tử được chứng thực từ bản chính hoặc bản sao điện tử từ sổ gốc hoặc dữ liệu điện tử); / d) 01 ảnh màu cỡ 3 cm x 4 cm nền màu xanh, kiểu thẻ căn cước, được chụp trong thời gian không quá 06 tháng. / Trường hợp giấy tờ quy định tại điểm b, điểm c khoản này đã được tích hợp vào tài khoản định danh điện tử thì việc xuất trình, kiểm tra có thể thực hiện thông qua tài khoản định danh điện tử.


**Nhận xét:** Giữ 2 nhãn cấp khoản/điểm: không quá 2 ngày làm việc kể từ kết thúc chương trình tập huấn; hồ sơ theo 12/1 gồm đơn, bằng tốt nghiệp, văn bằng/chứng chỉ sư phạm, ảnh và ngoại lệ giấy tờ tích hợp định danh. Không cần nhãn nội dung phụ lục nếu không hỏi chi tiết mẫu.

---

### SC-074 · loại F · nghi_dinh_151_2024_nd_cp

**Câu hỏi:** Cơ quan quản lý cơ sở dữ liệu về đăng ký xe hay về xử lý vi phạm giao thông có trách nhiệm gì đối với việc bổ sung, đồng bộ thông tin với cơ sở dữ liệu trật tự an toàn giao thông?

- [x] `article:13/clause:2` — *nguồn* (Điều 13. Cập nhật thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 2. Cơ quan trực tiếp xây dựng, quản lý, vận hành, khai thác, sử dụng cơ sở dữ liệu quy định tại khoản 3 Điều 10 của Nghị định này có trách nhiệm bổ sung, điều chỉnh thông tin trong cơ sở dữ liệu do mình quản lý và đồng bộ với Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ theo quy định của pháp luật về kết nối và chia sẻ dữ liệu.

- [x] `article:10/clause:3/point:a` — *đích: cơ sở dữ liệu do Bộ Công an quản lý* (Điều 10. Xây dựng Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ và cơ sở dữ liệu chuyên ngành)

  > 3. Trách nhiệm xây dựng, quản lý cơ sở dữ liệu chuyên ngành: / a) Bộ Công an có trách nhiệm xây dựng, quản lý cơ sở dữ liệu sau đây: Cơ sở dữ liệu về đăng ký, quản lý xe cơ giới, xe máy chuyên dùng (trừ xe quân sự); Cơ sở dữ liệu về xử lý vi phạm hành chính về trật tự, an toàn giao thông đường bộ; Cơ sở dữ liệu về tai nạn giao thông đường bộ; Cơ sở dữ liệu về hành trình của phương tiện giao thông đường bộ, hình ảnh người lái xe (trừ xe quân sự); Cơ sở dữ liệu về quản lý thời gian điều khiển phương tiện của người lái xe (trừ xe quân sự); Cơ sở dữ liệu về đăng kiểm xe cơ giới, xe máy chuyên dùng trong Công an nhân dân; Cơ sở dữ liệu về đào tạo, sát hạch, cấp giấy phép lái xe, chứng chỉ bồi dưỡng kiến thức pháp luật về giao thông đường bộ trong Công an nhân dân; Cơ sở dữ liệu về người điều khiển xe cơ giới, xe máy chuyên dùng trong Công an nhân dân;


**Nhận xét:** Giữ 2 nhãn. Bổ sung, điều chỉnh dữ liệu mình quản lý và đồng bộ theo pháp luật kết nối/chia sẻ. Nên giới hạn cơ sở dữ liệu đăng ký xe do Bộ Công an quản lý (trừ xe quân sự).

---

### SC-075 · loại F · luat_36_2024_qh15_v1

**Câu hỏi:** Một loại xe có kết cấu tương tự ô tô hay mô tô nhưng không có tên cụ thể trong danh mục xe cơ giới thì có được xếp vào nhóm xe cơ giới không?

- [x] `article:34/clause:1/point:h` — *nguồn* (Điều 34. Phân loại phương tiện giao thông đường bộ)

  > 1. Xe cơ giới bao gồm:  / h) Xe tương tự các loại xe quy định tại khoản này.

- [ ] `article:34/clause:1` — *đích: danh mục xe cơ giới* (Điều 34. Phân loại phương tiện giao thông đường bộ)

  > 1. Xe cơ giới bao gồm:  / a) Xe ô tô gồm: xe có từ bốn bánh trở lên chạy bằng động cơ, được thiết kế, sản xuất để hoạt động trên đường bộ, không chạy trên đường ray, dùng để chở người, hàng hóa, kéo rơ moóc, kéo sơ mi rơ moóc hoặc được kết cấu để thực hiện chức năng, công dụng đặc biệt, có thể được nối với đường dây dẫn điện; xe ba bánh có khối lượng bản thân lớn hơn 400 kg; xe ô tô không bao gồm xe chở người bốn bánh có gắn động cơ và xe chở hàng bốn bánh có gắn động cơ; / b) Rơ moóc là xe không có động cơ để di chuyển, được thiết kế, sản xuất để hoạt động trên đường bộ, được kéo bởi xe ô tô; phần chủ yếu của khối lượng toàn bộ rơ moóc không đặt lên xe kéo; / c) Sơ mi rơ moóc là xe không có động cơ để di chuyển, được thiết kế, sản xuất để hoạt động trên đường bộ; được kéo bởi xe ô tô đầu kéo và có một phần đáng kể khối lượng toàn bộ đặt lên xe ô tô đầu kéo; / d) Xe chở người bốn bánh có gắn động cơ là xe có từ bốn bánh trở lên, chạy bằng động cơ, được thiết kế, sản xuất để hoạt động trên đường bộ, có kết cấu để chở người, vận tốc thiết kế không lớn hơn 30 km/h, số người cho phép chở tối đa 15 người (không kể người lái xe); / đ) Xe chở hàng bốn bánh có gắn động cơ là xe có từ bốn bánh trở lên, chạy bằng động cơ, được thiết kế, sản xuất để hoạt động trên đường bộ, có kết cấu để chở hàng, có phần động cơ và thùng hàng lắp trên cùng một khung xe, có tối đa hai hàng ghế và chở tối đa 05 người (không kể người lái xe), vận tốc thiết kế không lớn hơn 60 km/h và khối lượng bản thân không lớn hơn 550 kg; trường hợp xe sử dụng động cơ điện thì có công suất động cơ không lớn hơn 15 kW; / e) Xe mô tô gồm: xe có hai hoặc ba bánh chạy bằng động cơ, được thiết kế, sản xuất để hoạt động trên đường bộ, trừ xe gắn máy; đối với xe ba bánh thì khối lượng bản thân không lớn hơn 400 kg; / g) Xe gắn máy là xe có hai hoặc ba bánh chạy bằng động cơ, được thiết kế, sản xuất để hoạt động trên đường bộ, có vận tốc thiết kế không lớn hơn 50 km/h; nếu động cơ dẫn động là động cơ nhiệt thì dung tích làm việc hoặc dung tích tương đương không lớn hơn 50 cm3; nếu động cơ dẫn động là động cơ điện thì công suất của động cơ không lớn hơn 04 kW; xe gắn máy không bao gồm xe đạp máy;  / h) Xe tương tự các loại xe quy định tại khoản này.


**Nhận xét:** Nhãn 34/1/h đúng; 34/1 chứa chính 34/1/h, nên hai nhãn chồng lặp và không kiểm tra được dẫn chiếu xuôi độc lập. Đề xuất giữ nhóm F nhưng sửa câu hỏi: “Xe tương tự xe ô tô hoặc xe mô tô có thuộc nhóm xe cơ giới không, và pháp luật định nghĩa hai loại xe làm căn cứ so sánh như thế nào?” Thay nhãn đích 34/1 bằng 34/1/a và 34/1/e. Nếu giữ nguyên câu hỏi, chỉ cần 34/1/h (nhóm S), hoặc h+a+e nếu yêu cầu giải thích rõ đối tượng tương tự. Không cần toàn bộ danh mục. Không coi mọi xe giống hình dáng là đương nhiên được phân loại; cần đối chiếu kết cấu, đặc tính pháp lý.

---

### SC-076 · loại S · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cơ sở thử nghiệm xe cơ giới dùng dụng cụ đo không bảo đảm yêu cầu về đo lường để kiểm tra xe. Cơ sở bị phạt bao nhiêu?

- [x] `article:40/clause:3/point:d` — *quy định* (Điều 40. Xử phạt các hành vi vi phạm quy định về hoạt động đăng kiểm xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới)

  > 3. Phạt tiền từ 10.000.000 đồng đến 15.000.000 đồng đối với cơ sở thử nghiệm, chứng nhận xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới trong sản xuất, lắp ráp và nhập khẩu thực hiện một trong các hành vi vi phạm sau đây: / d) Sử dụng thiết bị, dụng cụ không đảm bảo theo quy định của pháp luật về đo lường để kiểm tra, thử nghiệm;


**Nhận xét:** Giữ 1 nhãn: 10–15 triệu. Nên ghi cơ sở thử nghiệm/chứng nhận trong sản xuất, lắp ráp hoặc nhập khẩu để không nhầm cơ sở đăng kiểm.

---

### SC-077 · loại S · nghi_dinh_151_2024_nd_cp

**Câu hỏi:** Xe công an đi làm nhiệm vụ khẩn cấp được dùng tín hiệu đèn và còi như thế nào?

- [x] `article:19/clause:2/point:c` — *quy định* (Điều 19. Tín hiệu, yêu cầu kỹ thuật đối với thiết bị phát tín hiệu của xe ưu tiên)

  > 2. Tín hiệu được sử dụng đối với thiết bị phát tín hiệu của xe ưu tiên: / c) Tín hiệu xe của lực lượng công an, xe của lực lượng kiểm sát đi làm nhiệm vụ khẩn cấp bao gồm: tín hiệu đèn nhấp nháy màu xanh và đỏ, tín hiệu còi ưu tiên;


**Nhận xét:** Giữ 1 nhãn: đèn nhấp nháy xanh và đỏ, còi ưu tiên.

---

### SC-078 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Trên đường hai chiều, khi đến gần đỉnh dốc mà tầm nhìn bị che khuất thì có được vượt xe không?

- [x] `article:14/clause:6/point:d` — *quy định* (Điều 14. Vượt xe và nhường đường cho xe xin vượt)

  > 6. Không được vượt xe trong trường hợp sau đây:  / d) Trên đường hai chiều tại khu vực đỉnh dốc có tầm nhìn bị hạn chế; 


**Nhận xét:** Giữ 1 nhãn: không được vượt. Đủ điều kiện đường hai chiều, đỉnh dốc và tầm nhìn hạn chế.

---

### SC-079 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Theo nguyên tắc chung, mọi hành vi vi phạm luật giao thông đường bộ phải bị phát hiện và xử lý ra sao?

- [x] `article:3/clause:5` — *quy định* (Điều 3. Nguyên tắc bảo đảm trật tự, an toàn giao thông đường bộ)

  > 5. Mọi hành vi vi phạm pháp luật về trật tự, an toàn giao thông đường bộ phải được phát hiện, ngăn chặn kịp thời và phải bị xử lý nghiêm minh theo quy định của pháp luật.


**Nhận xét:** Giữ 1 nhãn: phát hiện, ngăn chặn kịp thời, xử lý nghiêm minh. Dùng đúng phạm vi pháp luật về trật tự, an toàn giao thông đường bộ.

---

### SC-080 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Xe bốn bánh có gắn động cơ chở khách phải niêm yết những thông tin gì cho khách biết?

- [x] `article:48/clause:1/point:b` — *quy định* (Điều 48. Bảo đảm trật tự, an toàn giao thông đường bộ đối với xe bốn bánh có gắn động cơ vận chuyển hành khách, hàng hóa)

  > 1. Xe bốn bánh có gắn động cơ vận chuyển hành khách, hàng hóa phải đáp ứng các yêu cầu sau đây: / b) Niêm yết tên và số điện thoại của tổ chức, cá nhân kinh doanh vận tải; niêm yết giá cước vận tải đối với vận chuyển hành khách;


**Nhận xét:** Giữ 1 nhãn: tên, số điện thoại đơn vị/cá nhân kinh doanh vận tải và giá cước. Nên xác định xe vận chuyển hành khách thuộc hoạt động kinh doanh.

---

### SC-081 · loại S · nghi_dinh_151_2024_nd_cp

**Câu hỏi:** Học sinh trung học cơ sở được giáo dục những gì liên quan đến mũ bảo hiểm khi tham gia giao thông?

- [x] `article:4/clause:3/point:c` — *quy định* (Điều 4. Nội dung giáo dục kiến thức pháp luật về trật tự, an toàn giao thông đường bộ trong các cơ sở giáo dục)

  > 3. Nội dung giáo dục kiến thức pháp luật về trật tự, an toàn giao thông đường bộ đối với học sinh trung học cơ sở bao gồm: / c) Đội mũ bảo hiểm đạt chuẩn và cài quai đúng quy cách khi tham gia giao thông đường bộ;


**Nhận xét:** Giữ 1 nhãn: mũ đạt chuẩn, cài quai đúng quy cách.

---

### SC-082 · loại S · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cá nhân là chủ ô tô cải tạo xe mà không khai báo trước với cơ quan đăng ký xe. Người này bị phạt bao nhiêu?

- [x] `article:32/clause:2/point:b` — *quy định* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 2. Phạt tiền từ 300.000 đồng đến 400.000 đồng đối với cá nhân, từ 600.000 đồng đến 800.000 đồng đối với tổ chức là chủ xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / b) Không làm thủ tục khai báo với cơ quan đăng ký xe theo quy định trước khi cải tạo xe (đối với loại xe có quy định phải làm thủ tục khai báo).


**Nhận xét:** Giữ 1 nhãn: 300–400 nghìn. Thêm điều kiện “thuộc loại xe phải khai báo trước khi cải tạo”.

---

### SC-083 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Giấy vận tải có ý nghĩa gì trong việc chở hàng hóa bằng ô tô?

- [x] `article:61/clause:1` — *quy định* (Điều 61. Vận tải hàng hóa bằng xe ô tô)

  > 1. Giấy vận tải là giấy tờ để xác nhận việc người lái xe đã nhận hàng hóa với số lượng, chủng loại, tình trạng hàng hoá để vận tải đến nơi trả hàng; là bằng chứng của hợp đồng vận tải hàng hóa.


**Nhận xét:** Giữ 1 nhãn: xác nhận đã nhận hàng theo số lượng, chủng loại, tình trạng để vận tải; bằng chứng hợp đồng vận tải hàng hóa.

---

### SC-084 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Ai có thẩm quyền định giá dịch vụ cho xe ra, vào bến xe khách?

- [x] `article:72/clause:6` — *quy định* (Điều 72. Dịch vụ bến xe, trạm dừng nghỉ)

  > 6. Ủy ban nhân dân cấp tỉnh căn cứ vào loại bến xe để định giá dịch vụ xe ra, vào bến xe theo quy định của pháp luật về giá.


**Nhận xét:** Giữ 1 nhãn: UBND cấp tỉnh, căn cứ loại bến và pháp luật về giá.

---

### SC-085 · loại S · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Trưởng Công an cấp huyện được phạt tiền tối đa bao nhiêu đối với một vi phạm giao thông đường bộ?

- [x] `article:43/clause:4/point:b` — *quy định* (Điều 43. Thẩm quyền xử phạt của Công an nhân dân)

  > 4. Trưởng Công an cấp huyện; Trưởng phòng nghiệp vụ thuộc Cục Cảnh sát giao thông; Trưởng phòng nghiệp vụ thuộc Cục Cảnh sát quản lý hành chính về trật tự xã hội; Trưởng phòng Công an cấp tỉnh bao gồm: Trưởng phòng Cảnh sát quản lý hành chính về trật tự xã hội, Trưởng phòng Cảnh sát giao thông, Trưởng phòng Cảnh sát cơ động, Trung đoàn trưởng Trung đoàn Cảnh sát cơ động có quyền: / b) Phạt tiền đến 15.000.000 đồng;


**Nhận xét:** Giữ 1 nhãn nếu sửa câu hỏi thành “Theo bản gốc NĐ 168, đối với một hành vi vi phạm của cá nhân, Trưởng Công an cấp huyện được phạt tối đa bao nhiêu?”: 15 triệu. Nếu hỏi cả tổ chức phải thêm 45/2 (gấp đôi, 30 triệu). Chức danh lịch sử.

---

### SC-086 · loại S · nghi_dinh_94_2026_nd_cp

**Câu hỏi:** Xe dùng để sát hạch lái xe mô tô cho người khuyết tật phải là loại xe nào và đáp ứng điều kiện gì?

- [x] `article:24/clause:7/point:e` — *quy định* (Điều 24. Điều kiện về cơ sở vật chất)

  > 7. Xe sát hạch / e) Xe mô tô ba bánh để làm xe sát hạch cho người khuyết tật là xe mô tô ba bánh dùng cho người khuyết tật đã được cơ quan có thẩm quyền cấp giấy chứng nhận đăng ký xe và biển số xe;


**Nhận xét:** Giữ 1 nhãn: mô tô ba bánh dùng cho người khuyết tật, có đăng ký và biển số.

---

### SC-087 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Một đơn vị muốn dùng tạm một đoạn lòng đường để tổ chức lễ hội văn hóa thì cần làm gì?

- [x] `article:77/clause:1` — *quy định* (Điều 77. Bảo đảm trật tự, an toàn giao thông đường bộ đối với trường hợp sử dụng tạm thời lòng đường, vỉa hè vào mục đích khác)

  > 1. Lòng đường được sử dụng cho mục đích giao thông; vỉa hè được sử dụng cho người đi bộ. Trường hợp cần thiết sử dụng tạm thời lòng đường, vỉa hè phục vụ sự kiện chính trị, hoạt động văn hoá, thể thao và mục đích khác, cơ quan, tổ chức, cá nhân có nhu cầu sử dụng tạm thời lòng đường, vỉa hè phải có phương án sử dụng tạm thời lòng đường, vỉa hè và được cơ quan có thẩm quyền cho phép; cơ quan cho phép sử dụng tạm thời lòng đường, vỉa hè gửi thông báo ngay cho cơ quan Cảnh sát giao thông.


**Nhận xét:** Giữ 1 nhãn: lập phương án và được cơ quan có thẩm quyền cho phép; cơ quan cho phép thông báo ngay cho CSGT. Không cần truy thủ tục nếu chỉ hỏi nguyên tắc theo Luật 36.

---

### SC-088 · loại S · thong_tu_38_2024_tt_bgtvt

**Câu hỏi:** Trọng tải của xe được hiểu là gì và được ghi trên những giấy tờ nào?

- [x] `article:3/clause:5` — *quy định* (Điều 3. Giải thích từ ngữ)

  > 	Trọng tải là khối lượng hàng hóa chuyên chở cho phép, được ghi trên Giấy chứng nhận an toàn kỹ thuật và bảo vệ môi trường của phương tiện giao thông cơ giới đường bộ, Giấy chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường xe cơ giới nhập khẩu hoặc Giấy chứng nhận chất lượng an toàn kỹ thuật và bảo vệ môi trường kiểu loại ô tô sản xuất, lắp ráp.


**Nhận xét:** Giữ 1 nhãn: khối lượng hàng hóa chuyên chở cho phép; ba nhóm giấy chứng nhận được liệt kê. Kiểm tra node 3/5 thực sự tồn tại trong parser vì đoạn trích không có số khoản; không tự thêm cấu trúc nếu bản gốc không có.

---

### SC-089 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Chính sách phát triển hạ tầng đường bộ hướng tới những yêu cầu gì về khí hậu, môi trường và kết nối?

- [x] `article:4/clause:1/point:a` — *quy định* (Điều 4. Chính sách phát triển đối với hoạt động đường bộ)

  > 1. Chính sách phát triển kết cấu hạ tầng đường bộ bao gồm: / a) Tập trung các nguồn lực phát triển kết cấu hạ tầng đường bộ hiện đại, thích ứng với biến đổi khí hậu, thân thiện với môi trường; kết nối đồng bộ các tuyến đường bộ, các phương thức vận tải khác với vận tải đường bộ; 


**Nhận xét:** Giữ 1 nhãn: thích ứng biến đổi khí hậu, thân thiện môi trường, kết nối đồng bộ các tuyến đường và phương thức vận tải.

---

### SC-090 · loại S · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Người có thẩm quyền xử phạt có được dùng dữ liệu trong cơ sở dữ liệu trật tự an toàn giao thông làm căn cứ xác định vi phạm không?

- [x] `article:47/clause:9` — *quy định* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 9. Người có thẩm quyền xử phạt được sử dụng các thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ theo quy định của Luật Trật tự, an toàn giao thông đường bộ, Luật Xử lý vi phạm hành chính, pháp luật về đo lường để làm căn cứ xác định hành vi vi phạm đối với cá nhân, tổ chức khi thực hiện một trong các hành vi vi phạm quy định tại Nghị định này.


**Nhận xét:** Giữ 1 nhãn: có, theo Luật TTATGTĐB, Luật XLVPHC và pháp luật đo lường; không suy diễn mọi dữ liệu đều tự động đủ chứng minh vi phạm.

---

### SC-091 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Xe quá khổ chở ô tô con từ cảng nhập khẩu về nơi sử dụng có được cấp giấy phép lưu hành không?

- [x] `article:52/clause:3/point:c` — *quy định* (Điều 52. Bảo đảm trật tự, an toàn giao thông đường bộ đối với xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích lưu hành trên đường bộ)

  > 3. Xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích được cấp giấy phép lưu hành xe trên đường bộ trong các trường hợp sau đây: / c) Lưu hành xe quá khổ giới hạn cho phép của xe để chở xe ô tô chở người đến 08 chỗ (không kể chỗ của người lái xe), xe ô tô tải và ô tô chuyên dùng có khối lượng toàn bộ theo thiết kế đến 3.500 kg từ nơi sản xuất, ga, cảng và các địa điểm nhập khẩu, sửa chữa, bảo trì đến nơi sử dụng.


**Nhận xét:** Giữ 1 nhãn có điều kiện. Sửa câu hỏi ghi “xe quá khổ giới hạn cho phép của xe chở ô tô chở người đến 8 chỗ không kể lái xe từ cảng nhập khẩu đến nơi sử dụng”; đây là trường hợp được cấp giấy phép, không phải tự động được cấp bất kể điều kiện.

---

### SC-092 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Đinh phản quang, tiêu phản quang trên đường dùng để làm gì?

- [x] `article:11/clause:9` — *quy định* (Điều 11. Chấp hành báo hiệu đường bộ)

  > 9. Đinh phản quang, tiêu phản quang để thông tin, cảnh báo về phần đường, làn đường. 


**Nhận xét:** Giữ 1 nhãn: thông tin, cảnh báo phần đường, làn đường.

---

