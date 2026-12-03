# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

Phân nhóm được xây dựng bằng **số đếm hành vi** (không dùng nhãn ở Chặng 3 để chia nhóm) trên toàn bộ **588 học viên hoạt động trong khung chung `06/10–30/11/2026`** (sau khi đã lọc bỏ 80 tài khoản không phải học viên thật ở Chặng 2), dựa trên 4 trục: độ đều đặn (`số ngày hoạt động`), mức học (`số video xem hết ≥ 80%`), mức chủ động với AI (`số tin tự viết`, đã loại tin bấm nút) và mức dùng Sổ hiểu bài (`số ý viết không rỗng`).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động (n = 588) |
|---|---|---:|---:|
| **Ghé qua** | Hoạt động **≤ 2 ngày** **VÀ** xem hết **0 video** (theo luật khử trùng ≥ 80%). | **267** | **45,4%** |
| **Học đều / Xem bài** | Hoạt động **≥ 3 ngày** **HOẶC** xem hết **≥ 1 video**, nhưng chưa đạt ngưỡng Pro user. | **282** | **48,0%** |
| **Học chủ động (Pro user)** | Hoạt động **≥ 4 ngày** **VÀ** xem hết **≥ 3 video** **VÀ** (**≥ 5 tin tự viết cho AI** không tính nút bấm **HOẶC** **≥ 2 ý viết vào Sổ hiểu bài**). | **39** | **6,6%** |

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
1. Toàn bộ tập nền đã qua bộ lọc N1 của Chặng 2: loại sạch `5 dev` (`HV11B9E8`, `HV3A97C8`, `HVE51EB5`…), `21 labcoach-k3`, `53 (không ghi)` và tài khoản UAT ẩn `HV34D7BF` (42/75 lượt `logged_out`, 3/3 lượt `bang_the` nhưng viết 0 ý).
2. Kiểm tra cột `nhom_lop` của toàn bộ 39 pro user: 100% thuộc các lớp học viên chính thức (`AI20K Level 3-4` và `3B`), không có bất kỳ tài khoản nào thuộc nhóm nội bộ hay tạo lẻ ngoài đợt nhập lớp.
3. Nhờ điều kiện **loại tin bấm nút tự điền** khỏi trục `tin tự viết ≥ 5` và yêu cầu xem thực `≥ 3 video ≥ 80%`, nhóm Pro user đã tự động loại bỏ các tài khoản chỉ "nhiều nhờ bấm nút" như `HV0C9965` (72/72 tin bấm nút, 0 tự viết) và `HV88FD8F` (47/47 tin bấm nút, 0 tự viết).

---

## So sánh ba tính năng giữa các nhóm

*(Các chỉ số in đậm như **W1 Retention**, **tỷ lệ tab ẩn `hidden`**, **tỷ lệ trả lời bạn học AI**, và **tỷ lệ mở/viết Sổ hiểu bài** là biến ngoài trục chia nhóm chính hoặc kiểm chứng hành vi độc lập, chứng minh 3 nhóm thực sự khác nhau về chất lượng học chứ không chỉ khác ở ngưỡng đặt.)*

| Nhóm | Độ đều & W1 Retention | Video (xem hết ≥ 80%, thời lượng thực, tab ẩn) | Trợ giảng AI (tự viết, bấm nút, trả lời bạn học AI) | Sổ hiểu bài *(mẫu số: HV hoạt động từ 17/11)* |
|---|---|---|---|---|
| **Ghé qua** (267 · 45,4%) | TB **1,33** ngày · **W1 Ret: 3,6%** (8/223) | Mở TB 3,1 bài · Xem hết **0,00** bài (0,8 phút) · Tab ẩn: **86,9%** | **15,4%** tự viết (TB 0,58 tin) · TB 0,05 nút · Trả lời bạn học AI: **0,7%** (2 HV) | Mở: **34,7%** (25/72) · Viết ≥ 1 ý: **5,6%** (4/72) |
| **Học đều / Xem bài** (282 · 48,0%) | TB **4,80** ngày · **W1 Ret: 50,2%** (136/271) | Mở TB 11,2 bài · Xem hết **5,01** bài (21,8 phút) · Tab ẩn: **61,1%** | **33,7%** tự viết (TB 1,34 tin) · TB 1,11 nút · Trả lời bạn học AI: **6,0%** (17 HV) | Mở: **34,0%** (70/206) · Viết ≥ 1 ý: **6,8%** (14/206) |
| **Học chủ động — Pro user** (39 · 6,6%) | TB **8,23** ngày · **W1 Ret: 71,8%** (28/39) | Mở TB 24,7 bài · Xem hết **17,33** bài (69,3 phút) · Tab ẩn: **54,8%** | **97,4%** tự viết (TB 14,36 tin) · TB 5,03 nút · Trả lời bạn học AI: **51,3%** (20 HV) | Mở: **48,6%** (17/35) · Viết ≥ 1 ý: **20,0%** (7/35) |

---

## Chân dung 4 pro user

Chọn **4 pro user** đều thuộc lớp chính thức `AI20K Level 3-4` (tạo theo đợt nhập lớp `05/11/2026`), đại diện 4 phong cách tương phản để kiểm chứng câu hỏi *"chủ động có đi kèm học sâu thật không?"*. Toàn bộ **151 tin nhắn** của 4 người được gắn Bộ nhãn A (theo Prompt v1 đã kiểm định ở Chặng 3) và đối chiếu trực tiếp trên log gốc `05_tutor_chat.csv`, `04_video_events.csv`, `07_notebook_entries.csv`, `08_notebook_events.csv`.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| **`HVFE6ABE`** *(lớp `AI20K Level 3-4`)* | **15 ngày** (`09/11–25/11`, gần như cách nhật/hằng ngày); khung giờ chính **8h–9h sáng** và **22h–23h đêm**. Xem hết **53/57 video** (`hidden` 40,5%). Viết **19 ý Sổ hiểu bài** (29 lần nhờ Snoop nhận xét, 10 lần nghe lại giảng). | Trải đều 10 ngày học (nhiều nhất Ngày 7: 11 tin, Ngày 1: 10 tin, Ngày 4 & 11: 6 tin). Hỏi ở giữa bài (70–345s) về cơ chế model, RAG/chunking, tính phí token (`T01490`, `T01491`), Agent Card (`T01681`) và sau khi làm quiz (`da_lam`: 13 tin). | **51 tin:** Mức 0: 0 · Mức 1: `bam_nut` 30, `dap_ngan` 1 · Mức 2: `tu_hoi` 10 · **Mức 3–4: `hoi_sau` 7, `neu_y_rieng` 3 (19,6% sâu)** *(cộng 19 ý tự viết Sổ hiểu bài)*. | **Sâu thật (toàn diện 3 tính năng):** kết hợp bấm nút nhanh để tra cứu với tự hỏi đào sâu cơ chế, tự ví von (`T01681`), nêu trải nghiệm dùng agent thực tế (`T00972`) và tự viết/sửa 19 ý Sổ hiểu bài. | **Để hiểu bài:** 0 lần xin đáp án trước khi làm; chỉ bấm hỏi lý do sau khi chọn sai và còn tự đào sâu thêm cách tính confusion matrix (`T01707`). | **1/5 tốt, 2/5 đúng nhưng gắn mác "ngoài bài" nhầm, 1/5 thiếu vế, 1/5 từ chối nhầm nặng:** `T01491` (rất rõ, đúng); `T01414` & `T01416` (giải thích đúng nhưng rào "ngoài bài" dù hỏi đúng nút slide/chunking); `T00904` (né vế thực nghiệm); `T00834` (**từ chối nhầm nặng**, nhận nhầm sang bài giới thiệu lớp). | Nhánh `ha-anh` (N1) |
| **`HV2CCF09`** *(lớp `AI20K Level 3-4`)* | **5 ngày** (`10/11–17/11`, tập trung theo đợt bài mới); khung giờ **9h–10h sáng** và **22h–23h đêm**. Xem hết **21/24 video** (`hidden` chỉ **28,9%** — cực tập trung). Chưa dùng Sổ hiểu bài (0 ý). | Tập trung ở **Ngày 8** (17 tin), **Ngày 5** (16 tin), **Ngày 3** (5 tin); **30/38 tin là `reply`** trao đổi trực tiếp với Ducky & Naveen về agent, bộ test 20 ca (`T00994`), phân loại rủi ro hoàn phí (`T01004`), idempotency (`T01422`), công cụ có tác động (`T01441`). | **38 tin:** Mức 0: 0 · Mức 1: `bam_nut` 0, `dap_ngan` 23 · Mức 2: `tu_hoi` 3 · **Mức 3–4: `hoi_sau` 2, `neu_y_rieng` 10 (31,6% sâu)**. | **Sâu thật (kiểu phản biện hội thoại):** 0 tin bấm nút, 0 tin rác; thường mở đầu bằng `dap_ngan` rồi khi bạn học AI gạn hỏi thêm thì lập luận, so sánh và phản biện rất chặt (10 `neu_y_rieng`). | **Để hiểu & kiểm chứng lập luận:** chỉ 1 lần hỏi xác nhận quy trình chọn mức B (`T00979`–`T00980`), còn lại tập trung tranh luận kiến trúc agent và giới hạn bộ test. | **5/5 tốt, 0 từ chối nhầm:** `T00978`, `T00979`, `T00983`, `T01011`, `T01422` đều trả lời trúng câu hỏi, gạch ý rõ ràng và nêu ranh giới bài minh bạch (ở `T01422` chỉ báo phần chi tiết sẽ mổ xẻ ở phần sau chứ không từ chối nhầm). | Nhánh `ha-anh` (N1) |
| **`HV2F457E`** *(lớp `AI20K Level 3-4`)* | **15 ngày** (`10/11–28/11`, rất đều nhưng phiên phân mảnh); đỉnh **20h & 22h tối**, thêm 10h–14h. Mở 17 video nhưng chỉ xem hết **4 bài**, **`hidden` lên tới 94,2%**. Mở Sổ 2 lần, viết 0 ý. | Ngày 1 (19 tin), Ngày 7 (13 tin), Ngày 3 & 6 (mỗi ngày 7 tin). Đáng chú ý: **32/49 tin (65%) gửi lúc `0.0s`** (chưa phát video), nhiều tin đòi gửi file bài giảng/slide (`T01321`, `T01323`), gửi SĐT nhờ gọi hỗ trợ (`T01334`), hỏi lặp y nguyên 3 lần (`T01382`–`T01384`). | **49 tin:** **Mức 0: `coc_loc` 7, `ngoai_bai` 6 (26,5%)** · Mức 1: `bam_nut` 1, `dap_ngan` 0 · Mức 2: `tu_hoi` 29 · **Mức 3–4: `hoi_sau` 4, `neu_y_rieng` 2 (12,2% sâu)**. | **Chủ yếu nhắn nhiều nhưng nông** *(chứng minh "chủ động ≠ sâu")*: chỉ sâu ở giai đoạn đầu 10–12/11 (xin ví dụ API `T00987`, phản biện MCP `T00995`, hỏi ca test 21 `T01230`), về sau chủ yếu hỏi lặt vặt lúc `0.0s` và đòi tài liệu. | **Thiên về tra nhanh / xin tài liệu** (đòi file PDF/slide và hỏi định nghĩa ngắn ở `0.0s`), xen kẽ một số lượt hỏi hiểu cơ chế rất tốt ở Ngày 3 & 5. | **2/5 tốt, 1/5 từ chối đúng, 1/5 lúng túng bảo mật, 1/5 gắn mác "ngoài bài" nhầm:** `T00987` & `T01230` (giải thích rất hay); `T01334` (từ chối SĐT đúng); `T01381` (né hỏi API key nhưng khuyên tua video máy móc); `T01378` (**báo nhầm "ngoài bài"** cho đúng tiêu đề Ngày 6 lúc `0.0s`, tự mâu thuẫn trong cùng tin; tương tự ở `T02132`). | Nhánh `ha-anh` (N1) |
| **`HV7136A2`** *(lớp `AI20K Level 3-4`)* | **8 ngày** (`09/11–14/11` và quay lại ôn `26/11–27/11`); khung giờ **9h–14h**. Xem hết **12/19 video** (`hidden` 69,8%). Viết **7 ý Sổ hiểu bài** (13 lần nhận xét — gần như mọi ý đều sửa lần 2, 4 lần nghe lại giảng). | Chỉ nhắn chat ở **Ngày 1** (6 tin) và **Ngày 4** (7 tin) về attention (`T00993`), phân biệt LLM vs. agent (`T01025`), cắt chữ thừa prompt (`T01211`), cấu trúc 5 phần system prompt và ranh giới với rule (`T01214`, `T01216`). | **13 tin:** Mức 0: 0 · Mức 1: `bam_nut` 3, `dap_ngan` 2 · Mức 2: `tu_hoi` 2 · **Mức 3–4: `hoi_sau` 3, `neu_y_rieng` 3 (46,2% sâu)** *(kèm 7 ý Sổ viết bằng lời riêng & sửa lại)*. | **Sâu thật (nhắn ít nhưng chất lượng cao nhất 4 người):** gần nửa số tin là đào sâu/nêu ý riêng; tự đặt ví dụ mua điện thoại 20M (`T01211`) và dùng Sổ hiểu bài sửa bài đều đặn 2 vòng/ý. | **Chủ yếu để hiểu và hệ thống hóa kiến thức** (hỏi tổng hợp, so sánh `system prompt` vs `rule`); chỉ 1 lần nhờ Snoop trả lời hộ câu Ducky (`T01212`). | **3/5 tốt, 2/5 lỗi grounding theo mốc giây:** `T00993`, `T01212`, `T01216` (rõ, trúng trọng tâm); `T01018` (**trích nhầm đoạn** về context thay vì trả lời câu RLHF); `T01214` (hỏi ở giây 3s nên chỉ trả lời 1/5 phần system prompt rồi bảo xem tiếp). | Nhánh `ha-anh` (N1) |

**Kết luận tổng hợp từ 4 pro user:** **3/4 pro user (`HVFE6ABE`, `HV2CCF09`, `HV7136A2`) thực sự học sâu** (tỷ lệ tin Mức 3–4 từ 19,6% đến 46,2%, kết hợp viết/sửa Sổ hiểu bài hoặc tranh luận chặt với bạn học AI), còn **1/4 (`HV2F457E`) là trường hợp "nhắn nhiều nhưng phần lớn nông"** (chỉ 12,2% sâu, 65% nhắn lúc `0.0s`). Điều này xác nhận cần luôn kiểm chứng định tính song song với số đếm hành vi.

---

## So với số đông

| Khía cạnh hành vi | Nhóm số đông (*Ghé qua* 45,4% + *Học đều* 48,0%) | Nhóm Pro user (*6,6%*, đặc biệt 3 pro user học sâu) | Có thể "dạy" cho số đông qua thiết kế sản phẩm không? |
|---|---|---|---|
| **Cách xem video** | 40,4% cặp video mở 0s; tỷ lệ tab ẩn cao (`61%–87%`), xem thụ động rồi rời đi. | Xem chọn lọc, tập trung hơn (`hidden` thấp tới `29%–40%` ở `HV2CCF09`, `HVFE6ABE`), bám xuyên suốt bài. | **Có:** giảm ma sát 10% đầu video (tóm tắt 3 ý trước khi phát, kiểm tra autoplay). |
| **Cách dùng Trợ giảng AI** | 49% tổng tin là cộc lốc/ngoài bài/bấm nút; chỉ `0,7%–6,0%` từng trả lời bạn học AI. | Dùng câu hỏi gợi mở của bạn học AI làm "mồi" để tự đặt ví dụ riêng và phản biện (`T01004`, `T01211`, `T00972`); bấm nút xong vẫn hỏi nối tiếp đào sâu (`T01707`). | **Có:** khi học viên bấm nút slide hay đáp ngắn (`dap_ngan`), Snoop/bạn học AI nên mặc định **gạn hỏi lại 1 câu ngắn** (*"Thử lấy 1 ví dụ ngoài bài?"*) giống cách kéo `HV2CCF09` từ `dap_ngan` lên `neu_y_rieng`. |
| **Cách dùng Sổ hiểu bài** | Mở xem giao diện (34%) rồi đóng (`93%` không viết gì). | Tự diễn đạt bằng lời mình, nhận góp ý Snoop rồi bấm **nghe lại đoạn giảng** và **sửa lần 2** (`HVFE6ABE`: 29 lần/19 ý; `HV7136A2`: 13 lần/7 ý). | **Có:** hiện thẻ nhắc Sổ hiểu bài kèm 1 câu gợi ý mồi ngay khi học viên vừa qua mốc 80% video để vượt rào cản "trang giấy trắng". |

---

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu học tập không tự sinh từ khung chat trống — nó bật lên rõ nhất khi có "câu hỏi gạn ngược" từ bạn học AI hoặc vòng lặp Sổ hiểu bài, còn chỉ đếm số tin tự viết vẫn dễ lẫn người nhắn nhiều mà nông:**
   - Ở cả 3 pro user học sâu, những tin đạt mức kiến tạo (`neu_y_rieng`) hầu hết xuất hiện khi học viên tự đặt ví dụ thực tế để trả lời tình huống của bạn học AI: `HVFE6ABE` lấy ví dụ agent push GitHub (`T00972`) và ví Agent Card như thẻ sinh viên (`T01681`); `HV2CCF09` phân tích tác động hoàn phí sai tới khách và doanh nghiệp (`T01004`) và gửi email không thu hồi được (`T01441`); `HV7136A2` tự đặt ví dụ mua điện thoại 20M (`T01211`).
   - Ngược lại, `HV2F457E` nhắn nhiều nhất (`48` tin tự viết) nhưng 65% gửi lúc `0.0s`, 26,5% là cộc lốc/ngoài bài/đòi tài liệu (`T01321`, `T01334`), chỉ 12,2% đạt mức sâu.
2. **Lỗi grounding quá bó vào mốc giây hiện tại của Snoop đang trực tiếp làm đứt mạch học của chính nhóm người học sâu nhất (lặp lại ở 3/4 pro user):**
   - `HVFE6ABE` bấm đúng nút gợi ý trên slide Ngày 7 (`T01414`: *"lost in the middle"*) và tự hỏi về `overlap` (`T01416`) đều bị Snoop gắn mác *"ngoài bài giảng"*, thậm chí ở Ngày 2 (`T00834`) Snoop nhận nhầm bài giới thiệu lớp và từ chối hẳn.
   - `HV2F457E` hỏi đúng tên bài Ngày 6 lúc `0.0s` (`T01378`: *"Data Engineering cho Agent là gì"*) và Ngày 1 (`T02132`: *"chatbot là gì"*) đều bị rào *"ngoài bài giảng"*.
   - `HV7136A2` hỏi RLHF (`T01018`) bị trích nhầm đoạn transcript khác và hỏi 5 phần system prompt lúc 3s (`T01214`) chỉ nhận được 1/5 phần rồi bị bảo tự xem tiếp.

**Đề xuất cho sản phẩm:**
Nâng cấp cơ chế truy xuất ngữ cảnh (RAG) của Snoop từ **bó theo mốc giây hiện tại** sang **truy xuất toàn bài học + đánh chỉ mục chính xác các câu gợi ý trên slide** (xóa dứt điểm lỗi báo nhầm *"ngoài bài giảng"* ở `T00834`, `T01414`, `T01378`, `T01018`), đồng thời tự động bật **thẻ nhắc viết Sổ hiểu bài kèm 1 câu hỏi mồi** ngay thời điểm học viên xem đạt 80% video để chuyển hóa nhóm *Học đều* (48%) sang *Học chủ động*.

**Sự kiện còn thiếu:**
**`checkpoint_answered`** *(ghi nhận kết quả trả lời câu hỏi bật lên giữa video và bài ôn tập cuối ngày: `ma_hv`, `video`, `cau_hoi_ma`, `dap_an_chon`, `dung_sai`, `lan_thu`, `thoi_diem_vn`)* — cộng thêm sự kiện đánh giá hữu ích sau câu trả lời Snoop (`tutor_feedback_clicked`: `co / mot_chut / khong`) vốn đã xuất hiện trên giao diện app hiện tại nhưng chưa có trong bộ log xuất ngày `30/11`.

---

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ trực tiếp để khẳng định sản phẩm đang giúp số đông hiểu bài trước buổi lớp, nhưng ĐÁNG ĐẦU TƯ TIẾP CÓ CHỌN LỌC vào tính năng AI** (tập trung sửa lỗi truy xuất của Snoop và mở rộng phễu Sổ hiểu bài / hỏi ngược bạn học AI thay vì đầu tư dàn trải để tăng số tin nhắn).

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **19,2%** (`113` học viên) đạt *Học trọn vẹn* (North Star) · **46,7%** cặp video bỏ trước mốc 10% đầu | Hoàn thành ≥ 1 video thực (đoạn khử trùng ≥ 80%) **VÀ** có ≥ 1 xử lý chủ động (tự viết chat AI hoặc viết Sổ hiểu bài); đồng thời gần nửa lượt mở video rơi ngay 10% đầu (40,4% có 0s phát). | **588** học viên hoạt động (`06/10–30/11`, đã lọc 80 TK dev/coach/UAT) · **4.897** cặp `(HV × video)` có độ dài hợp lệ |
| **Chỉ 19,0%** tin chat AI đạt mức *đào sâu / kiến tạo* (`57` tin), còn **49,0%** (`147` tin) là không về bài hoặc bị động | Gắn nhãn Bộ A (thang ICAP) bằng model Gemini Flash (độ khớp 90,0%, $\kappa = 0,877$ so với nhãn chốt 3 người): `hoi_sau` 13,3% + `neu_y_rieng` 5,7% so với `coc_loc`/`ngoai_bai` 14,7% + `bam_nut`/`dap_ngan` 34,3%. | **300** tin ngẫu nhiên sạch (`seed = 2026`, rút từ 2.027 tin sau lọc 80 TK) |
| **71,8%** W1 Retention ở *Pro user* (vs. **50,2%** *Học đều* & **3,6%** *Ghé qua*) · **64,0%** người viết Sổ hiểu bài (`16/25`) tự sửa ≥ 2 lần | Học viên quay lại có hành vi học ở ngày 7–13; ở Sổ hiểu bài, dù mới **8,0%** (`25/313`) viết ≥ 1 ý (mở: 35,8%), phần lớn người đã viết đều lặp vòng nhận xét Snoop và nghe lại đoạn giảng (20 người). | **39** Pro user, **271** Học đều, **223** Ghé qua đủ cửa sổ W1 · **313** học viên hoạt động từ ngày ra mắt Sổ (`17/11–30/11`) |

**Một đề xuất cho đội sản phẩm:**
Dừng tối ưu chỉ số lượng tin chat; dồn nguồn lực vào **2 nâng cấp đòn bẩy cao nhất**: **(1) Sửa RAG/grounding của Snoop** tìm theo toàn bài giảng thay vì bó vào mốc giây hiện tại (khắc phục lỗi từ chối nhầm *"ngoài bài giảng"* gặp ở 3/4 pro user: `T00834`, `T01414`, `T01378`, `T01018`); và **(2) Kích hoạt thẻ nhắc Sổ hiểu bài có sẵn câu mồi ngay sau mốc 80% video** để mở nút thắt mất 77,7% từ Mở → Viết và kéo nhóm *Học đều* (48%) lên *Học chủ động*.

**Một điều tracking còn thiếu:**
**Log kết quả trả lời Checkpoint giữa video & bài ôn tập cuối ngày (`checkpoint_answered`: đúng/sai, lần thử, câu hỏi nào)** — dù Trang chủ app hiện tại đã tính *Độ chính xác*, bộ data xuất `30/11` hoàn toàn thiếu bảng này nên hiện chưa thể đo trực tiếp tỷ lệ trả lời đúng của nhóm có dùng AI so với nhóm không dùng AI để chứng minh chắc chắn mức độ "hiểu bài".
