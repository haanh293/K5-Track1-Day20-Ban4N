# Đánh giá nhãn

Model là Codex gpt-6.1-sol trong phiên làm việc này. Mẫu chính là 300 tin ngẫu nhiên, seed 20, trong 1.656 tin sau lọc và giới hạn 7/10–30/11. Việc giới hạn thời gian giúp khớp dashboard, kết quả chỉ đại diện cửa sổ đó. Seed 50 dùng riêng để dựng B. Bốn pro user có tổng 157 tin, gắn A riêng trong `pro-labels.csv`. Chỉ lưu mã và nhãn.

## Phần chờ hai người

Hai thành viên cần gắn riêng 30 tin trên `data/hand_label_sheet.csv`, trao đổi rồi chốt. Đề yêu cầu thao tác này do con người thực hiện độc lập. `hand-labels.csv` hiện chứa mã và cột nhãn để trống. `model-v1-hand.csv` là nhãn model, chỉ xem sau khi tự gắn xong.

| So sánh | Kết quả | Trạng thái |
|---|---|---|
| Người 1 với người 2 | Chưa có | Chờ hai người gắn |
| v1 với nhãn chốt, 30 tin | Chưa có | Có dự đoán v1, thiếu gold |
| v2 với nhãn chốt, 15 tin giữ lại | Chưa có | Chờ lỗi 15 tin đầu để sửa v2 |

Bảng nhầm lẫn và ba tin model sai cần nhãn chốt trước khi kết luận. Có thể rà soát T01993 vì thiếu ngữ cảnh, T01432 vì lập luận còn mơ hồ, T00866 vì đáp ngắn dễ bị nâng thành kiến tạo. Đây là các ca cần kiểm, chưa gọi là lỗi đã xác nhận.

## Phân bố mẫu 300

| Nhãn A | Tin | Tỷ lệ |
|---|---|---|
| tu_hoi | 117 | 39.00% |
| hoi_sau | 39 | 13.00% |
| bam_nut | 95 | 31.67% |
| dap_ngan | 22 | 7.33% |
| coc_loc | 13 | 4.33% |
| neu_y_rieng | 10 | 3.33% |
| ngoai_bai | 4 | 1.33% |

| Nhãn B | Tin | Tỷ lệ |
|---|---|---|
| khai_niem | 196 | 65.33% |
| van_dung | 27 | 9.00% |
| dinh_huong_hoc | 21 | 7.00% |
| bai_tap | 38 | 12.67% |
| khac | 18 | 6.00% |

Trong mẫu có 49/300 tin hỏi sâu hoặc nêu ý riêng. Phân bố là ước lượng do model chưa được kiểm chuẩn. Thẻ AI của dashboard vẫn bỏ hai mẫu nút rõ ràng và tính cộc lốc, để có thể tính trên toàn bộ tin. Chưa áp tỷ lệ nhãn mẫu thành số người học sâu.

Gate 3 đang chờ nhãn con người, agreement, confusion matrix và lần chạy v2 trên holdout.
