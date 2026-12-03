# Các phần cần nhóm hoàn tất

1. Mỗi thành viên tự đăng nhập Preclass, làm đủ thao tác Chặng 1, chụp câu hỏi Snoop và câu trả lời, ghi cảm nhận thật. Bổ sung ảnh và nhận xét vào 1-product.md.
2. Cột nhan_nguoi_3 đã có 30 nhãn do Codex đọc và điền theo yêu cầu bạn, có nguồn và lý do trong ghi_chu. Bạn cần tự đọc lại từng tin và xác nhận hoặc chỉnh nhãn để thực hiện phần gắn tay của lab. Người 1 và 2 vẫn cần gắn riêng. Đọc tin ở data/hand_label_sheet.csv rồi ghi vào work/3-labeling/hand-labels.csv. Khi nhóm chốt, giữ các nhãn ban đầu và phần ghi nguồn AI trong ghi_chu. Baseline Codex đã có trên nhánh, chỉ xem sau khi tự gắn xong.
3. Tự kiểm 10 cặp người × video trong 2-metrics-dashboard.md. Bảng hiện là kiểm đọc của AI. Ghi người kiểm và số khớp thật.
4. Sau khi có nhãn, chạy python work/build_report.py để cập nhật độ khớp từng cặp, khớp cả ba và bảng nhầm lẫn với baseline Codex. Phân tích lỗi stt 1–15 để sửa prompt, đóng băng rồi đo v2 trên stt 16–30. Các số này đang chờ nhãn người.
5. Xác nhận công cụ AI có chế độ không dùng dữ liệu để huấn luyện theo yêu cầu lab. Đối chiếu AI hiện dùng cùng phân tích và có ghi giới hạn kiểm độc lập.
6. Điền tên/GitHub/phân công của ba thành viên trong TEAM.md. Chia nhau đọc lại đủ bốn pro user và cùng hiểu mọi metric để bảo vệ. Chọn các luật, ngưỡng do Codex đề xuất hoặc yêu cầu chỉnh theo quyết định của nhóm.
7. Kiểm tra ảnh dashboard, bổ sung các phần trên rồi push repo và nộp link LMS trước 23:59 ngày 4/12/2026.

Các file báo cáo hiện là bản phân tích có bằng chứng kèm trạng thái phần chờ, chưa đủ mọi gate để nộp nguyên trạng.

Để dùng lại đúng kết quả Gemini trên main, cần bản labels.csv có 300 mã và nhãn, codebook B bảy nhãn đã điền, danh sách/luật loại 80 tài khoản, cửa sổ và mẫu số KPI cùng baseline 30 tin. Bản main hiện thiếu các dữ liệu này. Báo cáo và dashboard đang dùng bộ Codex có thể tái tính, xem bảng đối chiếu trong agreement.md.
