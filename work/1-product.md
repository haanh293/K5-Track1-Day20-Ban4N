# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết

Đây là bản đồ dựa trên từ điển data. Các thành viên cần xác nhận các thao tác sau khi dùng app bằng tài khoản của mình.

| Bước trải nghiệm | File và sự kiện | Cột quan trọng | Diễn giải và giới hạn |
|---|---|---|---|
| Mở bài và xem ≥3 phút | 03 + 04, video_opened / video_segments_flushed | ma_hv, video, thoi_diem_vn, cac_doan_da_xem, do_dai_giay | Đo phần nội dung đã phát. Tab chạy không chứng minh tập trung hay hiểu |
| Trả lời quiz giữa video | 04 chỉ có video_seeked liên quan quiz | tua_qua_cau_hoi | Biết tua vượt quiz. Bộ xuất thiếu đáp án và đúng/sai của lượt quiz |
| Hỏi Snoop và đọc câu trả lời | 05, một dòng tin nhắn | ma_tin, cau_hoc_vien_viet, cau_ai_tra_loi, agent_tra_loi | Có output AI. Thiếu sự kiện đọc xong và xác nhận hiểu |
| Bạn học AI lên tiếng | 06, một dòng hiển thị | loi_ai_ma, agent, vi_tri_trong_video_giay | Biết lời được hiện. Thiếu xác nhận người học đã đọc |
| Trả lời bạn học AI | 05, kieu=reply | dang_tra_loi_loi_ai_ma, loi_ai_dang_duoc_tra_loi | Có tương tác. Phải đọc nội dung để biết độ sâu |
| Bôi đen slide rồi bấm hỏi | 05, mẫu câu tự điền | cau_hoc_vien_viet | Nhận diện mẫu câu. Thiếu event click và nguồn gõ/dán nên có thể nhầm ý chủ động |
| Viết Sổ hiểu bài và nhờ nhận xét | 07 bản cuối + 08 so_hieu_bai_reviewed | hoc_vien_viet, so_lan_nho_nhan_xet, lan_nho_nhan_xet | Có bản viết và phản hồi. Thiếu lịch sử bản nháp để chứng minh tiến bộ |

## Trải nghiệm cần người học bổ sung

Chờ ảnh câu hỏi Snoop và câu trả lời từ mỗi thành viên, cùng một câu nhận xét giá trị thực tế. Chưa có bằng chứng dùng thử. Khi có ảnh, lưu trong `work/img/` và dẫn vào đây.

## Core Action Card

Core job là chuẩn bị đủ kiến thức và nhận ra chỗ chưa hiểu để tham gia buổi học tiếp theo có hiệu quả.

| Phạm vi | Core action · người, việc, đối tượng, điều kiện xong | Core value event | Giá trị |
|---|---|---|---|
| Preclass | Người học tự giải thích một ý trọng tâm của bài và xử lý chỗ vướng, xong khi giải thích được hoặc áp dụng đúng vào câu mới | Bản giải thích hoặc bài kiểm tra chuyển giao đạt rubric | Có bằng chứng hiểu và vận dụng. Log hiện tại chỉ có proxy |
| Video | Người học tiếp thu một phần bài, xong khi tự diễn đạt ý và trả lời đúng câu kiểm tra | Kiểm tra sau xem đạt | Độ phủ ≥80% là điều kiện tiếp xúc nội dung, chưa xác nhận hiểu |
| Trợ giảng AI | Người học làm rõ một vướng mắc, xong khi giải thích lại hoặc giải được câu liên quan | teach_back_passed hoặc transfer_question_correct cần bổ sung | Câu AI trả lời chỉ là đầu ra. Tin hỏi sâu/nêu ý cho tín hiệu gần giá trị hơn |
| Sổ hiểu bài | Người học viết lại ý chính bằng lời mình và sửa phần sai, xong khi bản viết đạt rubric | Bản sửa đạt rubric, sau đó ôn lại đúng | Lưu bản viết là output. Data chưa có điểm chuẩn hoá hay phiên bản trước/sau |

## Nhịp tự nhiên

Core action thường gắn với phần bài mới và các đợt chuẩn bị trước lớp. Chọn tuần làm cửa sổ đo thử vì có thể bao phủ nhiều lần chuẩn bị bài. Với lịch lớp thực tế, cần đổi sang nhịp từng buổi và đo độ nhạy.

Trong 595 người hoạt động, trung vị chỉ có 2 ngày hoạt động trong cửa sổ 7/10–30/11. Video ngày học 1 được xem từ 3/11 tới 30/11, ngày học 8 từ 15/11 tới 30/11. Cùng một ngày học được xem trên nhiều ngày lịch, nên `ngay_hoc` không thể thay cho ngày diễn ra lớp. Log hành động dồn vào 09 giờ (7,969 dòng), và vẫn có 7,246 dòng lúc 22–23 giờ. Đây là số event, dễ bị tần suất flush chi phối.

Số người lần đầu chạm độ phủ 80% trong tuần 9/11 là 122, tuần 16/11 là 95. Hai tuần đầy đủ này cho thấy cần xem theo đợt. Chưa có lịch lớp để xác nhận nhịp tự nhiên. DAU có thể dùng vận hành, còn retention của bài dùng tuần.

Gate 1 còn thiếu trải nghiệm và ảnh thật của các thành viên.
