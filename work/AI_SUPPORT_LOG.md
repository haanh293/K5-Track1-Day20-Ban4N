# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| Chặng 1 | Kiểm tra cột/giá trị thật của 8 file CSV và thống kê phân bố ngày–giờ từ `02_app_sessions.csv` & `04_video_events.csv`. | Số thống kê bước 3 ở Chặng 1 ban đầu tính trên toàn bộ file gốc (chưa tách nhóm `dev` / tài khoản nội bộ sẽ lọc ở Chặng 2); ở bước đọc app ban đầu chưa tự tách rõ đâu là hành vi có log và đâu là tính năng mới xuất hiện sau mốc 30/11. | Ghi chú minh bạch số Chặng 1 là quan sát sơ bộ trước bước lọc ở Chặng 2; đối chiếu trực tiếp giao diện hiện tại với `data-dictionary.md` để bổ sung mục phát hiện tính năng mới (Streak, Checkpoint trên Trang chủ, Ghi chú tự do, đánh giá Snoop) và tự soát lại toàn bộ câu chữ Core Action & Kết luận nhịp theo GATE 1. |
