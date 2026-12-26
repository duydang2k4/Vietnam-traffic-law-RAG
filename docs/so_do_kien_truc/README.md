# Sơ đồ kiến trúc bốn hệ thống truy hồi

Thư mục này có sơ đồ khối của bốn hệ thống được so sánh trong đồ án. Mỗi sơ đồ vẽ đúng cấu hình đã chạy trên bộ test cuối cùng (122 câu, xem [../thesis_results/bo_test_122/bao_cao.md](../thesis_results/bo_test_122/bao_cao.md)).

| Hệ thống | Khóa cấu hình trong kết quả | Vai trò |
|---|---|---|
| Naive 100 từ | `legal_kg\|naive100w\|dense\|base` | Baseline tham chiếu, không dùng cấu trúc văn bản |
| StrucChunk | `strucchunk\|article\|hybrid\|plain` | Baseline: chunk theo cấu trúc, cấu hình chính của bài báo gốc |
| Legal KG | `legal_kg\|point\|dense\|combined` | Baseline: đồ thị tri thức pháp lý, mở rộng một bước |
| StrucKG | `struckg\|point\|full` | Phương pháp đề xuất |

Quy ước màu dùng chung cho mọi sơ đồ và biểu đồ kết quả: vàng là Naive 100 từ, xanh lục là StrucChunk, cam là Legal KG, xanh dương là StrucKG. Ô có viền màu là bước đặc trưng của hệ thống đó. Ô xám là bước dùng chung hoặc giống các hệ thống khác. Ô viền đứt là bước không có, hoặc chỉ chạy khi thỏa điều kiện.

## Bản dùng cho báo cáo LaTeX

Bản chính để đưa vào luận văn nằm trong [latex/](latex/), vẽ bằng TikZ. Vì hình được vẽ ngay trong tài liệu, chữ trong hình dùng đúng font và cỡ chữ của thân bài, và vẫn là hình vector khi in.

| File | Nội dung |
|---|---|
| `kieu_so_do.tex` | Màu và kiểu khối dùng chung; nạp một lần trong preamble |
| `so_do_0_tien_xu_ly_chung.tex` … `so_do_5_struckg_mo_rong_nguoc.tex` | Mỗi file một `tikzpicture` |
| `bang_so_sanh_bon_kien_truc.tex` | Bảng so sánh bốn kiến trúc (thay cho sơ đồ 6) |
| `xem_truoc.tex` | Tài liệu mẫu ghép tất cả, kèm chú thích hình; biên dịch để xem trước |

Luận văn trong `thesis/` dùng bản sao của các tệp này ở `thesis/Hinh_ve/kien_truc/`. Sau khi sửa tệp ở đây, chạy `python -m scripts.sync_thesis_assets` để chép sang (xem [thesis/README.md](../../thesis/README.md)). Cách đưa vào một tài liệu LaTeX khác (đường dẫn tùy nơi đặt thư mục):

```latex
% preamble
\usepackage{tikz}
\usepackage{booktabs,array}   % cho bảng so sánh
\input{so_do_kien_truc/latex/kieu_so_do}

% thân bài
\begin{figure}[htbp]
  \centering
  \input{so_do_kien_truc/latex/so_do_4_struckg}
  \caption{Kiến trúc StrucKG (đề xuất). ...}
  \label{fig:kt-struckg}
\end{figure}
```

Chú thích mẫu cho từng hình nằm trong `xem_truoc.tex`. Hình rộng khoảng 14,5 cm, vừa khổ A4 lề trái 3,5 cm, lề phải 2 cm. Quy ước ký hiệu:
- hình trụ là dữ liệu hoặc chỉ mục;
- hình chữ nhật là bước xử lý;
- khối bo tròn là đầu vào hoặc đầu ra;
- viền màu dày là bước đặc trưng của hệ thống đó;
- nét đứt là bước không có.

Vì viền dày khác viền mảnh và nét đứt khác nét liền, in đen trắng vẫn đọc được.

Mọi sơ đồ vẽ theo kiểu bài báo, với các kiểu tiền tố `bb` trong `kieu_so_do.tex`:
- khối gọn, gồm tên in đậm và một dòng chi tiết cỡ nhỏ, còn phần giải thích nằm ở chú thích và thân bài;
- bố cục theo lưới năm cột, chỉ mục đặt ngay trên bước dùng nó;
- vùng nền nhạt có tiêu đề cho từng giai đoạn hoặc từng nhóm nhãn;
- mỗi hình có chú giải màu.

Sơ đồ 1–4 có cùng khung (ngoại tuyến ở trên; trực tuyến ở dưới với ba bước đánh số 1–3 là truy hồi, mở rộng, ghép ngữ cảnh), nên có thể đặt cạnh nhau để so sánh. Sơ đồ 1–3 tô màu của từng hệ thống cho thành phần đặc trưng, còn sơ đồ 4, 5 dùng xanh dương cho thành phần mới.

## Bản xem nhanh (PNG/SVG/PDF)

Các ảnh PNG/SVG/PDF bên dưới được vẽ bằng matplotlib, chỉ để xem nhanh trên GitHub hoặc VS Code. Nội dung giống bản TikZ, nhưng font không khớp luận văn. Cách vẽ lại:

```
python -m scripts.evaluation.make_architecture_diagrams
```

## Sơ đồ 0. Tiền xử lý chung

![Tiền xử lý chung](so_do_0_tien_xu_ly_chung.png)

Cả bốn hệ thống dùng chung một bước trích xuất. `legal_extractor` đọc các văn bản .docx gồm Luật 35/2024, Luật 36/2024, NĐ 151/2024, NĐ 168/2024, NĐ 94/2026, TT 38/2024, TT 65/2024 và phụ lục. Từ đó nó dựng cây Phần/Chương/Mục/Điều/Khoản/Điểm và phân giải các dẫn chiếu nội bộ. Dẫn chiếu được phân giải bằng luật; ca mơ hồ mới cần Gemini. Kết quả được ghi vào `data/extracted/*/document.json`.

Từ cùng `document.json`, mỗi hệ thống tự cắt đơn vị và dựng chỉ mục riêng:

- Naive 100 từ cắt cửa sổ khoảng 100 từ.
- StrucChunk cắt chunk theo Điều.
- Legal KG dựng đồ thị. StrucKG dùng lại đồ thị này.
- StrucKG có thêm một chỉ mục dẫn chiếu ngược, trong đó mỗi cạnh mang một nhãn.

Bộ mã hóa là như nhau ở mọi hệ thống: dense dùng BGE-M3 (revision cố định 5617a9f6) với FAISS, BM25 dùng bm25s.

**Ý nghĩa:** khác biệt kết quả giữa các hệ thống không đến từ chất lượng trích xuất hay mô hình nhúng. Nó chỉ đến từ cách chia đơn vị, cách truy hồi và cách mở rộng.

## Sơ đồ 1. Naive 100 từ

![Naive 100 từ](so_do_1_naive_100_tu.png)

Văn bản được cắt thành các cửa sổ liên tiếp khoảng 100 từ. Chỉ cắt giữa hai câu, không cắt giữa câu. Ranh giới Điều/Khoản bị bỏ qua, nên một chunk có thể nối cuối Điều này với đầu Điều sau. Câu hỏi được truy hồi dense (BGE-M3) lấy 30 chunk, không mở rộng. Ngữ cảnh được ghép theo thứ hạng tới hết ngân sách 1000 từ.

**Ý nghĩa:** đây là mức sàn, cho thấy một RAG không biết gì về cấu trúc văn bản luật đạt được tới đâu. Mọi hệ thống khác phải vượt mức này mới chứng tỏ cấu trúc có ích.

## Sơ đồ 2. StrucChunk

![StrucChunk](so_do_2_strucchunk.png)

Mỗi chunk là một Điều. Điều dài được tách theo độ dài (512 token, chồng lấn 15%). Đầu chunk có breadcrumb `[văn bản > chương > Điều N: tiêu đề]`. Cuối chunk có tối đa 3 trích đoạn, mỗi trích đoạn 200 ký tự, lấy từ các điều khoản mà Điều đó dẫn chiếu tới. Truy hồi là hybrid: BM25 và dense mỗi bên lấy 2 × top-k ứng viên, rồi hợp nhất bằng Reciprocal Rank Fusion (k = 60).

StrucChunk không mở rộng sau khi truy hồi. Thông tin dẫn chiếu đã nằm sẵn trong chunk, nhưng chỉ là trích đoạn ngắn, không phải toàn văn đích.

**Ý nghĩa:** hệ thống này đại diện cho hướng "đưa cấu trúc vào chunk". Đơn vị cấp Điều khá lớn nên tốn ngân sách từ. Nếu đáp án nằm ở điều khoản khác, ví dụ mức phạt bổ sung hay tạm giữ phương tiện, thì nó chỉ có khi chính điều khoản đó cũng được truy hồi.

## Sơ đồ 3. Legal KG

![Legal KG](so_do_3_legal_kg.png)

Văn bản được biểu diễn thành đồ thị:

- Nút là điều, khoản, điểm và câu.
- Cạnh `has_*` nối cha với con.
- Cạnh `cites_*` nối nguồn dẫn chiếu với đích.

Đơn vị truy hồi là điểm. Khoản không có điểm thì dùng chính khoản đó. Mỗi điểm đi kèm câu dẫn của khoản chứa nó, nơi thường ghi mức phạt. Truy hồi dense lấy 30 đơn vị. Sau đó mỗi đơn vị được mở rộng một bước theo chế độ `combined`: nạp nút cha (khoản/điều chứa đơn vị) và các đích mà đơn vị dẫn chiếu tới (chiều xuôi).

**Ý nghĩa:** đơn vị nhỏ giúp tiết kiệm ngân sách, và đồ thị cho phép lấy thêm điều khoản liên quan. Nhưng mở rộng chỉ đi theo chiều xuôi. Legal KG nạp được "điều mà đơn vị này nhắc tới". Nó không nạp được "điều nhắc tới đơn vị này", trong khi đó lại là chỗ văn bản xử phạt thường ghi hình thức phạt bổ sung, biện pháp khắc phục và tạm giữ.

## Sơ đồ 4. StrucKG (đề xuất)

![StrucKG](so_do_4_struckg.png)

StrucKG dùng lại corpus cấp điểm và đồ thị của Legal KG. Nó khác Legal KG ở ba chỗ:

1. **Nhúng có breadcrumb.** Văn bản đem nhúng là breadcrumb kiểu StrucChunk `[văn bản > chương > Điều N > khoản > điểm]` cộng văn bản đơn vị. Chỉ văn bản nhúng thay đổi; văn bản đưa vào ngữ cảnh và BM25 giữ nguyên.
2. **Truy hồi hybrid.** BM25 kết hợp dense, hợp nhất bằng RRF k = 60, giống StrucChunk.
3. **Mở rộng hai chiều.** Thứ tự như sau:
   1. Mở rộng ngược theo chỉ mục dẫn chiếu ngược, có lọc theo nhãn cạnh (chi tiết ở sơ đồ 5).
   2. Từ cạnh `aggravation` đi thêm một bước tới hệ quả và biện pháp ngăn chặn.
   3. Mở rộng xuôi tới đích của `cites_*`, như Legal KG.

   Mở rộng lên cha bị tắt: cha tốn ngân sách, và bật nó làm coverage@1000w trên dev giảm từ 0.941 xuống 0.933.

Lưu ý khi đọc kết quả: ablation cho thấy bỏ riêng mở rộng xuôi lại tăng nhẹ coverage (+0.019 trên test, 0.941 → 0.955 trên dev). Cấu hình chính vẫn giữ mở rộng xuôi vì đã chốt trước khi chạy test. Xem mục ablation trong báo cáo kết quả.

Ghép ngữ cảnh theo cùng quy tắc với các hệ thống khác: lấy theo thứ hạng tới hết 1000 từ, và phần mở rộng chỉ được thêm sau đơn vị gốc của nó.

**Ý nghĩa:** mở rộng ngược là đóng góp chính. Ablation trên test cho thấy bỏ mở rộng ngược làm coverage@1000w giảm 0.110 (0.901 → 0.791), mức giảm lớn nhất trong các thành phần. Các biến thể còn lại chỉ lệch trong khoảng ±0.02.

## Sơ đồ 5. Chi tiết mở rộng ngược theo nhãn cạnh

![Mở rộng ngược](so_do_5_struckg_mo_rong_nguoc.png)

Đây là sơ đồ minh họa, không phải một câu hỏi cụ thể. Mỗi dẫn chiếu nội bộ `nguồn → đích` được gán một trong 8 nhãn, theo vai trò của quy định nguồn (`scripts/struckg/edges.py`). Nhãn được gán bằng luật trên tiêu đề điều, câu dẫn của khoản và đoạn văn ngay trước dẫn chiếu, không dùng nhãn câu hỏi. Khi đơn vị được truy hồi là đích, nhãn quyết định có nạp nguồn hay không:

| Nhãn | Quy định nguồn thường là | Mở rộng ngược |
|---|---|---|
| consequence | "Ngoài việc bị phạt tiền… còn bị…", "Tịch thu…", "Tước quyền…", "… thì buộc…" | Luôn |
| preventive | Điều "Tạm giữ phương tiện…", "Để ngăn chặn ngay…" | Luôn |
| aggravation | Khoản phạt tiền có "gây tai nạn" hoặc "tái phạm" | Luôn, và đi thêm bước 2 tới consequence/preventive của khoản đó |
| other | Không khớp luật nào | Luôn |
| competence | Thẩm quyền xử phạt / lập biên bản | Chỉ khi câu hỏi hỏi về thẩm quyền |
| owner | "Giao phương tiện hoặc để cho…" | Chỉ khi câu hỏi nói về chủ xe |
| procedure | Thủ tục / nguyên tắc xử phạt | Không |
| exception | "trừ…", "không áp dụng đối với…" ngay trước dẫn chiếu | Không |

**Ý nghĩa:** không phải mọi quy định trỏ tới một hành vi đều giúp trả lời câu hỏi về hành vi đó. Thủ tục và loại trừ thường chỉ chiếm chỗ trong ngân sách. Lọc theo nhãn giữ lại phần mang hậu quả pháp lý và bỏ phần nhiễu. Nhóm `xu_phat` (câu hỏi có nguồn nằm trong điều "Xử phạt…" của NĐ 168) là nơi StrucKG hơn Legal KG nhiều nhất: +0.217 coverage@1000w.

## Sơ đồ 6. So sánh bốn kiến trúc

![So sánh bốn kiến trúc](so_do_6_so_sanh_bon_kien_truc.png)

Bảng tóm tắt năm bước của pipeline cho từng hệ thống. Ô có màu là bước mà hệ thống đó làm khác Naive 100 từ.

**Ý nghĩa:** bảng cho thấy StrucKG ghép những gì từ đâu. Đơn vị điểm/khoản lấy từ Legal KG. Breadcrumb và truy hồi hybrid lấy từ StrucChunk. Mở rộng ngược có lọc nhãn là phần mới. Ghép ngữ cảnh giống hệt nhau ở cả bốn hệ thống, nên so sánh ở cùng ngân sách 1000 từ là công bằng.
