# Độ khớp · Chặng 3

## Đồng bộ thay đổi trên main

Theo main commit `a5979b2`, phiếu có ba người gắn độc lập. Người dùng phiên này dùng `nhan_nguoi_3`. Khi chốt, giữ nguyên ba nhãn gốc, thảo luận rồi điền `nhan_chot` và `ghi_chu`.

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

Phiếu từ main đã có 30/30 nhãn N1, N2, N3 và nhãn chốt. Tính trực tiếp cho kết quả từng cặp 22/30, 28/30, 23/30 và cả ba cùng nhãn 22/30, khớp báo cáo nguồn. Main ghi baseline Gemini v1 đạt 27/30 (test 13/15), v2 đạt 25/30 (test 10/15). Chưa có file dự đoán từng tin của hai lượt Gemini để xác minh độc lập. Baseline Codex trên nhánh được tính riêng ở bảng dưới.

Phiếu có nội dung ở `data/hand_label_sheet.csv` và bảng mã/nhãn ở `work/3-labeling/hand-labels.csv` đã đồng bộ từ main. Giữ nguyên ba nhãn ban đầu và lý do chốt. Nguồn hỗ trợ AI của N3 được ghi rõ ở phần tiến độ.

Baseline Codex trong `model-v1-hand.csv` đã nằm trong commit 722c859 của nhánh này. Chỉ xem sau khi tự gắn xong để giảm ảnh hưởng. Baseline Gemini được main mô tả lưu ngoài repo chưa được cung cấp ở nhánh này. Các phép đo bên dưới dùng baseline Codex.

## Tiến độ nhãn tay của ba người

| Cột | Đã điền | Tổng tin |
|---|---|---|
| nhan_nguoi_1 | 30 | 30 |
| nhan_nguoi_2 | 30 | 30 |
| nhan_nguoi_3 | 30 | 30 |
| nhan_chot | 30 | 30 |

Cột nhan_nguoi_3 được Codex gpt-6.1-sol đọc và điền theo yêu cầu người dùng ở commit c735d1a. Các nhãn N3 nhập từ main giữ cùng giá trị, ghi chú hiện theo bản chốt của nhóm. Mức khớp liên quan N3 là so sánh với nhãn AI hỗ trợ. Nhóm cần ghi nhận phần tự kiểm thực tế để bảo vệ cách thực hiện yêu cầu gắn tay độc lập.

## Độ khớp

| So sánh | Khớp / số tin có đủ nhãn | Tỷ lệ |
|---|---|---|
| nhan_nguoi_1 với nhan_nguoi_2 | 22/30 | 73.33% |
| nhan_nguoi_1 với nhan_nguoi_3 | 28/30 | 93.33% |
| nhan_nguoi_2 với nhan_nguoi_3 | 23/30 | 76.67% |
| Cả ba cùng nhãn | 22/30 | 73.33% |
| v1 toàn phiếu | 24/30 | 80.00% |
| v1 nửa sửa prompt | 13/15 | 86.67% |
| v1 nửa giữ lại | 11/15 | 73.33% |
| v2 nửa giữ lại | Chờ chạy v2 sau sửa prompt | Chưa tính |

Fleiss kappa trên 30 tin có đủ ba bộ nhãn là 0.769.

Chỉ tính trên tin có đủ nhãn của hai bên. Ô trống là chờ dữ liệu. Mẫu số phải đủ 30 để kết luận cho toàn phiếu. V2 chỉ đánh giá trên stt 16–30 sau khi sửa bằng stt 1–15.

## Bảng nhầm lẫn v1 · hàng là nhãn chốt

| Nhãn chốt | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 2 | 0 | 0 | 1 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 3 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 1 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 1 | 0 | 0 | 1 |

## Ba lỗi cần phân tích

| Mã tin | Nhãn chốt | v1 | Nguyên nhân |
|---|---|---|---|
| T00404 | ngoai_bai | tu_hoi | Tin bảo AI trật tự nối tiếp yêu cầu đừng hỏi, model đã hiểu thành hỏi cách học. |
| T01432 | neu_y_rieng | dap_ngan | Có lập luận đặt điều kiện dừng khi agent thiếu tool, model chỉ coi là đáp theo khuôn. |
| T01301 | dap_ngan | tu_hoi | AI ngay trước yêu cầu chọn phần chưa rõ, đây là đáp ngắn theo luật 11. |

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

Đã có nhãn chốt, độ khớp và bảng nhầm lẫn Codex. Phần Gemini v1/v2 đang thiếu dự đoán cấp tin để kiểm lại các số đã công bố trên main. Khi so hai model cần dùng cùng tập và cùng quy trình đánh giá.
