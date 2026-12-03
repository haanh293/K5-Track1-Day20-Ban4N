# AI Support Log

| Chặng | Dùng AI làm gì | Sai hoặc giới hạn phát hiện | Cách xử lý |
|---|---|---|---|
| 1 | Codex gpt-6.1-sol đọc từ điển, dựng core action và nhịp | Data không có lịch lớp, ảnh trải nghiệm | Ghi nhịp tuần là giả định, chờ ảnh thật |
| 2 | Viết code hợp khoảng, cohort và dashboard | video_ended có 90 cặp chưa đạt 80%; có 31 cặp thiếu độ dài | Dùng hợp khoảng, tách chưa đo được; kiểm đọc AI 10 cặp, chờ người kiểm tay |
| 3 | Đọc mẫu 50, gắn 300 tin, 157 tin pro và dự đoán phiếu 30 | Thiếu gold, ngữ cảnh màn xem rút gọn, nguy cơ nâng đáp ngắn thành kiến tạo | Lưu nhãn model riêng, để trống nhãn người, chuẩn bị v2 và quy trình holdout |
| 4 | Chân dung, chấm 20 phản hồi, so mẫu | Snoop trả lệch quiz ở T00918, lặp đáp ở T01728 | Dẫn mã từ hai người, đề xuất kiểm tra giải thích lại |

Code chạy cục bộ. Không gọi API gắn nhãn khác. Script model_assignments.py lưu quyết định Codex trong phiên, không thay thế inference cho dữ liệu mới. Chưa xác nhận cài đặt sử dụng dữ liệu của phiên AI. Hai người cần bổ sung lựa chọn tự quyết và kiểm thực tế trước khi nộp.
