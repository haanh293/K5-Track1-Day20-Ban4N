# AI Support Log

| Chặng | Dùng AI làm gì | Sai hoặc giới hạn phát hiện | Cách xử lý |
|---|---|---|---|
| 1 | Codex gpt-6.1-sol đọc từ điển, dựng core action và nhịp | Data không có lịch lớp, ảnh trải nghiệm | Ghi nhịp tuần là giả định, chờ ảnh thật |
| 2 | Viết code hợp khoảng, cohort và dashboard | video_ended có 90 cặp chưa đạt 80%; có 31 cặp thiếu độ dài | Dùng hợp khoảng, tách chưa đo được; kiểm đọc AI 10 cặp, chờ người kiểm tay |
| 3 | Đọc mẫu 50, gắn 300 tin, 157 tin pro và dự đoán phiếu 30 | Thiếu gold, ngữ cảnh màn xem rút gọn, nguy cơ nâng đáp ngắn thành kiến tạo | Lưu nhãn model riêng, để trống nhãn người, chuẩn bị v2 và quy trình holdout |
| 4 | Chân dung, chấm 20 phản hồi, so mẫu | Snoop trả lệch quiz ở T00918, lặp đáp ở T01728 | Dẫn mã từ hai người, đề xuất kiểm tra giải thích lại |

Code chạy cục bộ. Script model_assignments.py lưu quyết định Codex trong phiên, không thay thế inference cho dữ liệu mới. Chưa xác nhận cài đặt sử dụng dữ liệu của phiên AI. Nhóm cần bổ sung lựa chọn tự quyết và kiểm thực tế trước khi nộp.

Cập nhật theo main 30c9d95 có ba cột nhãn con người, đánh giá từng cặp và khớp cả ba. Tóm tắt Gemini Flash từ main được lưu riêng trong main-reference.json. File nhãn trên main hiện chỉ có header, nên các bảng và biểu đồ nhánh này tiếp tục dùng nhãn Codex có mã tin. Không thực hiện lượt gọi Gemini trong phiên này. Kết luận H2 được sửa về cần kiểm ở cấp người.

Theo yêu cầu người dùng, Codex gpt-6.1-sol đọc lại 30 tin cùng lời AI được trả lời và phản hồi trước trong cùng hội thoại để điền nhan_nguoi_3. Ghi nguồn và lý do ngắn trong ghi_chu. Ba câu trùng nguyên văn nội dung mẫu nút T01544/T01075/T01068 được đánh dấu nghi chép theo luật 10. Nhãn của người 3 là nhãn AI hỗ trợ và cần người dùng kiểm lại. Baseline v1 giữ đúng kết quả trước đó để đánh giá sau khi nhóm chốt.

Đồng bộ main a5979b2 có đủ N1/N2/N3 và nhãn chốt. Nhãn N3 giữ nguyên giá trị từ bản AI hỗ trợ, ghi chú lấy theo bản nhóm chốt trên main. Codex v1 khớp 24/30, tách dev 13/15 và test 11/15. Báo cáo Gemini trên main ghi 27/30 và 25/30 cho v1/v2, chưa có dự đoán cấp tin để tái kiểm.

Kiểm lại Chặng 4 đã sửa nhãn pro T01432 theo nhãn chốt, nâng điểm đáp ứng T00885 từ 0 lên 1 sau khi đọc lại yêu cầu, bổ sung vị trí hỏi và dấu vết video/sổ theo từng pro user. Nhãn sâu sau đối chiếu là 38/157. Bảng pro-labels.csv ghi nguồn nhãn từng tin. Baseline Codex và mẫu model 300 tin giữ kết quả gốc để đánh giá.
