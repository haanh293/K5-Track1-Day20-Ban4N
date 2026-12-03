# Chặng 2 · Đo và dựng dashboard

## Luật tính trước khi tổng hợp

Chọn cửa sổ giờ Việt Nam 7/10–30/11/2026, bao gồm hai đầu. Đây là khoảng bắt đầu chung của 02, 04, 05, 06. Sổ tính riêng từ 17/11. Loại nhóm `dev` và `labcoach-k3`. Nhóm thiếu tên giữ lại vì thiếu metadata chưa chứng minh tài khoản thử. Hành vi bất thường chỉ dùng để rà soát.

Active là có ít nhất một dòng 02/04/05/08 hoặc bản viết 07 trong cửa sổ. Riêng 06 là hiển thị tự động nên chỉ dùng phân tích exposure. Một người chỉ có chat vẫn được tính. Tất cả tỷ lệ liên tính năng dùng cùng tập người và khoảng thời gian tương ứng.

Lượt xem là cặp `ma_hv × video` trong cửa sổ. Gộp mọi đoạn đã phát của cặp, cắt về [0, độ dài], lấy hợp các khoảng. Đạt khi hợp độ dài ≥80% video. Đoạn trống cho biết chưa ghi nhận phần mới. Sáu video thiếu độ dài tạo 31 cặp chưa đánh giá được. Người xem tiếp từ trước cửa sổ có thể bị đánh giá thấp. `complete_at` là thời điểm flush đầu tiên đạt ngưỡng.

## Bộ metric

Nguồn đang tính trên nhánh này là dữ liệu 01–08 và nhãn Codex tại `labels.csv`. Bản agreement trên main commit 30c9d95 có tóm tắt Gemini Flash, nhưng file labels.csv ở commit đó có 0 dòng nhãn. Bảng đối chiếu trong `3-labeling/agreement.md` ghi các khác biệt về seed, lọc, cửa sổ và mẫu số. Chưa xác lập các tỷ lệ 29,6% / 34,7% từ bản main bằng dữ liệu cấp tin.

| # | Metric | Giá trị | Nguồn và cột | Loại | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation 7 ngày | 167/538 = 31.04% | 02/04/05/07/08 thời điểm hành động đầu + 03 độ dài + 04 đoạn xem | Proxy outcome tiếp xúc | Lần đầu đạt 80% một video trong 7 ngày từ hành động đầu quan sát |
| 2 | Độ sâu xem video | 2096/4950 = 42.34% | 03 video, do_dai_giay + 04 ma_hv, video, cac_doan_da_xem | Output | Phần nội dung tiếp xúc có loại trùng |
| 3 | Retention tuần 1 | 54/163 = 33.13% | Nguồn activation + thời điểm lần đầu đạt 80% từng video | Proxy outcome tiếp tục học | Quay lại đạt giá trị tiếp xúc ở tuần kế |
| 4 | North Star tạm thời | 95 người, tuần 16–22/11, so 122 tuần trước | 03/04 và complete_at | Proxy outcome | Số người chạm ngưỡng tiếp xúc video trong tuần. Cần thay bằng chuẩn bị bài đạt rubric |
| 5 | Dùng AI tự viết | 179/595 = 30.08% | 05 ma_hv, cau_hoc_vien_viet, thoi_diem_vn | Output, chỉ báo sớm | Bỏ hai mẫu nút rõ ràng, vẫn tính lời chào/cộc lốc. Chưa bằng học sâu |
| 6 | Viết sổ sau ra mắt | 26/317 = 8.20% | 07 hoc_vien_viet, tao_luc_vn + tập active sau 17/11 | Output | Ý do người học viết, phù hợp core action tự diễn đạt |
| 7 | Nhờ nhận xét lặp | 37/103 = 35.92% | 07 so_lan_nho_nhan_xet | Proxy outcome sửa hiểu biết | ≥2 lượt nhận xét trên bản viết. Có thể bấm lại, cần lịch sử sửa để xác minh |
| 8 | Độ trễ AI p95 | 5.57 giây / 1656 tin có latency | 05 do_tre_ms | Output, guardrail | Cảnh báo chi phí trải nghiệm khi khuyến khích hỏi sâu |

Outcome mục tiêu là hiểu và vận dụng trước lớp. Data chưa đo trực tiếp outcome đó. Bài chọn proxy outcome để tính từ data hiện có, nêu rõ điều kiện tiếp xúc hoặc hành vi gần giá trị và giới hạn suy luận. Tracking bổ sung sẽ giúp xác nhận mối liên hệ với hiểu bài.

Activation bắt đầu từ ngày có hành động đầu quan sát trong cửa sổ, sự kiện activation là lần đầu đạt ≥80% một video trong 7 ngày [ngày 0, ngày 7). Chỉ lấy người bắt đầu tới 23/11 để đủ quan sát. Mốc này bị cắt trái với người đã dùng trước 7/10, nên tên chính xác là activation quan sát, cần lịch sử đầy đủ để gọi activation mới.

Retention đủ sáu thành phần

1. Người học đã lọc, đạt activation quan sát.
2. Mốc ngày có hành động đầu quan sát. Cùng mốc với activation.
3. Quay lại khi một video lần đầu vượt ngưỡng 80% trong kỳ. Xem lại video đã hoàn thành từ kỳ trước không được đo bởi luật này.
4. Nhịp 7 ngày theo từng người.
5. Kỳ 1 là [ngày 7, ngày 14), sau kỳ 0 [ngày 0, ngày 7).
6. Mẫu số 163 người activated, bắt đầu tới 16/11 để đủ 14 ngày. Tử số 54.

## Ba giả thuyết

1. Người tự viết hỏi AI có tỷ lệ hoàn thành video cao hơn vì làm rõ chỗ vướng.
2. Nhiều tin tự viết phản ánh học sâu hơn vì người học giải thích và hỏi tiếp.
3. Người viết sổ có vòng lặp sửa bài vì phản hồi giúp nhận ra phần thiếu.

H2 cần so số tin theo người với tỷ lệ nhãn sâu của chính người đó. Phân bố chung 300 tin chỉ mô tả tin nhắn, nên kết luận H2 được xác nhận rõ ràng trong bản main cần kiểm thêm theo người.

## Lọc tài khoản

Loại 26/2.115 tài khoản. Active giảm 598 xuống 595, tức 3 người. Nhóm thiếu tên gồm 53 tài khoản, 7 active ở cửa sổ chung. Nếu bỏ thêm nhóm này còn 2036 tài khoản và 588 active. Lựa chọn này cần xác nhận với chủ dữ liệu khi có roster UAT.

Có 1406/2.089 tài khoản chưa có dấu vết trong toàn lịch sử xuất. Danh sách tài khoản đo độ phủ triển khai, active đo hành vi sử dụng.

| Nhóm | Tài khoản | Có hành vi toàn lịch sử | Tỷ lệ |
|---|---|---|---|
| 2B | 148 | 1 | 0.68% |
| 3B | 328 | 61 | 18.60% |
| 2A | 148 | 0 | 0.00% |
| 3A | 329 | 108 | 32.83% |
| (không ghi) | 53 | 9 | 16.98% |
| AI20K Level 3-4 | 721 | 487 | 67.55% |
| AI20K Level 2 | 362 | 17 | 4.70% |

## Năm ngã rẽ

| # | Phương án chọn | Số | Phương án so | Số | Lý do |
|---|---|---|---|---|---|
| N1 | Giữ tập người học | 595 active / 2.089 tài khoản | Giữ cả dev và labcoach | 598 active / 2.115 tài khoản | Loại 5 dev + 21 labcoach-k3 theo nhóm kỹ thuật/hỗ trợ. Không suy UAT chỉ từ số tin |
| N2 | Cửa sổ chung 7/10–30/11 | 595 active | Toàn bộ lịch sử | 683 active | Dùng hành động từ 02/04/05/07/08. Riêng 02 cũng có 595, phần tăng 88 do khác thời gian |
| N3 | Cặp người × video, hợp đoạn ≥80% | 2.096/4.950 = 42.34% | Cùng mẫu số, có video_ended | 1.981/4.950 = 40.02% | Loại 31 cặp thiếu độ dài. 90 cặp ended có độ phủ thấp hơn 80%. Ngưỡng 80% là lựa chọn cần bảo vệ |
| N4 | Có viết, chia active sau 17/11 | 26/317 = 8.20% | Mở sổ, cùng mẫu số | 115/317 = 36.28% | Mở tab chưa có bản diễn đạt. Nếu chia toàn tài khoản thì 26/2.089 = 1.24% |
| N5 | ≥2 ngày có hành động | 402/595 = 67.56% | ≥2 session_started | 330/595 = 55.46% | Tránh phiên dài qua nhiều ngày hoặc nhiều phiên cùng ngày. Đây là repeat-use, retention vẫn cần cohort |

Tin AI bấm nút được nhận diện bằng hai mẫu câu từ từ điển. Thẻ tự viết bỏ hai mẫu đó, vẫn tính cộc lốc. Copy slide không có marker có thể còn lẫn. Nhãn A trong mẫu chỉ dùng ước lượng phân bố, chưa dùng xếp từng người.

## Kiểm lại 10 cặp người × video

Lấy mẫu `random.Random(20).sample(sorted(coverage),10)`. Codex đã đọc từng dòng 04 của mẫu, tính lại bằng quan sát hợp khoảng. Khớp 10/10 với code. Đây là kiểm đọc bởi AI. Nhóm cần tự kiểm tay để hoàn tất yêu cầu con người của đề.

| Người | Video | Giây hợp / độ dài | Độ phủ | Kết luận đọc | So code |
|---|---|---|---|---|---|
| HV372AC3 | d08-r1-v02 | 182.4/182.4 | 100.00% | Đạt | Khớp |
| HV6008F9 | d06-r1-v01 | 0.0/321.0 | 0.00% | Chưa đạt | Khớp |
| HV2CB4CE | d01-r1-v01 | 0.0/343.8 | 0.00% | Chưa đạt | Khớp |
| HV77E6D4 | d03-r2-v01 | 0.0/229.2 | 0.00% | Chưa đạt | Khớp |
| HVF78281 | d14-r1-v01 | 0.0/268.1 | 0.00% | Chưa đạt | Khớp |
| HV40DBB4 | d06-r1-v03 | 189.0/201.2 | 93.94% | Đạt | Khớp |
| HV0C884D | d01-r1-v01 | 0.0/343.8 | 0.00% | Chưa đạt | Khớp |
| HVA3E2F4 | d01-r1-v01 | 0.0/343.8 | 0.00% | Chưa đạt | Khớp |
| HVA200A4 | d02-r2-v01 | 0.0/352.7 | 0.00% | Chưa đạt | Khớp |
| HV233925 | d02-r2-v03 | 174.2/174.2 | 100.00% | Đạt | Khớp |

Ví dụ HV40DBB4 có nhiều đoạn xem lại. Hợp là [0,189], dài 189 giây trên 201,2 giây, đạt 93,94%. Tổng thẳng sẽ tính lặp. Bảy cặp không có đoạn hợp lệ được ghi chưa đủ bằng chứng xem, vẫn có khả năng log thiếu.

## Đối chiếu với AI

Hai câu trả lời sau do Codex gpt-6.1-sol tạo từ các bảng đã tính trong phiên này. Đây là đối chiếu cách định nghĩa trên cùng phân tích, chưa phải kiểm độc lập bằng công cụ AI thứ hai. Chế độ không dùng data huấn luyện của phiên cần người dùng xác nhận trong cài đặt trước khi coi yêu cầu môi trường của gate đã đủ.

Câu hỏi 1 · Bao nhiêu % người học xem hết video?

> Theo độ phủ hợp đoạn ≥80%, 209/590 người có dấu vết video đạt ít nhất một video, bằng 35.42%. Nếu chia cho toàn bộ 595 người hoạt động thì bằng 35.13%. Tỷ lệ cặp người × video đạt là 2.096/4.950, bằng 42.34%.

Câu hỏi 2 · Bao nhiêu % người học dùng trợ giảng AI?

> Trong cửa sổ chung, có 208/595 người gửi bất kỳ tin AI, bằng 34.96%. Bỏ hai mẫu bấm nút, còn 179/595, bằng 30.08%. Tập tự viết vẫn có thể chứa lời chào hoặc bản chép.

Các số khớp code vì dùng cùng nguồn tổng hợp. Sai khác giữa các câu trả lời có thể đến từ đơn vị người/cặp, mẫu số active/viewer và cách xử lý nút. Số dùng dashboard là tỷ lệ cặp cho độ phủ, tỷ lệ người tự viết cho adoption AI.

## Dashboard

Ảnh toàn bộ ở `dashboard/dashboard.png`. Nguồn bảng tính tổng hợp ở `dashboard/dashboard.xlsx`. Chạy lại `python work/analyze.py`, `python work/3-labeling/model_assignments.py`, `python work/build_report.py`.

Phần A gồm sáu thẻ activation, độ phủ video, retention, tự viết AI, viết sổ và độ trễ p95. Mỗi thẻ có định nghĩa, mẫu số và đối chiếu với cách đo khác. Phần B gồm độ phủ video, vị trí chat theo ngày học, hành trình sổ sau 17/11 và phân bố A. Phần C so ba tính năng theo nhóm.

Đồ thị độ phủ trả lời có bao nhiêu cặp đạt một mức độ phủ. Nó không chứng minh vị trí bỏ dở. Bảng vị trí cuối đã phát bổ sung góc vị trí, vẫn có thể bị tua. Vị trí chat dùng giây và ngày học, giữ tên transcript riêng vì mã video 05 khác 03/04.

## Ba insight

| Điều thấy | Giả thuyết giải thích | Nên kiểm tiếp |
|---|---|---|
| 115/179 = 64.25% người tự viết có video đạt, so 94/416 = 22.60% ở người còn lại | H1 có tương quan cùng chiều. Người chăm học có thể vừa xem vừa hỏi | So theo lớp, ngày bắt đầu và mức học trước đó. Chưa suy tác động nhân quả |
| 26/317 = 8.20% viết sổ, so 115/317 = 36.28% mở sổ | Funnel mở→viết có ma sát hoặc người học chỉ xem ý gợi sẵn | Thử gợi ý một ý ngắn ngay sau bài, đo số người viết đạt rubric |
| 37/103 = 35.92% bản viết nhờ nhận xét ≥2 lần | H3 có tín hiệu lặp nhận xét, thiếu bản nháp để xác minh sửa thật | Ghi version/substantive_edit trước và sau phản hồi, tránh đồng nhất bấm lại với tiến bộ |

Gate 2 còn chờ kiểm tay con người và xác nhận môi trường AI. Outcome học tập vẫn chỉ có proxy.
