# Duyệt bộ câu hỏi tình huống v3 (pilot)

Với mỗi câu: tick các nhãn đúng và cần thiết; ghi nhãn thiếu (node id hoặc mô tả), câu hỏi mơ hồ, hoặc nhãn bị loại nhưng thực ra cần.


**Phạm vi duyệt:** 29 câu (14 R, 7 F, 8 S), theo văn bản bản gốc/v1 trong corpus. R: đầy đủ hệ quả trong phạm vi câu hỏi, không mặc định mọi hệ quả ngoài phạm vi. F: giữ nguồn và đích cần thiết; S: một quy định. Tick xác nhận nhãn hiện tại phù hợp với câu hỏi sau khi áp dụng sửa đổi được ghi ở nhận xét; nhãn đề nghị thêm chưa được chèn vào dữ liệu gốc. Đối chiếu trọng điểm với nguồn pháp luật công khai và rà soát toàn bộ trích đoạn cung cấp; chưa kiểm chứng độc lập từng node hay toàn bộ sửa đổi đến 07/12/2026.

---
### SC-001 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Xe ô tô chở hàng siêu trường, siêu trọng đã có giấy phép lưu hành còn hạn, nhưng sau khi xếp hàng thì kích thước bao ngoài của xe lớn hơn mức ghi trong giấy phép. Tài xế bị phạt bao nhiêu, có bị trừ điểm giấy phép lái xe không, và nếu làm hư hỏng cầu, đường thì còn phải chịu biện pháp gì?

- [x] `article:22/clause:2` — *hành vi + mức phạt* (Điều 22. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển hàng siêu trường, siêu trọng)

  > 2. Phạt tiền từ 8.000.000 đồng đến 10.000.000 đồng đối với hành vi chở hàng siêu trường, siêu trọng có giấy phép lưu hành còn giá trị sử dụng nhưng kích thước bao ngoài của xe (sau khi đã xếp hàng lên xe) vượt quá quy định trong giấy phép lưu hành.

- [x] `article:22/clause:6/point:b` — *trừ điểm* (Điều 22. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển hàng siêu trường, siêu trọng)

  > 6. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / b) Thực hiện hành vi quy định tại khoản 2, khoản 3 Điều này bị trừ điểm giấy phép lái xe 04 điểm.

- [x] `article:22/clause:4` — *biện pháp khắc phục* (Điều 22. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô thực hiện hành vi vi phạm quy định về vận chuyển hàng siêu trường, siêu trọng)

  > 4. Ngoài việc bị áp dụng hình thức xử phạt, người thực hiện hành vi vi phạm quy định tại khoản 1, khoản 2, khoản 3 Điều này nếu gây hư hại cầu, đường còn bị áp dụng biện pháp khắc phục hậu quả buộc khôi phục lại tình trạng ban đầu đã bị thay đổi do hành vi vi phạm hành chính gây ra.

- ~~`article:22/clause:1/point:b`~~ bị loại: câu loại trừ của hành vi khác
- ~~`article:32/clause:13/point:b`~~ bị loại: xử phạt chủ xe giao xe, câu hỏi về tài xế

**Nhận xét:** Giữ 3 nhãn. Đáp án: 8–10 triệu đồng, trừ 4 điểm; nếu hư hại cầu, đường thì buộc khôi phục tình trạng ban đầu. Nên xác định tài xế không đồng thời là chủ xe để tránh Điều 47/3/o.

---

### SC-002 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cá nhân là chủ xe cứu thương tự mình lái chiếc xe đó ra đường trong khi xe không lắp thiết bị giám sát hành trình. Người này bị xử phạt theo quy định dành cho chủ xe hay cho người lái, mức phạt bao nhiêu và có bị trừ điểm giấy phép lái xe không?

- [x] `article:32/clause:7/point:m` — *hành vi + mức phạt (chủ xe)* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 7. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với cá nhân, từ 8.000.000 đồng đến 12.000.000 đồng đối với tổ chức là chủ xe ô tô (kể cả rơ moóc và sơ mi rơ moóc), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / m) Đưa xe cứu hộ giao thông đường bộ, xe cứu thương không lắp thiết bị giám sát hành trình của xe hoặc lắp thiết bị nhưng thiết bị không hoạt động, không đúng quy chuẩn theo quy định hoặc làm sai lệch dữ liệu của thiết bị giám sát hành trình trên xe ô tô tham gia giao thông;

- [x] `article:32/clause:21/point:a` — *trừ điểm khi chủ xe trực tiếp lái* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 21. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm đ, điểm g, điểm m khoản 7; điểm đ, điểm e khoản 8; điểm b, điểm c, điểm d, điểm đ khoản 9; điểm a, điểm b, điểm đ khoản 11; điểm a khoản 12; điểm c khoản 13; điểm đ, điểm h khoản 14 Điều này trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện còn bị trừ điểm giấy phép lái xe 02 điểm;

- [x] `article:47/clause:3/point:h` — *nguyên tắc: chủ xe trực tiếp lái bị phạt theo điều về chủ xe* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Đối với những hành vi vi phạm mà cùng được quy định tại các điều khác nhau của Chương II của Nghị định này, trong trường hợp đối tượng vi phạm trùng nhau thì xử phạt như sau: / h) Các hành vi vi phạm quy định về lắp, sử dụng thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe trên xe ô tô quy định tại Điều 29 (khoản 1, khoản 3), Điều 30 (khoản 1, khoản 2) và các hành vi vi phạm tương ứng quy định tại Điều 32 (điểm m, điểm n khoản 7), trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện thì bị xử phạt theo quy định tại các điểm, khoản tương ứng của Điều 32 của Nghị định này;


**Nhận xét:** Giữ 3 nhãn. Điều 47/3/h trực tiếp giải quyết trường hợp trùng đối tượng; phạt theo Điều 32: 4–6 triệu đồng, trừ 2 điểm. Nếu R yêu cầu tất cả hệ quả ngoài phạm vi câu hỏi, cần kiểm tra thêm biện pháp buộc lắp thiết bị; không mặc định thêm khi câu hỏi chỉ hỏi tiền và điểm.

---

### SC-003 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Người lái xe máy chuyên dùng cho xe chạy vào làn dừng xe khẩn cấp trên đường cao tốc. Mức phạt là bao nhiêu, và nếu hành vi đó gây tai nạn giao thông thì bị phạt thế nào?

- [x] `article:8/clause:6/point:e` — *hành vi + mức phạt* (Điều 8. Xử phạt người điều khiển xe máy chuyên dùng vi phạm quy tắc giao thông đường bộ)

  > 6. Phạt tiền từ 3.000.000 đồng đến 5.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / e) Không tuân thủ các quy định khi vào hoặc ra đường cao tốc; điều khiển xe chạy ở làn dừng xe khẩn cấp hoặc phần lề đường của đường cao tốc; không tuân thủ quy định về khoảng cách an toàn đối với xe chạy liền trước khi chạy trên đường cao tốc;

- [x] `article:8/clause:8/point:d` — *mức phạt khi gây tai nạn* (Điều 8. Xử phạt người điều khiển xe máy chuyên dùng vi phạm quy tắc giao thông đường bộ)

  > 8. Phạt tiền từ 14.000.000 đồng đến 16.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / d) Vi phạm quy định tại một trong các điểm, khoản sau của Điều này mà gây tai nạn giao thông: điểm a, điểm b khoản 1; điểm d khoản 2; điểm b, điểm c, điểm d, điểm đ khoản 3; điểm b khoản 4; điểm b khoản 5; điểm e, điểm g, điểm i khoản 6; điểm b, điểm c khoản 7 Điều này.

- ~~`article:8/clause:1/point:a`~~ bị loại: câu loại trừ
- ~~`article:8/clause:6/point:đ`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn. Phạt 3–5 triệu đồng; nếu gây tai nạn thì 14–16 triệu đồng. Đây là hai nhánh tình huống, không cộng hai mức phạt.

---

### SC-004 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người đi xe máy vào vòng xuyến có biển chỉ dẫn đi theo vòng xuyến nhưng vẫn giữ nguyên tốc độ, không chịu nhường xe đang tới từ phía tay trái. Người đó bị phạt bao nhiêu, bị trừ mấy điểm bằng lái, và nếu gây tai nạn thì mức phạt ra sao?

- [x] `article:7/clause:6/point:d` — *hành vi + mức phạt* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 6. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / d) Không giảm tốc độ và nhường đường cho xe đi đến từ bên phải tại nơi đường giao nhau không có báo hiệu đi theo vòng xuyến; không giảm tốc độ và nhường đường cho xe đi đến từ bên trái tại nơi đường giao nhau có báo hiệu đi theo vòng xuyến.

- [x] `article:7/clause:13/point:a` — *trừ điểm* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm b khoản 3; khoản 5; điểm b, điểm c, điểm d khoản 6; điểm a khoản 7 Điều này bị trừ điểm giấy phép lái xe 02 điểm;

- [x] `article:7/clause:10/point:b` — *mức phạt khi gây tai nạn* (Điều 7. Xử phạt, trừ điểm giấy phép lái của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy tắc giao thông đường bộ)

  > 10. Phạt tiền từ 10.000.000 đồng đến 14.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / b) Vi phạm quy định tại một trong các điểm, khoản sau của Điều này mà gây tai nạn giao thông: điểm a, điểm d, điểm đ, điểm g, điểm h, điểm i, điểm k khoản 1; điểm c, điểm đ, điểm g khoản 2; điểm b, điểm e, điểm g, điểm h, điểm k khoản 3; điểm đ khoản 4; điểm c, điểm d khoản 6; điểm c, điểm d, điểm đ khoản 7; điểm a, điểm b, điểm h, điểm k khoản 9 Điều này.

- ~~`article:7/clause:1/point:a`~~ bị loại: câu loại trừ
- ~~`article:7/clause:1/point:đ`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 3 nhãn hiện tại; bổ sung `article:7/clause:13/point:d` nếu giữ cách hỏi rộng về hậu quả khi gây tai nạn (trừ 10 điểm, không phải điểm c). Đổi “xe máy” thành “xe mô tô có GPLX phù hợp”. Đáp án: 2–3 triệu và trừ 2 điểm; nếu gây tai nạn, 10–14 triệu và trừ 10 điểm. Khuyến nghị thêm nhãn này để phù hợp loại R.

---

### SC-005 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một du khách nước ngoài lái xe máy 110 phân khối ở Việt Nam, có giấy phép lái xe quốc tế theo Công ước Viên 1968 nhưng không mang theo bằng lái của nước mình. Người này bị phạt bao nhiêu và cảnh sát có được tạm giữ xe trước khi ra quyết định xử phạt không?

- [x] `article:18/clause:5/point:b` — *hành vi + mức phạt* (Điều 18. Xử phạt, trừ điểm giấy phép lái xe các hành vi vi phạm quy định về điều kiện của người điều khiển xe cơ giới)

  > 5. Phạt tiền từ 2.000.000 đồng đến 4.000.000 đồng đối với người điều khiển xe mô tô hai bánh có dung tích xi-lanh đến 125 cm3 hoặc có công suất động cơ điện đến 11 kW và các loại xe tương tự xe mô tô thực hiện một trong các hành vi vi phạm sau đây: / b) Có giấy phép lái xe quốc tế do các nước tham gia Công ước của Liên hợp quốc về Giao thông đường bộ năm 1968 cấp (trừ giấy phép lái xe quốc tế do Việt Nam cấp) nhưng không mang theo giấy phép lái xe quốc gia phù hợp với loại xe được phép điều khiển;

- [x] `article:48/clause:1/point:i` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / i) Khoản 1; điểm a khoản 4; khoản 5; khoản 6; khoản 7; khoản 8; khoản 9 Điều 18;

- ~~`article:18/clause:2/point:d`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn. Phạt 2–4 triệu đồng; người có thẩm quyền được phép tạm giữ xe để ngăn chặn vi phạm, không phải bắt buộc. Nêu rõ IDP do nước thành viên Công ước Viên cấp, không phải Việt Nam, và GPLX quốc gia phù hợp nhưng không mang theo.

---

### SC-006 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Người điều khiển xe máy đăng ký hoạt động trong khu kinh tế cửa khẩu quốc tế đi ra ngoài khu mà không có tờ khai phương tiện tạm nhập, tái xuất. Người đó bị phạt bao nhiêu, phải khắc phục hậu quả thế nào, và nếu tái phạm thì bị xử lý ra sao?

- [x] `article:38/clause:1/point:a` — *hành vi + mức phạt* (Điều 38. Xử phạt người điều khiển phương tiện đăng ký hoạt động trong Khu kinh tế thương mại đặc biệt, Khu kinh tế cửa khẩu quốc tế)

  > 1. Phạt tiền từ 500.000 đồng đến 1.000.000 đồng đối với người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy thực hiện một trong các hành vi vi phạm sau đây: / a) Không có tờ khai phương tiện vận tải đường bộ tạm nhập, tái xuất theo quy định;

- [x] `article:38/clause:4` — *biện pháp khắc phục* (Điều 38. Xử phạt người điều khiển phương tiện đăng ký hoạt động trong Khu kinh tế thương mại đặc biệt, Khu kinh tế cửa khẩu quốc tế)

  > 4. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm quy định tại khoản 1, khoản 2 Điều này còn bị áp dụng biện pháp khắc phục hậu quả buộc đưa phương tiện quay trở lại Khu kinh tế thương mại đặc biệt, Khu kinh tế cửa khẩu quốc tế.

- [x] `article:38/clause:3` — *tái phạm: tịch thu phương tiện* (Điều 38. Xử phạt người điều khiển phương tiện đăng ký hoạt động trong Khu kinh tế thương mại đặc biệt, Khu kinh tế cửa khẩu quốc tế)

  > 3. Tịch thu phương tiện đối với người điều khiển phương tiện tái phạm hành vi quy định tại khoản 1, khoản 2 Điều này.


**Nhận xét:** Giữ 3 nhãn. Phạt 500 nghìn–1 triệu đồng, buộc đưa xe quay lại khu kinh tế; tái phạm thì tịch thu phương tiện. Dùng “tái phạm theo quy định pháp luật”, không đồng nhất với mọi lần vi phạm tiếp theo.

---

### SC-007 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế xe khách mang biển số Việt Nam chạy tuyến cố định liên vận quốc tế nhưng không mang theo lệnh vận chuyển. Tài xế bị phạt bao nhiêu và bị trừ mấy điểm giấy phép lái xe?

- [x] `article:20/clause:5/point:h` — *hành vi + mức phạt* (Điều 20. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô chở hành khách, ô tô chở người và các loại xe tương tự xe ô tô chở hành khách vi phạm quy định về bảo đảm trật trị, an toàn giao thông)

  > 5. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / h) Vận chuyển khách liên vận quốc tế theo tuyến cố định không có hoặc không mang theo lệnh vận chuyển, không có danh sách hành khách theo quy định hoặc chở người không có tên trong danh sách hành khách, trừ hành vi vi phạm quy định tại điểm b khoản 1 Điều 37 của Nghị định này;

- [x] `article:20/clause:10/point:a` — *trừ điểm* (Điều 20. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô chở hành khách, ô tô chở người và các loại xe tương tự xe ô tô chở hành khách vi phạm quy định về bảo đảm trật trị, an toàn giao thông)

  > 10. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển phương tiện thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / a) Thực hiện hành vi quy định tại điểm c, điểm d, điểm e khoản 3; điểm a, điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g, điểm h, điểm i, điểm k, điểm m khoản 5; khoản 6; khoản 7 Điều này bị trừ điểm giấy phép lái xe 02 điểm;


**Nhận xét:** Giữ 2 nhãn. Phạt 1–2 triệu đồng, trừ 2 điểm. Biển số Việt Nam giúp loại trừ Điều 37/1/b. Không cần thêm điều khoản loại trừ vào gold evidence.

---

### SC-008 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một tài xế ô tô con đi nhầm lối ra nên quay đầu xe ngay trên đường cao tốc. Người này bị phạt bao nhiêu tiền và bị trừ bao nhiêu điểm giấy phép lái xe?

- [x] `article:6/clause:11/point:đ` — *hành vi + mức phạt* (Điều 6. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô vi phạm quy tắc giao thông đường bộ)

  > 11. Phạt tiền từ 30.000.000 đồng đến 40.000.000 đồng đối với người điều khiển xe thực hiện một trong các hành vi vi phạm sau đây: / đ) Điều khiển xe đi ngược chiều trên đường cao tốc, lùi xe trên đường cao tốc, quay đầu xe trên đường cao tốc, trừ các xe ưu tiên đang đi làm nhiệm vụ khẩn cấp theo quy định.

- [x] `article:6/clause:16/point:d` — *trừ điểm* (Điều 6. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tự xe ô tô vi phạm quy tắc giao thông đường bộ)

  > 16. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / d) Thực hiện hành vi quy định tại điểm a khoản 9, khoản 10, điểm đ khoản 11 Điều này bị trừ điểm giấy phép lái xe 10 điểm.

- ~~`article:6/clause:1/point:a`~~ bị loại: câu loại trừ
- ~~`article:6/clause:10/point:a`~~ bị loại: hành vi khác (gây tai nạn) loại trừ
- ~~`article:6/clause:4/point:e`~~ bị loại: câu loại trừ
- ~~`article:6/clause:5/point:i`~~ bị loại: câu loại trừ
- ~~`article:6/clause:9/point:d`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn. Phạt 30–40 triệu đồng, trừ 10 điểm; giả định không gây tai nạn và không thuộc xe ưu tiên làm nhiệm vụ khẩn cấp.

---

### SC-009 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một xe khách gắn biển số nước ngoài chở khách tại Việt Nam mà không có danh sách hành khách. Tài xế bị phạt bao nhiêu và Cảnh sát giao thông có thẩm quyền xử phạt hành vi này không?

- [x] `article:37/clause:1/point:b` — *hành vi + mức phạt* (Điều 37. Xử phạt người điều khiển phương tiện giao thông cơ giới đường bộ gắn biển số nước ngoài)

  > 1. Phạt tiền từ 1.000.000 đồng đến 2.000.000 đồng đối với người điều khiển phương tiện giao thông cơ giới đường bộ gắn biển số nước ngoài thực hiện một trong các hành vi vi phạm sau đây: / b) Điều khiển xe chở hành khách không có danh sách hành khách theo quy định.

- [x] `article:41/clause:2/point:b` — *thẩm quyền Cảnh sát giao thông* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 2. Cảnh sát giao thông trong phạm vi chức năng, nhiệm vụ được giao có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / b) Khoản 1, điểm a khoản 3, điểm b khoản 4, khoản 5 Điều 37;

- ~~`article:20/clause:5/point:h`~~ bị loại: hành vi tương tự cho xe biển Việt Nam, loại trừ
- ~~`article:37/clause:3/point:c`~~ bị loại: câu loại trừ

**Nhận xét:** Giữ 2 nhãn. Phạt 1–2 triệu đồng; CSGT có thẩm quyền trong phạm vi chức năng, nhiệm vụ được giao. Đây là phân định thẩm quyền theo hành vi, không khẳng định mọi chức danh CSGT đều có đủ thẩm quyền về mức tiền.

---

### SC-010 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một doanh nghiệp kinh doanh vận tải hành khách bằng ô tô sử dụng lái xe chưa được tập huấn về nghiệp vụ vận tải và an toàn giao thông. Doanh nghiệp bị phạt bao nhiêu, có bị tước phù hiệu của xe không, và phải khắc phục hậu quả thế nào?

- [x] `article:26/clause:4/point:b` — *hành vi + mức phạt* (Điều 26. Xử phạt các hành vi vi phạm quy định về trật tự, an toàn giao thông đường bộ trong vận tải đường bộ, dịch vụ hỗ trợ vận tải đường bộ)

  > 4. Phạt tiền từ 3.000.000 đồng đến 4.000.000 đồng đối với cá nhân, từ 6.000.000 đồng đến 8.000.000 đồng đối với tổ chức kinh doanh vận tải, dịch vụ hỗ trợ vận tải thực hiện một trong các hành vi vi phạm sau đây: / b) Sử dụng lái xe, nhân viên phục vụ trên xe để tham gia kinh doanh vận tải bằng xe ô tô mà không được tập huấn, hướng dẫn về nghiệp vụ vận tải hành khách và an toàn giao thông theo quy định (đối với hình thức kinh doanh vận tải có quy định lái xe, nhân viên phục vụ trên xe phải được tập huấn, hướng dẫn nghiệp vụ), trừ các hành vi vi phạm quy định tại điểm c, điểm d khoản này;

- [x] `article:26/clause:12` — *tước phù hiệu* (Điều 26. Xử phạt các hành vi vi phạm quy định về trật tự, an toàn giao thông đường bộ trong vận tải đường bộ, dịch vụ hỗ trợ vận tải đường bộ)

  > 12. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm quy định tại điểm c khoản 2; điểm a, điểm b, điểm đ, điểm g khoản 4; điểm b, điểm c, điểm d, điểm đ, điểm e, điểm g khoản 7; điểm c khoản 8 Điều này còn bị áp dụng các hình thức xử phạt bổ sung tước quyền sử dụng phù hiệu từ 01 tháng đến 03 tháng (nếu có hoặc đã được cấp) đối với xe vi phạm.

- [x] `article:26/clause:13/point:b` — *biện pháp khắc phục* (Điều 26. Xử phạt các hành vi vi phạm quy định về trật tự, an toàn giao thông đường bộ trong vận tải đường bộ, dịch vụ hỗ trợ vận tải đường bộ)

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng các biện pháp khắc phục hậu quả sau đây: / b) Thực hiện hành vi quy định tại điểm b, điểm c, điểm d khoản 4; điểm a khoản 8 Điều này buộc tổ chức tập huấn, hướng dẫn nghiệp vụ, quy trình hoặc tổ chức khám sức khỏe định kỳ cho lái xe và nhân viên phục vụ trên xe theo quy định;

- ~~`article:41/clause:5/point:a`~~ bị loại: thẩm quyền, câu hỏi không hỏi

**Nhận xét:** Giữ 3 nhãn. Doanh nghiệp bị phạt 6–8 triệu đồng, tước phù hiệu 1–3 tháng nếu có hoặc đã được cấp, buộc tổ chức tập huấn/hướng dẫn nghiệp vụ phù hợp. Nêu rõ loại hình vận tải có yêu cầu tập huấn.

---

### SC-011 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một người dắt trâu đi trên đường không chấp hành hiệu lệnh của người điều khiển giao thông. Mức phạt là bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt hành vi này không?

- [x] `article:11/clause:2/point:a` — *hành vi + mức phạt* (Điều 11. Xử phạt người điều khiển, dẫn dắt vật nuôi, điều khiển xe vật nuôi kéo vi phạm quy tắc giao thông đường bộ)

  > 2. Phạt tiền từ 400.000 đồng đến 600.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Không chấp hành hiệu lệnh, hướng dẫn của người điều khiển giao thông hoặc người kiểm soát giao thông;

- [x] `article:41/clause:4/point:e` — *thẩm quyền Trưởng Công an cấp xã* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / e) Khoản 1, khoản 2 Điều 11;

- ~~`article:41/clause:3/point:e`~~ bị loại: thẩm quyền lực lượng khác

**Nhận xét:** Giữ 2 nhãn. Phạt 400–600 nghìn đồng; Trưởng Công an cấp xã có thẩm quyền theo phạm vi chức năng, nhiệm vụ. Nếu đánh giá giới hạn tiền phạt của chức danh, cần thêm Điều 43 tương ứng; không bắt buộc với mục tiêu phân định thẩm quyền hiện tại.

---

### SC-012 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Xe tải chở đất từ công trường ra, bánh xe kéo bùn đất vương vãi ra mặt đường gây mất an toàn giao thông. Tài xế bị phạt bao nhiêu và ngoài tiền phạt còn bị buộc phải làm gì?

- [x] `article:17/clause:2/point:b` — *hành vi + mức phạt* (Điều 17. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô, máy kéo và các loại xe tương tự xe ô tô vi phạm quy định về bảo vệ môi trường khi tham gia giao thông)

  > 2. Phạt tiền từ 2.000.000 đồng đến 4.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Lôi kéo bùn, đất, cát, nguyên liệu, vật liệu hoặc chất phế thải khác ra đường bộ gây mất an toàn giao thông.

- [x] `article:47/clause:5/point:b` — *buộc thu dọn* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 5. Đối với các hành vi vi phạm quy định về sử dụng lòng đường, vỉa hè vào mục đích khác, bảo vệ môi trường, chở người vượt quá quy định được phép chở của phương tiện, vi phạm quy định về tải trọng, khổ giới hạn của phương tiện, của đường bộ vi phạm về chằng buộc vận chuyển hàng hóa quy định tại Điều 12, Điều 17, Điều 20, Điều 21, Điều 26, Điều 32, Điều 34 của Nghị định này, người điều khiển phương tiện, chủ phương tiện, đơn vị kinh doanh vận tải, dịch vụ hỗ trợ vận tải, cá nhân, tổ chức vi phạm, xếp hàng lên xe ô tô thì buộc chấm dứt hành vi vi phạm theo quy định cụ thể sau đây: / b) Thực hiện hành vi vi phạm quy định tại khoản 2, khoản 3, khoản 4 Điều 17 thì buộc thu dọn rác, chất phế thải, vật liệu, hàng hóa theo hướng dẫn của lực lượng chức năng tại nơi phát hiện vi phạm;


**Nhận xét:** Giữ 2 nhãn. Phạt 2–4 triệu đồng, buộc thu dọn tại nơi phát hiện vi phạm theo hướng dẫn lực lượng chức năng. Nên hỏi rõ nghĩa vụ chấm dứt hành vi tại chỗ; không gọi Điều 47/5/b là hình thức xử phạt bổ sung.

---

### SC-013 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một trung tâm đăng kiểm vẫn kiểm định đạt cho chiếc ô tô dù xe không đáp ứng tiêu chuẩn kỹ thuật. Trung tâm bị phạt bao nhiêu và có bị tạm mất quyền hoạt động đăng kiểm không, trong bao lâu?

- [x] `article:40/clause:4/point:a` — *hành vi + mức phạt* (Điều 40. Xử phạt các hành vi vi phạm quy định về hoạt động đăng kiểm xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới)

  > 4. Phạt tiền từ 16.000.000 đồng đến 20.000.000 đồng đối với cơ sở đăng kiểm thực hiện một trong các hành vi vi phạm sau đây: / a) Kiểm định, cấp giấy chứng nhận kiểm định cho xe cơ giới, xe máy chuyên dùng, kiểm định khí thải xe mô tô, xe gắn máy không đúng quy định, tiêu chuẩn, quy chuẩn kỹ thuật;

- [x] `article:40/clause:6/point:b` — *tước giấy chứng nhận* (Điều 40. Xử phạt các hành vi vi phạm quy định về hoạt động đăng kiểm xe cơ giới, xe máy chuyên dùng, phụ tùng xe cơ giới)

  > 6. Ngoài việc bị phạt tiền, cá nhân, tổ chức thực hiện hành vi vi phạm còn bị áp dụng hình thức xử phạt bổ sung sau đây: / b) Thực hiện hành vi quy định tại điểm a, điểm b, điểm c, điểm d, điểm g khoản 2; khoản 4 Điều này bị tước quyền sử dụng giấy chứng nhận đủ điều kiện hoạt động kiểm định xe cơ giới từ 01 tháng đến 03 tháng.


**Nhận xét:** Giữ 2 nhãn. Phạt 16–20 triệu đồng, tước quyền sử dụng giấy chứng nhận đủ điều kiện hoạt động kiểm định 1–3 tháng. Nên dùng đúng tên giấy chứng nhận thay cho “tạm mất quyền hoạt động”.

---

### SC-014 · loại R · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Tài xế lái ô tô gắn biển số giả, không do cơ quan có thẩm quyền cấp. Ngoài phạt tiền, tài xế còn bị xử lý thế nào đối với biển số và điểm giấy phép lái xe, và xe có thể bị tạm giữ không?

- [x] `article:13/clause:8/point:a` — *hành vi + mức phạt* (Điều 13. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tư xe ô tô vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 8. Phạt tiền từ 20.000.000 đồng đến 26.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển xe gắn biển số không đúng với chứng nhận đăng ký xe hoặc gắn biển số không do cơ quan có thẩm quyền cấp (kể cả rơ moóc và sơ mi rơ moóc);

- [x] `article:13/clause:10/point:a` — *tịch thu biển số* (Điều 13. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tư xe ô tô vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 10. Ngoài việc bị phạt tiền, người điều khiển xe thực hiện hành vi vi phạm còn bị áp dụng các hình thức xử phạt bổ sung sau đây: / a) Thực hiện hành vi quy định tại điểm a khoản 8 Điều này bị tịch thu biển số xe;

- [x] `article:13/clause:13/point:c` — *trừ điểm* (Điều 13. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tư xe ô tô vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 13. Ngoài việc bị áp dụng hình thức xử phạt, người điều khiển xe thực hiện hành vi vi phạm còn bị trừ điểm giấy phép lái xe như sau: / c) Thực hiện hành vi quy định tại điểm a khoản 8 Điều này bị trừ điểm giấy phép lái xe 10 điểm.

- [x] `article:48/clause:1/point:e` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / e) Điểm a khoản 4; điểm a, điểm b khoản 5; khoản 6; điểm b khoản 7; điểm a khoản 8; khoản 9 Điều 13;

- ~~`article:47/clause:3/point:a`~~ bị loại: trùng đối tượng chủ xe/lái xe, câu hỏi về tài xế

**Nhận xét:** Giữ 4 nhãn, kể cả 13/8/a là nút gốc. Tịch thu biển số, trừ 10 điểm, có thể tạm giữ xe theo điều kiện luật định. Cần nói rõ tài xế không phải chủ xe; nếu đồng thời là chủ xe, Điều 47/3/a làm thay đổi căn cứ xử phạt. Không cần thêm điều khoản chủ xe nếu đã giới hạn tình huống.

---

### SC-015 · loại F · luat_35_2024_qh15_v1

**Câu hỏi:** Khi lắp đặt tường bảo vệ, rào chắn trên đường bộ thì phải bố trí ở những vị trí nào, và nếu không đặt kèm cọc tiêu thì cần làm gì để cảnh báo người đi đường?

- [x] `article:23/clause:5/point:g` — *nguồn* (Điều 23. Lắp đặt báo hiệu đường bộ)

  > 5. Nguyên tắc lắp, đặt cọc tiêu, tường bảo vệ, đinh phản quang, tiêu phản quang, cột Km, cọc H, rào chắn, mốc lộ giới được quy định như sau: / g) Việc lắp đặt tường bảo vệ, rào chắn thực hiện theo quy định tại khoản 3 Điều 24 của Luật này.

- [x] `article:24/clause:3` — *đích: nội dung bố trí* (Điều 24. Công trình an toàn giao thông đường bộ)

  > 3. Tường bảo vệ, rào chắn, hàng rào hộ lan được bố trí tại vị trí nguy hiểm, có tác dụng ngăn ngừa các phương tiện tham gia giao thông đường bộ lao ra khỏi phần đường xe chạy khi gặp sự cố không kiểm soát được phương tiện. / Trường hợp không đồng thời bố trí cọc tiêu thì trên tường bảo vệ, hàng rào hộ lan phải được gắn tiêu phản quang hoặc sơn phản quang để cảnh báo cho người tham gia giao thông đường bộ về vị trí nguy hiểm và chỉ dẫn người tham gia giao thông đường bộ đi đúng theo hướng của phần đường xe chạy;


**Nhận xét:** Giữ 2 nhãn nguồn–đích theo tiêu chí F. Bố trí tại vị trí nguy hiểm; nếu không bố trí cọc tiêu thì gắn tiêu phản quang hoặc sơn phản quang trên tường bảo vệ, hàng rào hộ lan. Sửa câu hỏi để không mở rộng nghĩa vụ phản quang sang mọi loại rào chắn.

---

### SC-016 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Trưởng phòng Cảnh sát giao thông Công an tỉnh có được áp dụng biện pháp buộc tái xuất phương tiện khỏi Việt Nam đối với vi phạm giao thông đường bộ không?

- [x] `article:43/clause:4/point:đ` — *nguồn: quyền áp dụng biện pháp, trừ hai biện pháp* (Điều 43. Thẩm quyền xử phạt của Công an nhân dân)

  > 4. Trưởng Công an cấp huyện; Trưởng phòng nghiệp vụ thuộc Cục Cảnh sát giao thông; Trưởng phòng nghiệp vụ thuộc Cục Cảnh sát quản lý hành chính về trật tự xã hội; Trưởng phòng Công an cấp tỉnh bao gồm: Trưởng phòng Cảnh sát quản lý hành chính về trật tự xã hội, Trưởng phòng Cảnh sát giao thông, Trưởng phòng Cảnh sát cơ động, Trung đoàn trưởng Trung đoàn Cảnh sát cơ động có quyền: / đ) Áp dụng biện pháp khắc phục hậu quả quy định tại khoản 3 Điều 3 (trừ điểm c, điểm d khoản 3 Điều 3) của Nghị định này.

- [x] `article:3/clause:3/point:c` — *đích: buộc tái xuất* (Điều 3. Hình thức xử phạt vi phạm hành chính, biện pháp khắc phục hậu quả; thu hồi giấy phép, chứng chỉ hành nghề)

  > 3. Các biện pháp khắc phục hậu quả vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ bao gồm: / c) Buộc tái xuất phương tiện khỏi Việt Nam;

- ~~`article:3/clause:3/point:d`~~ bị loại: biện pháp bị loại trừ khác, không cần cho câu hỏi

**Nhận xét:** Giữ 2 nhãn. Đáp án không có thẩm quyền áp dụng biện pháp này theo bản gốc: 43/4/đ loại trừ 3/3/c và d; chỉ c cần thiết. Câu hỏi không mơ hồ đáng kể; nên dùng “Công an cấp tỉnh” và “biện pháp khắc phục hậu quả”.

---

### SC-017 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Chủ xe tự mình lái chiếc ô tô tải có kích thước thùng xe không đúng thông số kỹ thuật ghi trong giấy chứng nhận kiểm định. Người này bị xử phạt theo mức dành cho người lái xe hay cho chủ xe, và mức phạt là bao nhiêu?

- [x] `article:47/clause:3/point:e` — *nguồn: nguyên tắc chủ xe trực tiếp lái* (Điều 47. Thủ tục xử phạt, nguyên tắc xử phạt đối với chủ phương tiện, người điều khiển phương tiện vi phạm quy định liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 3. Đối với những hành vi vi phạm mà cùng được quy định tại các điều khác nhau của Chương II của Nghị định này, trong trường hợp đối tượng vi phạm trùng nhau thì xử phạt như sau: / e) Các hành vi vi phạm quy định về kích thước thùng xe, khoang chở hành lý (hầm xe), lắp thêm hoặc tháo bớt ghế, giường nằm trên xe ô tô quy định tại Điều 13 (điểm d khoản 3, điểm b khoản 4) và các hành vi vi phạm tương ứng quy định tại Điều 32 (điểm d khoản 11, điểm h khoản 14), trong trường hợp chủ phương tiện là người trực tiếp điều khiển phương tiện thì bị xử phạt theo quy định tại các điểm, khoản tương ứng của Điều 32 của Nghị định này;

- [x] `article:13/clause:4/point:b` — *đích: hành vi của người lái* (Điều 13. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe ô tô (bao gồm cả rơ moóc hoặc sơ mi rơ moóc được kéo theo), xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ và các loại xe tương tư xe ô tô vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 4. Phạt tiền từ 2.000.000 đồng đến 3.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / b) Điều khiển xe ô tô tải (kể cả rơ moóc và sơ mi rơ moóc) có kích thước thùng xe không đúng với thông số kỹ thuật được ghi trong giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường của xe;

- [x] `article:32/clause:14/point:h` — *hành vi tương ứng của chủ xe, mức phạt áp dụng* (Điều 32. Xử phạt, trừ điểm giấy phép lái xe đối với chủ phương tiện vi phạm quy định liên quan đến giao thông đường bộ)

  > 14. Phạt tiền từ 28.000.000 đồng đến 30.000.000 đồng đối với cá nhân, từ 56.000.000 đồng đến 60.000.000 đồng đối với tổ chức là chủ xe ô tô, xe chở người bốn bánh có gắn động cơ, xe chở hàng bốn bánh có gắn động cơ, xe máy chuyên dùng và các loại xe tương tự xe ô tô thực hiện một trong các hành vi vi phạm sau đây: / h) Đưa xe ô tô tải (kể cả rơ moóc và sơ mi rơ moóc) có kích thước thùng xe không đúng với thông số kỹ thuật được ghi trong giấy chứng nhận kiểm định an toàn kỹ thuật và bảo vệ môi trường của xe tham gia giao thông;


**Nhận xét:** Giữ cả 3 nhãn vì đây là F: nguồn 47/3/e và hai đích tương ứng. Phạt theo chủ xe, cá nhân 28–30 triệu đồng; không áp dụng mức 2–3 triệu dành cho lái xe. Thêm “một cá nhân là chủ xe” vào câu hỏi. 13/4/b không phải hard negative vì là đích dẫn chiếu có liên quan. Nếu hỏi thêm điểm GPLX, cần 32/21/a.

---

### SC-018 · loại F · luat_36_2024_qh15_v1

**Câu hỏi:** Nếu ngân sách nhà nước đã hỗ trợ đầy đủ cho nạn nhân một vụ tai nạn giao thông thì quỹ giảm thiểu thiệt hại do tai nạn đường bộ có còn được chi tiền hỗ trợ gia đình nạn nhân nữa không?

- [x] `article:85/clause:4/point:c` — *nguồn: nguyên tắc chi* (Điều 85. Quỹ giảm thiểu thiệt hại tai nạn giao thông đường bộ)

  > 4. Nguyên tắc hoạt động của Quỹ giảm thiểu thiệt hại tai nạn giao thông đường bộ: / c) Chỉ được chi hỗ trợ cho các hoạt động quy định tại khoản 3 Điều này khi ngân sách nhà nước chưa chi hoặc chi chưa đáp ứng yêu cầu.

- [x] `article:85/clause:3` — *đích: các khoản được chi* (Điều 85. Quỹ giảm thiểu thiệt hại tai nạn giao thông đường bộ)

  > 3. Quỹ giảm thiểu thiệt hại tai nạn giao thông đường bộ được chi cho các hoạt động sau đây: / a) Hỗ trợ nạn nhân, gia đình nạn nhân do tai nạn giao thông đường bộ gây ra; tổ chức, cá nhân giúp đỡ, cứu chữa, đưa người bị tai nạn giao thông đường bộ đi cấp cứu; / b) Hỗ trợ cho tổ chức, cá nhân tham gia tuyên truyền giảm thiểu thiệt hại tai nạn giao thông đường bộ mà không được Nhà nước bảo đảm kinh phí.


**Nhận xét:** Giữ 2 nhãn, nhưng câu hỏi hiện chưa đủ điều kiện để trả lời không. Ngân sách hỗ trợ đầy đủ nạn nhân chưa chắc đã đáp ứng nhu cầu hỗ trợ gia đình. Sửa thành “Nếu ngân sách nhà nước đã chi đáp ứng đầy đủ nhu cầu hỗ trợ cả nạn nhân và gia đình nạn nhân thì Quỹ có còn được chi hỗ trợ cho cùng hoạt động đó không?”. Đáp án không.

---

### SC-019 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Một cửa hàng treo biển quảng cáo che khuất biển báo hiệu đường bộ. Chủ cửa hàng (cá nhân) bị phạt bao nhiêu và Trưởng Công an xã có thẩm quyền xử phạt không?

- [x] `article:41/clause:4/point:g` — *nguồn: thẩm quyền* (Điều 41. Phân định thẩm quyền xử phạt vi phạm hành chính về trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ)

  > 4. Trưởng Công an cấp xã, Trưởng đồn Công an, Trưởng trạm Công an cửa khẩu, khu chế xuất trong phạm vi chức năng, nhiệm vụ được giao có liên quan đến trật tự, an toàn giao thông trong lĩnh vực giao thông đường bộ có thẩm quyền xử phạt đối với các hành vi vi phạm quy định tại các điểm, khoản, điều của Nghị định này như sau: / g) Khoản 1; khoản 2; khoản 3; khoản 5; điểm c, điểm d khoản 6 Điều 12;

- [x] `article:12/clause:3` — *đích: hành vi + mức phạt* (Điều 12. Xử phạt, trừ điểm giấy phép lái xe các hành vi vi phạm khác về quy tắc giao thông đường bộ; sử dụng lòng đường, vỉa hè vào mục đích khác)

  > 3. Phạt tiền từ 250.000 đồng đến 350.000 đồng đối với cá nhân, từ 500.000 đồng đến 700.000 đồng đối với tổ chức để vật che khuất biển báo hiệu đường bộ, đèn tín hiệu giao thông.


**Nhận xét:** Giữ 2 nhãn nguồn–đích. Phạt 250–350 nghìn đồng đối với cá nhân; Trưởng Công an cấp xã có thẩm quyền trong phạm vi chức năng, nhiệm vụ. Không cần thêm biện pháp khắc phục nếu câu hỏi không yêu cầu.

---

### SC-020 · loại F · nghi_dinh_151_2024_nd_cp

**Câu hỏi:** Dữ liệu về tài xế như số bằng lái, chứng chỉ bồi dưỡng kiến thức pháp luật giao thông và kết quả khám sức khỏe được lấy từ những cơ sở dữ liệu nào để đưa vào hệ thống dữ liệu trật tự an toàn giao thông?

- [x] `article:12/clause:3` — *nguồn* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 3. Thông tin quy định tại khoản 7 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu quy định tại điểm a, điểm đ khoản 1; điểm a, điểm b khoản 2 Điều này; / b) Cơ sở dữ liệu về sức khỏe của người lái xe, người điều khiển xe máy chuyên dùng do Bộ Y tế xây dựng, quản lý.

- [x] `article:12/clause:1/point:a` — *đích* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu quốc gia về dân cư; 

- [x] `article:12/clause:1/point:đ` — *đích* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 1. Thông tin quy định tại khoản 1, khoản 2, khoản 3, khoản 4, khoản 5 Điều 11 của Nghị định này được thu thập từ: / đ) Cơ sở dữ liệu khác có liên quan đến trật tự, an toàn giao thông đường bộ.

- [x] `article:12/clause:2/point:a` — *đích* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 2. Thông tin quy định tại khoản 6 Điều 11 của Nghị định này được thu thập từ: / a) Cơ sở dữ liệu về đào tạo, sát hạch cấp giấy phép lái xe, chứng chỉ bồi dưỡng kiến thức pháp luật về trật tự, an toàn giao thông đường bộ do Bộ Giao thông vận tải xây dựng, quản lý;

- [x] `article:12/clause:2/point:b` — *đích* (Điều 12. Thu thập thông tin trong Cơ sở dữ liệu về trật tự, an toàn giao thông đường bộ)

  > 2. Thông tin quy định tại khoản 6 Điều 11 của Nghị định này được thu thập từ: / b) Cơ sở dữ liệu về đào tạo, sát hạch cấp giấy phép lái xe, chứng chỉ bồi dưỡng kiến thức pháp luật về trật tự, an toàn giao thông đường bộ trong Công an nhân dân do Bộ Công an xây dựng, quản lý;


**Nhận xét:** Giữ 5 nhãn hiện tại; đề nghị thêm `article:11/clause:7` để xác định nhóm thông tin người lái xe mà 12/3 dẫn chiếu. Nếu node khoản có các node điểm riêng, kiểm tra ID thực tế và chọn các điểm liên quan theo schema. Câu hỏi nên hỏi các nguồn thu thập nhóm thông tin tại khoản 7 Điều 11, không ngụ ý từng trường dữ liệu đều lấy từ mọi nguồn. Đáp án gồm các nguồn tại 12/3 và bốn đích dẫn chiếu.

---

### SC-021 · loại F · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Người đi xe máy gắn biển số tự làm, không phải biển do cơ quan đăng ký cấp, thì bị phạt bao nhiêu, và cảnh sát có được giữ xe lại trước khi ra quyết định xử phạt không?

- [x] `article:14/clause:3/point:a` — *hành vi + mức phạt* (Điều 14. Xử phạt, trừ điểm giấy phép lái xe của người điều khiển xe mô tô, xe gắn máy, các loại xe tương tự xe mô tô và các loại xe tương tự xe gắn máy vi phạm quy định về điều kiện của phương tiện khi tham gia giao thông)

  > 3. Phạt tiền từ 4.000.000 đồng đến 6.000.000 đồng đối với một trong các hành vi vi phạm sau đây: / a) Điều khiển xe không gắn biển số (đối với loại xe có quy định phải gắn biển số); gắn biển số không đúng với chứng nhận đăng ký xe hoặc gắn biển số không do cơ quan có thẩm quyền cấp;

- [x] `article:48/clause:1/point:g` — *tạm giữ phương tiện* (Điều 48. Tạm giữ phương tiện, giấy tờ có liên quan đến người điều khiển và phương tiện vi phạm)

  > 1. Để ngăn chặn ngay hành vi vi phạm hành chính, người có thẩm quyền được phép tạm giữ phương tiện trước khi ra quyết định xử phạt theo quy định tại điểm b khoản 1, khoản 2, khoản 8 Điều 125 của Luật Xử lý vi phạm hành chính đối với những hành vi vi phạm được quy định tại các điều, khoản, điểm sau đây của Nghị định này: / g) Điểm a, điểm b khoản 2; điểm a khoản 3; khoản 4 Điều 14;


**Nhận xét:** Giữ 2 nhãn. Phạt 4–6 triệu đồng; người có thẩm quyền có thể tạm giữ xe để ngăn chặn vi phạm. Nút nguồn dẫn chiếu xuôi là 48/1/g, đích là 14/3/a; điều chỉnh metadata vai trò nếu cần. Nên nêu rõ xe thuộc loại phải gắn biển số và tài xế không đồng thời là chủ xe để tránh 47/3/a.

---

### SC-022 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Một công ty vận tải nhận hợp đồng đưa đón học sinh bằng xe ô tô cho trường học thì phải đáp ứng những quy định nào?

- [x] `article:70/clause:2/point:b` — *quy định* (Điều 70. Hoạt động vận tải đưa đón trẻ em mầm non, học sinh bằng xe ô tô)

  > 2. Hoạt động vận tải đưa đón trẻ em mầm non, học sinh bằng xe ô tô do cơ sở giáo dục tự tổ chức hoặc do đơn vị kinh doanh vận tải thực hiện và được quy định như sau: / b) Trường hợp đơn vị kinh doanh vận tải thực hiện đưa đón trẻ em mầm non, học sinh bằng xe ô tô phải đáp ứng quy định về hoạt động kinh doanh vận tải bằng xe ô tô.


**Nhận xét:** Giữ nhãn sau khi thu hẹp câu hỏi. Đề xuất: “Theo Luật Đường bộ, đơn vị kinh doanh vận tải đưa đón học sinh bằng ô tô phải đáp ứng quy định chung về loại hoạt động kinh doanh nào?”. Đáp án: hoạt động kinh doanh vận tải bằng ô tô. Nếu giữ câu hỏi rộng, còn phải xét Điều 46 Luật 36 và các quy định liên quan, không còn là S.

---

### SC-023 · loại S · luat_36_2024_qh15_v1

**Câu hỏi:** Khi đến chỗ đường bộ giao cắt đường sắt mà đèn đỏ nhấp nháy và chuông đang kêu, người lái xe phải dừng lại ở đâu?

- [x] `article:24/clause:1` — *quy định* (Điều 24. Giao thông tại đường ngang, cầu chung đường sắt)

  > 1. Khi có hiệu lệnh của nhân viên gác chắn, đèn đỏ sáng nhấp nháy, chuông kêu, chắn đường bộ đang dịch chuyển hoặc đã đóng, người tham gia giao thông đường bộ phải dừng lại về bên phải đường của mình, trước vạch dừng xe. 


**Nhận xét:** Giữ 1 nhãn. Dừng về bên phải đường của mình, trước vạch dừng xe.

---

### SC-024 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Nhà xe kinh doanh vận tải hành khách có bắt buộc phải giảm giá vé cho người khuyết tật hay người cao tuổi không?

- [x] `article:58/clause:2/point:đ` — *quy định* (Điều 58. Quyền và nghĩa vụ của đơn vị kinh doanh vận tải hành khách bằng xe ô tô)

  > 2. Đơn vị kinh doanh vận tải hành khách bằng xe ô tô có các nghĩa vụ sau đây: / đ) Thực hiện việc miễn giảm giá vé đối với người cao tuổi, người khuyết tật và các đối tượng chính sách khác theo quy định của pháp luật;


**Nhận xét:** Giữ 1 nhãn. Có nghĩa vụ miễn, giảm giá vé theo quy định pháp luật; không suy ra mọi đối tượng hoặc mọi chuyến xe đều được giảm cùng một mức. Câu hỏi chỉ hỏi nghĩa vụ chung.

---

### SC-025 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Ngoài biển báo, đơn vị quản lý đường cao tốc có thể thông báo thông tin thay đổi về giao thông cho người đi đường qua những kênh nào?

- [x] `article:54/clause:4/point:d` — *quy định* (Điều 54. Thông tin phục vụ quản lý, sử dụng, vận hành, khai thác đường cao tốc)

  > 4. Hình thức hiển thị thông tin thay đổi phục vụ người tham gia giao thông đường bộ được quy định như sau: / d) Thông tin do người quản lý, sử dụng đường cao tốc cung cấp theo hình thức trực tiếp, điện thoại, thư điện tử và các nền tảng mạng công nghệ thông tin cho người tham gia giao thông đường bộ và các đối tượng liên quan.


**Nhận xét:** Giữ 1 nhãn sau khi thu hẹp câu hỏi: “Người quản lý, sử dụng đường cao tốc cung cấp thông tin thay đổi cho người tham gia giao thông qua những hình thức nào?”. Đáp án: trực tiếp, điện thoại, thư điện tử, nền tảng mạng CNTT. Bỏ “ngoài biển báo” để tránh mở rộng sang các điểm khác của khoản 4.

---

### SC-026 · loại S · nghi_dinh_168_2024_nd_cp

**Câu hỏi:** Thanh tra viên giao thông đang làm nhiệm vụ được tự mình tịch thu phương tiện dùng để vi phạm có giá trị tối đa bao nhiêu?

- [x] `article:44/clause:1/point:c` — *quy định* (Điều 44. Thẩm quyền xử phạt của Thanh tra chuyên ngành)

  > 1. Thanh tra viên, người được giao thực hiện nhiệm vụ thanh tra chuyên ngành đang thi hành công vụ có quyền: / c) Tịch thu tang vật, phương tiện được sử dụng để vi phạm hành chính có giá trị không vượt quá 1.000.000 đồng;


**Nhận xét:** Giữ 1 nhãn theo bản gốc. Giá trị tối đa 1 triệu đồng. Dùng đúng chức danh thanh tra viên/người được giao thực hiện nhiệm vụ thanh tra chuyên ngành đang thi hành công vụ; không mặc định còn đúng với pháp luật hiện hành.

---

### SC-027 · loại S · nghi_dinh_151_2024_nd_cp

**Câu hỏi:** Ô tô chạy qua đoạn đường đã xuống cấp, mặt đường hư hỏng thì có phải áp dụng các biện pháp bảo đảm an toàn khi lưu hành không?

- [x] `article:31/clause:1/point:c` — *quy định* (Điều 31. Hỗ trợ lái xe, cảnh báo cho người, phương tiện tham gia giao thông đường bộ và thực hiện các biện pháp bảo đảm an toàn giao thông đường bộ trong trường hợp cần thiết đối với xe quá khổ giới hạn, xe quá tải trọng, xe bánh xích, xe vận chuyển hàng siêu trường, siêu trọng lưu hành trên đường bộ)

  > 1. Trường hợp phải thực hiện biện pháp bảo đảm an toàn giao thông đường bộ bao gồm: / c) Khi lưu hành xe trên các đoạn đường đang bị hư hỏng, xuống cấp, sự cố bất khả kháng.


**Nhận xét:** Giữ nhãn có điều kiện, bắt buộc sửa đối tượng. Điều 31 không áp dụng chung cho mọi ô tô. Sửa: “Xe ô tô vận chuyển hàng siêu trường, siêu trọng khi lưu hành qua đoạn đường đang bị hư hỏng, xuống cấp có phải thực hiện biện pháp bảo đảm an toàn giao thông đường bộ không?”. Đáp án có.

---

### SC-028 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Bộ nào chịu trách nhiệm tham mưu cho Chính phủ trong việc quản lý nhà nước đối với lĩnh vực đường bộ?

- [x] `article:82/clause:2` — *quy định* (Điều 82. Trách nhiệm quản lý nhà nước về hoạt động đường bộ)

  > 	2. Bộ Giao thông vận tải là cơ quan chịu trách nhiệm giúp Chính phủ thực hiện quản lý nhà nước về hoạt động đường bộ.


**Nhận xét:** Giữ 1 nhãn theo Luật 35 bản gốc. Sửa: “Theo Luật Đường bộ số 35/2024/QH15 bản gốc, bộ nào chịu trách nhiệm giúp Chính phủ thực hiện quản lý nhà nước về hoạt động đường bộ?”. Đáp án Bộ GTVT. Không thêm Luật 36 Điều 87/2: điều này nói về trật tự, an toàn giao thông đường bộ, thuộc Bộ Công an. Có thể dùng làm hard negative. Không dùng đáp án bản gốc làm đáp án hiện hành nếu corpus có phiên bản sửa đổi.

---

### SC-029 · loại S · luat_35_2024_qh15_v1

**Câu hỏi:** Khi gửi hàng qua nhà xe, ai có trách nhiệm kiểm tra hàng và tờ khai gửi hàng được lập thành mấy bản?

- [x] `article:68/clause:4` — *quy định* (Điều 68. Hàng hoá ký gửi)

  > 4. Đơn vị kinh doanh vận tải có trách nhiệm kiểm tra hàng hoá ký gửi theo tờ khai gửi hàng hoá và xác nhận vào tờ khai gửi hàng hoá. Tờ khai gửi hàng hoá được lập thành 02 bản, mỗi bên giữ một bản.


**Nhận xét:** Giữ 1 nhãn. Đơn vị kinh doanh vận tải kiểm tra và xác nhận vào tờ khai; lập 2 bản, mỗi bên giữ 1 bản.

---


## Nguồn đối chiếu

- [Nghị định 168/2024/NĐ-CP – toàn văn bản gốc, Cổng TTĐT Chính phủ](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-168-2024-nd-cp-quy-dinh-xu-phat-vi-pham-hanh-chinh-ve-trat-tu-atgt-duong-bo-119241231164556785.htm)
- [Nghị định 151/2024/NĐ-CP – Cổng TTĐT Chính phủ](https://vanban.chinhphu.vn/?docid=211956&pageid=27160)
- [Luật 35/2024/QH15 – CSDL quốc gia về VBPL](https://vbpl.moj.gov.vn/bogiaothong/Pages/vbpq-toanvan.aspx?ItemID=172475)
- [Luật 36/2024/QH15 – toàn văn, Cổng TTĐT Chính phủ](https://xaydungchinhsach.chinhphu.vn/toan-van-luat-trat-tu-an-toan-giao-thong-duong-bo-119240909105718285.htm)
