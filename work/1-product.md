# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Mở một màn trong app | `02_app_sessions.csv` · `view_opened` | `thoi_diem_vn`, `man_hinh`, `ma_hv` | Cho biết tài khoản mở màn nào và lúc nào; không chứng minh người học đã đọc hay hiểu nội dung trên màn đó. |
| Bắt đầu một phiên app | `02_app_sessions.csv` · `session_started` | `thoi_diem_vn`, `thiet_bi` | Cho biết thời điểm và thiết bị của phiên; không cho biết phiên đó có học tập tập trung hay không. |
| Mở video bài giảng | `04_video_events.csv` · `video_opened` | `video`, `ngay_hoc`, `mo_tu_giay` | Cho biết video và vị trí bắt đầu (có thể là xem tiếp); sự kiện mở không có nghĩa là đã xem. |
| Xem, dừng hoặc chuyển tab khi phát video | `04_video_events.csv` · `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab` | Ghi lại các đoạn trình phát gửi lên và lý do gửi; không thể xác nhận người học thực sự chú ý. Khi tính độ phủ, cần gộp các đoạn trùng và đối chiếu độ dài ở `03_videos.csv`. |
| Tua video | `04_video_events.csv` · `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | Cho biết vị trí tua và liệu có tua qua câu hỏi; không cho biết người học trả lời được câu hỏi hay đã nắm phần bị tua. |
| Hỏi Snoop hoặc trả lời bạn học AI | `05_tutor_chat.csv` · một dòng cho mỗi tin người học gửi | `ma_tin`, `kieu`, `kenh`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` | Cho biết nội dung tin và phản hồi AI gắn với tin; việc có câu trả lời chưa chứng minh câu hỏi đã được giải quyết hay người học hiểu. Lời bạn học AI xuất hiện còn được ghi ở `06_ai_classmate_messages.csv`. |
| Viết ý chính và nhận xét trong Sổ hiểu bài | `07_notebook_entries.csv` và `08_notebook_events.csv` · `so_hieu_bai_reviewed` | `hoc_vien_viet`, `snoop_nhan_xet`, `che_do`, `lan_nho_nhan_xet` | Cho biết bản viết cuối, nhận xét và số lần xin nhận xét; đây là bằng chứng gần với việc tự diễn đạt, nhưng chưa chứng minh ghi nhớ lâu dài. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

> **Cần bổ sung ảnh chụp thật:** hiện chưa có `work/img/snoop-1.png`. Chụp màn hình trong lúc dùng app, đảm bảo nhìn thấy cả câu hỏi đã gửi và câu trả lời của Snoop, rồi lưu đúng tên/đường dẫn trên. Không dùng nội dung log để dựng thành ảnh.

Câu trả lời đó có giúp bạn hiểu không, vì sao: **Chưa thể tự đánh giá thay người dùng vì chưa có ảnh hoặc nội dung lượt hỏi đáp thực tế. Sau khi chụp, ghi nhận xét cá nhân: phần nào giải đáp đúng thắc mắc, phần nào còn mơ hồ, và bạn có thể tự diễn đạt lại ý vừa học hay chưa.**

## Core Action Card (Bước 2)

**Core job của người học:** chuẩn bị trước buổi lớp để hiểu các ý chính, nhận ra chỗ chưa rõ và có thể tham gia buổi học với nền tảng tốt hơn.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học học trước một nội dung trong khoá, tự diễn đạt các ý chính và làm rõ được ít nhất một điểm chưa hiểu trước buổi lớp. | Bằng chứng gần nhất là người học tự viết lại ý chính trong `07_notebook_entries.csv`, nhận phản hồi ở `snoop_nhan_xet`, rồi thể hiện lại ý đó khi ôn. Data hiện có không đo trực tiếp mức sẵn sàng hay kết quả trong buổi lớp. | Mở app hoặc hoàn thành một lượt thao tác không cho biết người học đã hiểu và có thể dùng kiến thức hay chưa. |
| Xem video | Người học theo dõi bài giảng và xử lý nội dung đến mức có thể nêu lại các ý chính của bài; việc xem được xem là xong khi đạt tiêu chuẩn học tập đã chọn, không chỉ khi video mở hoặc chạy tới cuối. | Proxy khả dụng là độ phủ các đoạn xem từ `video_segments_flushed` so với `do_dai_giay` trong `03_videos.csv`; `video_ended` chỉ xác nhận trình phát tới cuối, không xác nhận hiểu. Log trong bộ này không có sự kiện trả lời câu hỏi giữa video, nên không thể dùng nó làm bằng chứng trực tiếp. | Mở video hay phát hết có thể xảy ra khi người học mất tập trung, chuyển tab hoặc tua; đó là hoạt động của trình phát, không phải giá trị học tập. |
| Trợ giảng AI | Người học nêu một thắc mắc cụ thể về bài, dùng lời giải thích của Snoop để tháo gỡ điểm vướng và có thể tự giải thích lại ý vừa hỏi. | Data ghi câu hỏi và câu trả lời ở `05_tutor_chat.csv`; đây chỉ là dấu vết của hỗ trợ được cung cấp. Một câu trả lời tiếp nối có liên quan hoặc bản tự diễn đạt sau đó có thể làm bằng chứng gần hơn, nhưng vẫn chưa chứng minh chắc chắn người học đã hiểu. | Gửi tin và nhận phản hồi chỉ là tương tác. AI có thể trả lời nhưng người học vẫn chưa hiểu, hoặc câu trả lời chưa đúng nhu cầu. |
| Sổ hiểu bài | Người học viết lại một ý chính bằng lời mình, xem nhận xét của Snoop, chỉnh sửa nếu cần và thử nhớ lại ý đó khi ôn. | `07_notebook_entries.csv` ghi bản viết và nhận xét; `08_notebook_events.csv` ghi `so_hieu_bai_reviewed` và sự kiện ôn tập. Đây là các proxy của việc tự giải thích và luyện nhớ, chưa phải bằng chứng về ghi nhớ bền vững. | Mở sổ, bấm xin nhận xét hay mở thẻ ôn là thao tác. Giá trị nằm ở việc người học tự tạo và cải thiện lời giải thích của mình. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action học trước và tự làm rõ ý chính thường xảy ra theo từng đợt gắn với ngày học/nội dung bài, vì log có các cụm hoạt động theo ngày thay vì tần suất đều mỗi ngày. Vì vậy nhịp đo hợp là theo tuần học hoặc ngày học/nội dung bài, không phải DAU như thước đo chính.

**Quan sát từ `02_app_sessions.csv`:** lọc `su_kien = session_started` có 1.939 phiên trong 46 ngày có ghi nhận, từ 06/10 đến 30/11/2026. Hai ngày có nhiều phiên nhất là 09/11 (239) và 10/11 (223); giờ bắt đầu phổ biến nhất là 09:00 (380 phiên). Trong `04_video_events.csv`, video mở nhiều nhất theo `ngay_hoc` là ngày học 1 vào 09/11 (391 lần mở), và ngày học 8 vào 16/11 có 330 lần mở. Mẫu này gợi ý hoạt động tập trung theo đợt/ngày học; dữ liệu không có lịch lớp nên chưa thể khẳng định chính xác thời điểm học trước buổi nào. Đây là số lần mở/phiên, không phải số người duy nhất hay bằng chứng đã học hiệu quả.
