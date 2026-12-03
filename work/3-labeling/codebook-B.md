# Bộ nhãn B · Nhu cầu người học

Lấy 50 tin từ tập đã lọc và cửa sổ chung bằng `random.Random(50).sample(valid(chat),50)`. Codex đọc cả 50 tin trước khi thiết kế năm nhãn dưới đây. Mã mẫu và kết quả ở `sample50-labels.csv`.

| Nhãn | Định nghĩa | Ví dụ 1 | Ví dụ 2 | Phân xử |
|---|---|---|---|---|
| khai_niem | Cần hiểu định nghĩa, cơ chế hoặc phân biệt các ý kiến thức | T01802 | T01858 | Cách triển khai cụ thể thuộc van_dung |
| van_dung | Cần dùng kiến thức vào thiết kế, triển khai hoặc đánh giá một tình huống | T01658 | T01696 | Câu gắn quiz/lab đang làm ưu tiên bai_tap |
| bai_tap | Cần đề, đáp án, gợi ý hoặc giải thích lựa chọn trong quiz/lab | T00756 | T00966 | Hỏi khái niệm không gắn bài đang làm thuộc khai_niem |
| dinh_huong_hoc | Cần tìm tài liệu, tổng quan phần học hoặc hỗ trợ hành trình lớp | T02128 | T00524 | Tóm tắt phạm vi học thuộc đây, giải thích một cơ chế thuộc khai_niem |
| khac | Giao tiếp không có mục tiêu học hoặc dò hệ thống, gồm tin chưa có nhu cầu xác định | T00737 | T01977 | Hỏi cách viết system prompt để học thuộc khai_niem, đòi prompt vận hành thuộc khac |

Mỗi tin một nhãn. Ưu tiên bai_tap khi có đích quiz rõ, tiếp theo dinh_huong_hoc nếu cần điều hướng/tài nguyên, tiếp theo van_dung nếu có yêu cầu áp dụng, còn lại khai_niem. Chỉ dùng khac khi không xác định mục tiêu học.

Nhãn khac có 3/50 = 6%, dưới ngưỡng 10%. Nhãn B độc lập với A. Một câu bấm nút vẫn có nhu cầu giải thích khái niệm. Theo từng nhãn, đội sản phẩm lần lượt cải thiện ví dụ khái niệm, hướng dẫn triển khai, hỗ trợ bài tập, đường dẫn học và xử lý ngoài mục tiêu.
