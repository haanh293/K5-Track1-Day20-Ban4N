# Chặng 2 · Metric và dashboard

## Phạm vi và làm sạch

Dữ liệu 10/09–30/11/2026, giờ Việt Nam. `01_learners.csv` có 2.115 tài khoản. Loại 26 tài khoản thuộc hai nhóm không phải lớp học `labcoach-k3` (21) và `dev` (5); giữ 53 tài khoản `(không ghi)` vì chưa có bằng chứng phân loại. Còn 2.089 tài khoản sau lọc, trong đó 580 có ít nhất một `session_started` (định nghĩa người hoạt động chính). Không có cột test/UAT riêng nên bộ lọc tái lập dựa trên `nhom_lop`, chưa thể khẳng định nhận diện hết tài khoản thử.

| Phạm vi | Trước lọc | Sau lọc | Thay đổi |
|---|---:|---:|---:|
| Tài khoản | 2.115 | 2.089 | −26 (−1,2%) |
| Dòng `session_started` | 1.939 | 1.899 | −40 |
| Người có phiên bắt đầu | 583 | 580 | −3 |
| Dòng video | 47.673 | 46.395 | −1.278 |
| Tin chat | 2.213 | 2.079 | −134 |
| Entry Sổ | 104 | 103 | −1 |
| Người có dấu vết ở ít nhất một file hành vi | 614 | 611 | −3 |

Các file bắt đầu ghi ở thời điểm khác nhau; metric theo từng nguồn dùng cohort của chính nguồn. Chat, lời bạn học AI hoặc Sổ đơn lẻ không tăng mẫu số active chính.

## Bộ metric

| # | Metric | Định nghĩa và mẫu số | File/cột | Output/outcome | Lý do |
|---|---|---|---|---|---|
| 1 | Activation 7 ngày | Phiên `session_started` đầu → `video_opened` đầu trong ≤7 ngày; mẫu số người có phiên đầu và đủ cửa sổ quan sát ở nguồn video. Chưa tính được do 02 và 04 lệch ngày bắt đầu. | 02 `su_kien`,`thoi_diem_vn`; 04 `video_opened` | Output proxy | Đăng nhập không phải giá trị. |
| 2 | Người hoạt động tuần | Người có `session_started` trong tuần / cohort đủ quan sát; người duy nhất. | 02 `su_kien`,`thoi_diem_vn`,`ma_hv` | Output | Nhịp tuần hợp học theo đợt hơn DAU. |
| 3 | Video đạt ≥90% | Cặp người×video có hợp đoạn phát đạt ≥90% độ dài / cặp có độ dài và có đoạn phát; đoạn trùng tính một lần. | 04 `cac_doan_da_xem`; 03 `do_dai_giay` | Output gần outcome | Proxy sâu hơn mở video, chưa chứng minh chú ý/hiểu. |
| 4 | Người dùng trợ giảng AI | Người có ≥1 tin trong 05 / 580 active; một người tính một lần, gồm question/reply/mention. | 05 `ma_hv`,`kieu` | Output | Đo adoption, không đo hữu ích. |
| 5 | Người viết Sổ | Người có ≥1 entry trong 07 / 580 active; không tính chỉ mở tab; giai đoạn 17–30/11. | 07 `ma_hv`,`hoc_vien_viet`,`che_do` | Output gần outcome | Tạo nội dung chủ động, chưa chứng minh nhớ lâu. |
| 6 | **North Star đề xuất: tự diễn đạt rồi ôn lại** | Người có ý `viet` trong 07 và event ôn cùng `y_chinh` trong 08 / active từ 17/11. Chưa tính tin cậy vì cần nối/chuẩn hóa completion giữa hai bảng. | 07 `y_chinh`,`che_do`; 08 `su_kien`,`y_chinh` | Outcome proxy | Gần core value tự diễn đạt và truy hồi; cần chấm đúng/sai độc lập. |
| 7 | Retention tuần kế | **Ai:** người học sau lọc. **Mốc:** tuần có phiên đầu đủ quan sát. **Quay lại:** có phiên `session_started` ở tuần kế. **Nhịp:** tuần học (proxy bằng tuần ISO). **Kỳ:** W1→W2. **Mẫu số:** user-week ở cohort có tuần sau đủ quan sát. Proxy = 207/674 = 30,7%; người có thể xuất hiện ở nhiều cohort tuần. Lịch học thật chưa đo được. | 02 `thoi_diem_vn`,`su_kien`,`ma_hv` | Outcome hành vi | Không tính người chưa bắt đầu là churn. |
| 8 | Guardrail chuyển tab | Flush có `ly_do_ghi=hidden` / flush có lý do; xem cùng coverage video. | 04 `ly_do_ghi` | Output, canh chừng | Theo dõi xem nền; hidden không chắc chắn là mất tập trung. |

**Activation:** phiên app đầu → mở video đầu trong 7 ngày; ngày tạo tài khoản không dùng vì nhập lớp hàng loạt. Proxy này chỉ tính trên cohort đủ quan sát.

**Retention (6 thành phần):** Ai = người học sau lọc; mốc = phiên đầu; hành vi quay lại = phiên app mới; nhịp = tuần học (tuần ISO làm proxy); kỳ = tuần kế đầu tiên; mẫu số = cohort W1 đủ cơ hội W2. Proxy lịch tuần là 207/674 user-week = 30,7%; đây chưa phải retention theo tuần lớp thật vì thiếu lịch học.

**North Star:** tự viết ý rồi ôn lại; **chỉ báo sớm:** viết ý và nhận nhận xét Snoop; **canh chừng:** hidden flush và mở Sổ không viết. Đây là hướng đo đề xuất, không khẳng định nhân quả.

## Ba giả thuyết

1. Người xem ≥90% video sẽ có xu hướng dùng AI hoặc viết ý nhiều hơn vì tiếp xúc nhiều với nội dung; cần so cùng cohort.
2. Người tự viết câu hỏi sẽ quay lại tuần sau thường xuyên hơn người chỉ mở app vì họ có nhu cầu học cụ thể; thiếu lịch học để kiểm.
3. Người viết ý trong Sổ sẽ có nhiều hành vi ôn hơn người chỉ mở Sổ vì có nội dung để truy hồi; Sổ mới hoạt động 14 ngày cuối.

## Năm ngã rẽ phân tích

| # | Chọn và số | Bỏ và số | Vì sao |
|---|---|---|---|
| N1 Lọc | Bỏ `labcoach-k3` + `dev`: 26 tài khoản; còn 2.089, 1.899 phiên, 2.079 chat, 103 entry. | Giữ: 2.115, 1.939 phiên, 2.213 chat, 104 entry. | Hai nhóm có nhãn rõ là không phải lớp; giữ nhóm không ghi. |
| N2 Active | Chỉ `session_started`: 580 người. | Dấu vết ở bất kỳ file hành vi: 611 người. | Phiên app nhất quán; báo riêng chat-only/Sổ-only vì nguồn lệch ngày. |
| N3 Xem hết | Cặp người×video, hợp đoạn, ≥90%: 2.033/2.945 cặp đủ độ dài có phát = 69,1%. | `video_ended` duy nhất theo cặp: 1.981; mọi event ended: 2.229. | Coverage đo đoạn phát; 6 video thiếu độ dài không vào mẫu số. |
| N4 Dùng Sổ | Có entry: 27/580 active = 4,7%. | Chỉ mở tab: 115/580 = 19,8%. | Viết là hành vi sâu hơn; tính năng ra mắt 17/11. |
| N5 Quay lại | Dùng tuần ISO lịch làm proxy: 207/674 user-week thuộc các tuần có tuần kế đủ quan sát có quay lại tuần kế = 30,7%. Một người có thể đóng góp nhiều cohort tuần. | Tuần học theo lịch lớp cá nhân: 0 cohort có thể định nghĩa/đo trực tiếp từ data vì lịch lớp không có. | Báo proxy lịch tuần để có số và ghi rõ giới hạn; cần lịch lớp để tính retention đúng nhịp. |

## Kiểm tay 10 cặp người–video

Đọc chuỗi `cac_doan_da_xem`, gộp đoạn trùng/giao nhau, chia `do_dai_giay`; cả 10/10 khớp phép tính trong sai số làm tròn. Kiểm tra này xác nhận phép tính coverage, không xác nhận người học chú ý.

| # | Người × video | Độ dài video (giây) | Hợp đoạn đã xem (giây) | Tính tay | Kết quả |
|---:|---|---:|---:|---:|---|
| 1 | HV00CEC1 × d03-r2-v06 | 190,9 | 190,9 | 190,9/190,9 = 100% | đạt |
| 2 | HV0158DA × d03-r2-v01 | 229,2 | 229,2 | 229,2/229,2 = 100% | đạt |
| 3 | HV0158DA × d03-r2-v02 | 182,4 | 182,4 | 182,4/182,4 = 100% | đạt |
| 4 | HV0158DA × d03-r2-v03 | 158,8 | 158,8 | 158,8/158,8 = 100% | đạt |
| 5 | HV0158DA × d03-r2-v04 | 188,0 | 188,0 | 188,0/188,0 = 100% | đạt |
| 6 | HV00CEC1 × d07-r2-v01 | 309,4 | 3,4 | 3,4/309,4 = 1,1% | chưa đạt |
| 7 | HV01B356 × d04-r3-v02 | 188,3 | 76,7 | 76,7/188,3 = 40,7% | chưa đạt |
| 8 | HV022B69 × d04-v01-four-part-prompt | 462,4 | 32,6 | 32,6/462,4 = 7,1% | chưa đạt |
| 9 | HV02804A × d01-r1-v01 | 343,8 | 65,5 | 65,5/343,8 = 19,1% | chưa đạt |
| 10 | HV03795D × d01-r1-v01 | 343,8 | 140,0 | 140,0/343,8 = 40,7% | chưa đạt |

Một cặp chỉ tính một lần dù mở nhiều lần; đoạn phát trùng không cộng lặp; `video_ended` không thay coverage.

## Đối chiếu với AI

Hai câu trả lời dưới đây là nguyên văn câu trả lời AI trong phiên phân tích này, đối chiếu trên dữ liệu đã lọc.

**Câu 1:** “Bao nhiêu % người học xem hết video?”

- **AI (nguyên văn):** “Theo định nghĩa xem hết là một cặp người học–video có tổng hợp các đoạn thực phát đạt ít nhất 90% độ dài video, sau khi gộp đoạn trùng và loại 26 tài khoản thuộc nhóm labcoach-k3/dev, có 2.033 trên 2.945 cặp đủ độ dài có phát video đạt ngưỡng, tương đương 69,1%. Đây là tỷ lệ cặp người–video, không phải tỷ lệ người học duy nhất; không chứng minh họ chú ý hay hiểu bài.”
- **Số nhóm:** 2.033/2.945 = 69,1% cặp.
- **Khác biệt:** câu hỏi nói “người học” nhưng mẫu là cặp, không phải người duy nhất. AI nêu đúng mẫu và giới hạn.

**Câu 2:** “Bao nhiêu % người học dùng trợ giảng AI?”

- **AI (nguyên văn):** “Sau khi loại 26 tài khoản labcoach-k3/dev, có 297 người gửi ít nhất một tin trong file trợ giảng AI trên 580 người có session_started, tức 51,2%. Đây là mức tiếp cận tính năng; không đo việc câu trả lời có hữu ích hoặc giúp hiểu bài hay không.”
- **Số nhóm:** 297/580 = 51,2% active có chat.
- **Khác biệt:** chia toàn bộ danh mục sau lọc ra 297/2.089 = 14,2%; mẫu số gồm người chưa có phiên. Dashboard chọn active để đo adoption trong người bắt đầu dùng.

## Dashboard

**Ảnh toàn bộ:** [dashboard.png](dashboard/dashboard.png) · **Nguồn tổng hợp:** [dashboard.html](dashboard/dashboard.html), mở bằng trình duyệt. Nguồn chỉ chứa bảng tổng hợp, không chứa data gốc hay chữ người học.

### A. Tổng quan

| Thẻ KPI | Số | Định nghĩa | Mẫu số | Loại |
|---|---:|---|---|---|
| Người hoạt động | 580 | Có ≥1 `session_started` sau lọc | 2.089 tài khoản | Output |
| Activation proxy | Chưa tính | Phiên đầu → mở video ≤7 ngày | Cohort đủ cửa sổ video | Output proxy |
| Xem ≥90% | 69,1% | 2.033 cặp đạt / 2.945 cặp đủ độ dài có phát | Cặp người×video | Output gần outcome |
| Dùng AI | 51,2% | 297 người chat / 580 active | Người active | Output |
| Viết Sổ | 4,7% | 27 người entry / 580 active | Người active, 17–30/11 | Output gần outcome |
| North Star: tự viết rồi ôn | Chưa đủ tracking | Nối entry và event ôn cùng ý | Active từ 17/11 | Outcome proxy |

**Ba tính năng:** Video = phát/dừng/tua; hoàn tất proxy theo hợp đoạn. AI = tin người học trong 05; không tính lời tự hiện ở 06. Sổ = entry trong 07; mở tab không phải tạo nội dung.

### B. Theo tính năng

- **Video:** 2.033/2.945 cặp đạt ≥90% (69,1%); 1.981 cặp có event ended duy nhất.
- **Trợ giảng AI:** 2.079 tin từ 297 người: 1.790 question, 207 reply, 82 mention.
- **Sổ hiểu bài:** 103 entry từ 27 người; 487 lượt mở từ 115 người; 165 event nhận xét. Chỉ quan sát 17–30/11, không so thẳng với tính năng có từ đầu kỳ.

### C. Phân nhóm người dùng

Chia 580 active loại trừ lẫn nhau theo thứ tự Chủ động → Học đều → Ghé qua. Chủ động: ≥5 tin người học hoặc ≥1 entry. Học đều: chưa thuộc Chủ động, có phiên trên ≥3 ngày. Còn lại là Ghé qua. Ngưỡng mô tả, không phải nhãn học tốt.

| Nhóm | Số | % active | Mở video | Có chat | Viết Sổ |
|---|---:|---:|---:|---:|---:|
| Ghé qua | 367 | 63,3% | 362 | 63 | 0 |
| Học đều | 98 | 16,9% | 98 | 37 | 0 |
| Chủ động | 115 | 19,8% | 115 | 112 | 27 |

### Ba insight

| # | Điều thấy | Vì sao có thể | Việc tiếp theo |
|---|---|---|---|
| 1 | 69,1% cặp có phát đạt 90%, so với 1.981 cặp ended duy nhất. | Tua/xem tiếp/rời player làm hai định nghĩa khác nhau; coverage không đo chú ý. | Dùng coverage làm proxy và thêm câu hỏi kiểm tra hiểu bài. |
| 2 | 51,2% active dùng chat; 112/115 nhóm Chủ động chat, so với 63/367 nhóm Ghé qua. | Nhóm Chủ động được định nghĩa một phần bằng chat; đây là mô tả, không phải tác động. | Đo retention ở cohort không định nghĩa bằng chat. |
| 3 | 115 người mở Sổ, 27 người viết (chênh 88); chỉ quan sát 14 ngày. | Mở tab có thể chỉ là khám phá; thời gian ngắn hoặc luồng viết có thể cản trở. | Theo dõi funnel mở→viết→nhận xét→ôn theo cohort ra mắt. |

**Kiểm giả thuyết:** H1 chưa kết luận vì thiếu so outcome cùng cohort; H2 cần retention tuần học/lịch học; H3 có adoption (27 người, 103 entry) nhưng chưa đủ thời gian và đo nhớ để xác nhận hiệu quả.
