# Độ khớp · Chặng 3

## Đồng bộ thay đổi trên main

Theo main commit `30c9d95`, phiếu có ba người gắn độc lập. Người dùng phiên này dùng `nhan_nguoi_3`. Khi chốt, giữ nguyên ba nhãn gốc, thảo luận rồi điền `nhan_chot` và `ghi_chu`.

Bản main ghi kết quả Gemini Flash, seed 2026, nhưng `origin/main:work/3-labeling/labels.csv` tại commit trên chỉ có header. Chưa có danh sách 300 mã tin, nhãn cấp tin hoặc roster 80 tài khoản loại. Lưu tóm tắt nguồn trong `main-reference.json` để đối chiếu. Các số Gemini dưới đây là số ghi trong báo cáo nguồn, chưa tái kiểm bằng data cấp tin.

| Hạng mục | Bản main · tóm tắt chưa kiểm lại | Nhánh này · có thể tái tính |
|---|---|---|
| Model | Gemini Flash | Codex gpt-6.1-sol |
| Seed mẫu 300 | 2026 | 20 |
| Tin trước lấy mẫu | 2027 | 1.656 trong 7/10–30/11 |
| Loại tài khoản | 80 | 26 dev/labcoach. Giữ 53 thiếu tên |
| Tin hỏi sâu/nêu ý | 57/300 = 19,00% | 49/300 = 16,33% |
| Bộ B | 7 nhãn, thiếu codebook đã điền trên main | 5 nhãn có định nghĩa và ví dụ |
| Thẻ AI | 29,6% loại nút/cộc lốc/ngoài bài, thiếu tử số và mẫu số | 179/595 = 30,08%, bỏ hai mẫu nút, vẫn tính tin ngắn |

Nếu bỏ cả 53 tài khoản thiếu tên cùng dev/labcoach thì tổng loại là 79, còn 2.049 tin chat trên toàn lịch sử. Lựa chọn này vẫn chưa tái tạo được 80 tài khoản và 2.027 tin trong bản main. Vì vậy chưa có căn cứ đổi bộ lọc hiện hành theo số tóm tắt đó.

## Dữ liệu đánh giá hiện hành

Model là Codex gpt-6.1-sol trong phiên làm việc này. Mẫu chính là 300 tin ngẫu nhiên, seed 20, trong 1.656 tin sau lọc và giới hạn 7/10–30/11. Việc giới hạn thời gian giúp khớp dashboard, kết quả chỉ đại diện cửa sổ đó. Seed 50 dùng riêng để dựng B. Bốn pro user có tổng 157 tin, gắn A riêng trong `pro-labels.csv`. Chỉ lưu mã và nhãn.

Ba người tự gắn trên phiếu có nội dung `data/hand_label_sheet.csv`, sau đó chép mã và các cột nhãn sang `work/3-labeling/hand-labels.csv`. Có thể dùng trực tiếp file work để ghi nhãn sau khi đọc tin ở data. File work đã có đủ `nhan_nguoi_1`, `nhan_nguoi_2`, `nhan_nguoi_3` và `nhan_chot`.

Baseline Codex trong `model-v1-hand.csv` đã nằm trong commit 722c859 của nhánh này. Chỉ xem sau khi tự gắn xong để giảm ảnh hưởng. Baseline Gemini được main mô tả lưu ngoài repo chưa được cung cấp ở nhánh này. Các phép đo bên dưới dùng baseline Codex.

## Tiến độ nhãn tay của ba người

| Cột | Đã điền | Tổng tin |
|---|---|---|
| nhan_nguoi_1 | 0 | 30 |
| nhan_nguoi_2 | 0 | 30 |
| nhan_nguoi_3 | 30 | 30 |
| nhan_chot | 0 | 30 |

Cột nhan_nguoi_3 được Codex gpt-6.1-sol đọc và điền theo yêu cầu người dùng. Các ghi chú bắt đầu N3 AI hỗ trợ ghi nguồn và lý do. Mức khớp liên quan N3 là so sánh với nhãn AI hỗ trợ. Yêu cầu gắn tay độc lập của lab còn cần người 3 tự kiểm và ghi nhận cách thực hiện.

## Độ khớp

| So sánh | Khớp / số tin có đủ nhãn | Tỷ lệ |
|---|---|---|
| nhan_nguoi_1 với nhan_nguoi_2 | Chờ nhãn | Chưa tính |
| nhan_nguoi_1 với nhan_nguoi_3 | Chờ nhãn | Chưa tính |
| nhan_nguoi_2 với nhan_nguoi_3 | Chờ nhãn | Chưa tính |
| Cả ba cùng nhãn | Chờ nhãn | Chưa tính |
| v1 toàn phiếu | Chờ nhãn | Chưa tính |
| v1 nửa sửa prompt | Chờ nhãn | Chưa tính |
| v1 nửa giữ lại | Chờ nhãn | Chưa tính |
| v2 nửa giữ lại | Chờ chạy v2 sau sửa prompt | Chưa tính |

Chỉ tính trên tin có đủ nhãn của hai bên. Ô trống là chờ dữ liệu. Mẫu số phải đủ 30 để kết luận cho toàn phiếu. V2 chỉ đánh giá trên stt 16–30 sau khi sửa bằng stt 1–15.

## Bảng nhầm lẫn v1 · hàng là nhãn chốt

| Nhãn chốt | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |
| ngoai_bai | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |
| bam_nut | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |
| dap_ngan | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |
| tu_hoi | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |
| hoi_sau | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |
| neu_y_rieng | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ | Chờ |

## Ba lỗi cần phân tích

| Mã tin | Nhãn chốt | v1 | Nguyên nhân |
|---|---|---|---|
| Chờ nhãn chốt |  |  |  |

Bảng trên cập nhật khi chạy `python work/build_report.py`. Đọc nhanh riêng đánh giá bằng `python work/3-labeling/evaluate.py`. Có thể rà soát T01993 vì thiếu ngữ cảnh, T01432 vì lập luận còn mơ hồ, T00866 vì đáp ngắn dễ bị nâng thành kiến tạo. Cần nhãn chốt để gọi một trường hợp là lỗi.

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

## Tóm tắt A từ bản main để đối chiếu

| Nhãn A | Tin Gemini · main | Tin Codex · nhánh này |
|---|---|---|
| coc_loc | 23 | 13 |
| ngoai_bai | 21 | 4 |
| bam_nut | 92 | 95 |
| dap_ngan | 11 | 22 |
| tu_hoi | 96 | 117 |
| hoi_sau | 40 | 39 |
| neu_y_rieng | 17 | 10 |

Hai mẫu có seed và tập nguồn khác nhau, nên khác biệt phân bố chưa đo độ đúng của hai model. Bộ B trên main có bảy nhãn, còn codebook-B.md trên main đang trống. Bản này dùng năm nhãn có đầy đủ luật trong repo.

Giả thuyết H2 của Chặng 2 còn cần so ở cấp người. Tỷ lệ nhãn toàn mẫu chỉ cung cấp phân bố tin. Để đo thẻ chủ động AI theo định nghĩa main cần nhãn cấp tin trên toàn tập và mẫu số cùng cửa sổ. Thẻ hiện tại được ghi rõ có tin ngoài mẫu nút, vẫn tính cộc lốc.

Gate 3 đang chờ nhãn con người, agreement, confusion matrix và lần chạy v2 trên holdout.
