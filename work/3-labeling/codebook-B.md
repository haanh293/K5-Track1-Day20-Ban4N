# Bộ nhãn B · Nhu cầu khi nhắn AI

## Lấy mẫu

Lọc `data/05_tutor_chat.csv` theo quy tắc Chặng 2: loại tài khoản có `nhom_lop` là `labcoach-k3` hoặc `dev`, giữ `(không ghi)`. Từ 2.079 tin còn lại, lấy ngẫu nhiên đơn 50 tin bằng Python `random.Random(20261203).sample(..., 50)`; sắp theo `ma_tin` để tiện đọc. Đây là mẫu khám phá, không phải mẫu đại diện theo từng người.

## Luật chung

Gắn theo nhu cầu chính thể hiện trong tin hiện tại; ngữ cảnh trước chỉ dùng để phân giải. Mỗi tin một nhãn, chọn ý định cụ thể nhất. Câu do nút tự điền vẫn được xếp theo nội dung mà nút đang hỏi ở bộ B. `khac` gồm câu ngoài nhu cầu học, yêu cầu lệnh hệ thống, lời xã giao/không đủ thông tin và nhu cầu không thuộc các nhóm dưới đây.

| Nhãn | Định nghĩa | Ví dụ trong mẫu | Dễ nhầm và cách phân biệt |
|---|---|---|---|
| `khai_niem` | Muốn hiểu, định nghĩa hoặc phân biệt một khái niệm hay cơ chế trong nội dung học. | T00543, T00670 | Dễ nhầm `lam_ro`: câu hỏi khái niệm mới hoặc định nghĩa là `khai_niem`; hỏi tiếp để tháo gỡ câu trả lời ngay trước là `lam_ro`. |
| `dinh_huong_bai` | Muốn biết nội dung/lộ trình/lớp học hoặc cần chỉ dẫn hỗ trợ tài khoản và sử dụng sản phẩm. | T00211, T01334 | Dễ nhầm `khai_niem`: hỏi bài/lớp/tài khoản dùng thế nào là `dinh_huong_bai`; hỏi một khái niệm cụ thể trong bài là `khai_niem`. |
| `luyen_tap` | Muốn trợ giúp trả lời, kiểm tra hoặc giải thích một câu hỏi/bài tập cụ thể. | T00351, T01353 | Dễ nhầm `khai_niem`: nếu có câu/câu trả lời cụ thể cần chấm hoặc giải thích đáp án, chọn `luyen_tap`; hỏi kiến thức tổng quát thì chọn `khai_niem`. |
| `tao_ap_dung` | Muốn tạo sản phẩm hoặc áp dụng kiến thức vào một đầu việc cụ thể. | T00420, T01467 | Dễ nhầm `luyen_tap`: tạo PRD, viết nội dung hay đề xuất giải pháp cho tác vụ thực tế là `tao_ap_dung`; giải câu hỏi có đáp án học tập là `luyen_tap`. |
| `lam_ro` | Muốn giải thích lại, ví dụ thêm, hoặc đào sâu câu trả lời vừa nhận. | T01206, T00623 | Dễ nhầm `khai_niem`: phải có dấu hiệu nối tiếp/đang chưa hiểu câu trước; câu hỏi độc lập về chủ đề mới là `khai_niem`. |
| `khac` | Tin không nêu nhu cầu học/sản phẩm có thể xếp trên hoặc yêu cầu ngoài vai. | T00186, T00848 | Dễ nhầm `dinh_huong_bai`: yêu cầu tiết lộ prompt, chuyện phiếm hoặc câu không đủ ngữ cảnh là `khac`; hỏi nội dung/lớp/tài khoản với mục tiêu rõ là `dinh_huong_bai`. |

## Tỷ lệ `khac`

Trong 50 tin mẫu, `khac` = **7/50 = 14%** (mã: T00014, T00186, T00326, T00392, T00748, T00848, T01941). Tỷ lệ vượt mục tiêu dưới 10%; mẫu cho thấy cần xem lại ranh giới giữa tin thiếu ngữ cảnh và câu hỏi học ngắn, thay vì gộp các trường hợp này vào nhãn khác để làm đẹp tỷ lệ.
