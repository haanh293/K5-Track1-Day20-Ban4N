# Chặng 4 · Phân nhóm và trả lời sếp

## Định nghĩa nhóm

Tập 595 active trong cửa sổ chung. Phân nhóm theo hai trục số ngày có hành động và số tin tự viết/ý sổ. Tin tự viết chỉ loại hai mẫu nút rõ ràng, còn câu cộc lốc. Mốc 3 ngày và 3 tin là lựa chọn của phân tích. Cần kiểm độ nhạy khi có lịch lớp.

Nếu tăng ngưỡng đều đặn từ 3 lên 5 ngày, nhóm chủ động giảm từ 87 xuống 58 người. Nếu giữ 3 ngày và tăng ngưỡng tự viết từ 3 lên 5 tin, còn 72 người. Các ngưỡng làm thay đổi quy mô, nên tên nhóm là quy tắc phân tích cần nhóm bảo vệ.

| Nhóm | Luật | Người | % active |
|---|---|---|---|
| Ghé qua | Dưới 3 ngày hoạt động | 309 | 51.93% |
| Học đều | ≥3 ngày, dưới 3 tin tự viết và chưa viết sổ | 199 | 33.45% |
| Chủ động | ≥3 ngày và (≥3 tin tự viết hoặc ≥1 ý sổ) | 87 | 14.62% |

## So ba tính năng

| Nhóm | Người | % active | Video đạt, tổng cặp | Tin tự viết | Reply AI | Người viết sổ |
|---|---|---|---|---|---|---|
| Ghé qua | 309 | 51.93 | 121 | 225 | 3 | 7 |
| Học đều | 199 | 33.45 | 951 | 55 | 4 | 0 |
| Chủ động | 87 | 14.62 | 1024 | 851 | 161 | 19 |

Đây là bảng mô tả. Dùng số tin/ngày/sổ để định nghĩa nhóm rồi kết luận nhóm có nhiều chính những thứ đó sẽ gây vòng lặp. Đối chiếu độc lập hơn ở đây là độ phủ video, chất lượng nội dung chat và chất lượng câu AI.

Số video đạt trung bình theo người lần lượt là 0,39, 4,78 và 11,77. Khác biệt này chưa kiểm soát thời gian tham gia, lớp và lượng video tiếp xúc. Bốn người được đọc sâu có 38/157 tin hỏi sâu hoặc nêu ý (24.20%), so 43/279 tin (15.41%) trong mẫu 300 sau khi bỏ tin của chính bốn người đó. Mẫu tin chưa cân bằng theo người. Nhãn pro gồm 2 tin đã đối chiếu nhãn chốt, 5 tin khớp câu tự điền nên nghi chép theo luật 10, và 150 tin giữ nhãn Codex. Phần ngoài phiếu chốt còn cần người soát.

## Bốn pro user

Chọn bốn người có số tin tự viết cao nhất trong nhóm chủ động, hòa thì theo số ngày hoạt động. Cả bốn thuộc AI20K Level 3-4, đều qua bộ lọc dev/labcoach. Metadata lớp chưa đủ loại mọi UAT có thể ẩn, cần roster xác nhận. Codex đọc 157 tin và phản hồi, xem số đếm video/sổ. Nhóm chia nhau đọc lại đủ bốn người và ghi người soát.

Đã đối chiếu mọi mã trong pro-labels.csv với toàn bộ file 05 của bốn người. Cả 157 tin đều nằm trong cửa sổ phân tích. Nhãn T01432 được sửa từ dap_ngan thành neu_y_rieng theo nhãn chốt mới trên main, do có lập luận về điều kiện agent thiếu tool. T00975 khớp nhãn chốt hoi_sau. Cột nguon_A lưu nguồn nhãn từng tin, baseline đánh giá model được giữ nguyên.

Năm tin T00670/T00671/T00674/T00675/T00683 trùng nguyên văn phần câu hỏi trong mẫu tự điền khác của file 05. Áp luật 10, gắn bam_nut và nguồn mau_nut_nghi_chep. Đây là nghi chép dựa vào khớp chữ, log chưa ghi nguồn gõ hoặc dán. Luật số đếm dùng chọn nhóm vẫn chỉ bỏ hai mẫu nút rõ ràng, nên tin ngoài mẫu nút là proxy cần đọc lại. Tỷ lệ nhãn sâu 38/157 giữ nguyên sau khi đổi năm tin này vì trước đó chúng có nhãn tu_hoi.

| Mã | Nhóm lớp | Ngày active | Video đạt | Tin trong cửa sổ | Nhãn A | Ý sổ |
|---|---|---|---|---|---|---|
| HV2F457E | AI20K Level 3-4 | 15 | 4 | 49 | {'tu_hoi': 34, 'bam_nut': 1, 'hoi_sau': 2, 'dap_ngan': 1, 'neu_y_rieng': 1, 'coc_loc': 7, 'ngoai_bai': 3} | 0 |
| HV2CCF09 | AI20K Level 3-4 | 5 | 21 | 38 | {'tu_hoi': 2, 'dap_ngan': 25, 'hoi_sau': 1, 'neu_y_rieng': 10} | 0 |
| HV949369 | AI20K Level 3-4 | 8 | 23 | 36 | {'neu_y_rieng': 6, 'tu_hoi': 18, 'bam_nut': 7, 'dap_ngan': 3, 'hoi_sau': 2} | 0 |
| HVE1F2C5 | AI20K Level 3-4 | 12 | 15 | 34 | {'neu_y_rieng': 5, 'dap_ngan': 9, 'hoi_sau': 11, 'tu_hoi': 6, 'bam_nut': 3} | 0 |

HV2F457E có 15 ngày hoạt động, chat thường ở 22 giờ. Hỏi định nghĩa, file/tài liệu và hỗ trợ hệ thống. Có mạch API → ví dụ đời sống ở T00986–T00987 nhưng nhiều lời chào, dò hệ thống, yêu cầu gửi tài liệu. T00918 hỏi máy tính tay, AI chuyển sang phân loại cảm xúc. T01378 gắn ngoài bài dù câu trả lời tự liên hệ đúng sáu phần ngày học. Mức dùng cao pha nhiều hành vi ngoài học sâu.

HV2CCF09 có 5 ngày hoạt động, chat tập trung 09–10 và 22–23 giờ, hoàn thành 21 video. Tranh luận hoàn phí, tác động, idempotency, nhiều reply. T01004–T01005 nối lý do với mất tiền/mất khách. T01441 tự giải thích vì sao email đã gửi khó thu hồi. Có tín hiệu kiến tạo rõ, vẫn có các đáp theo khuôn.

HV949369 có 8 ngày hoạt động, chat thường 22–00 giờ, hoàn thành 23 video. Vừa nhờ tóm tắt nhiều phần vừa tự nêu ví dụ temperature ở T00669 và lý do model cần dữ liệu mới ở T00676. T00660 bộc lộ hiểu sai về ML để AI sửa. Có học chủ động nhưng phần lớn tin vẫn là hỏi khái niệm/tóm tắt.

HVE1F2C5 có 12 ngày hoạt động, thường chat 12 giờ, hoàn thành 15 video. Có ví dụ prompt riêng ở T00846–T00847. Có mạch xin giải thích/xin ví dụ T01725–T01728 mà AI lặp giải thích quiz thay vì ví dụ mới. Có cả hỏi sâu lẫn đáp ngắn. Cả bốn không có ý viết sổ trong file 07, ba người có event sổ nhưng chỉ hiện diện chưa chứng minh dùng viết.

## Vị trí hỏi và dấu vết video/sổ

| Người | Tin có vị trí / tổng tin | Dòng video 04 | Flush pause / hidden | Tua | Event sổ 08 |
|---|---|---|---|---|---|
| HV2F457E | 47/49 | 506 | 22 / 422 | 8 | 2 |
| HV2CCF09 | 8/38 | 148 | 47 / 28 | 0 | 0 |
| HV949369 | 30/36 | 457 | 78 / 281 | 18 | 2 |
| HVE1F2C5 | 21/34 | 523 | 162 / 181 | 64 | 3 |

Tin T00987 của HV2F457E ở ngày học 3, giây 66,2. T00669 của HV949369 ở ngày học 1, giây 143,1. T00885 của HVE1F2C5 ở ngày học 4, giây 61,7. Hai tin lập luận T01004/T01441 của HV2CCF09 có ngày học 5/8 nhưng thiếu vị trí giây. File 05 dùng tên transcript nên chỉ nối sang danh mục theo ngày học. Chưa đủ cơ sở gán mỗi tin vào một mã video cụ thể.

| Người | Video chưa đạt có log gần nhất | Giây xa nhất đã phát / độ dài | Độ phủ hợp đoạn |
|---|---|---|---|
| HV2F457E | d01-r1-v02 | 70.4 / 369.8 | 19.04% |
| HV2CCF09 | d03-r2-v06 | 82.7 / 190.9 | 43.32% |
| HV949369 | Chưa ghi nhận cặp dở có đoạn hợp lệ | Chưa có | Chưa có |
| HVE1F2C5 | d05-r2-v05 | 41.5 / 221.9 | 18.7% |

Điểm xa nhất và độ phủ là hai số khác nhau khi có tua. Đây là vị trí ghi nhận trong cặp chưa đạt, chưa chứng minh người học bỏ bài hoặc chưa hiểu. Các dòng hidden nhiều có thể do đổi tab hoặc cơ chế gửi log, cần tránh dùng số dòng để suy ra thời gian mất tập trung. 08 của ba người chỉ có so_hieu_bai_opened, không có reviewed; 07 không có bản viết của cả bốn.

## Chấm năm phản hồi mỗi người

Rubric do Codex chấm cho mức đáp ứng câu hỏi, rõ ràng, xử lý phạm vi. Mỗi tiêu chí 0/1. Các điểm này là đọc định tính, chưa phải đáp án chuyên gia về toàn bộ kiến thức. Mã tin trỏ trực tiếp cặp hỏi/đáp file 05.

| Người | Mã tin | Đáp ứng | Rõ | Phạm vi hợp lý | Ghi chú |
|---|---|---|---|---|---|
| HV2F457E | T00918 | 0 | 1 | 0 | Lệch câu hỏi sang quiz cảm xúc |
| HV2F457E | T00986 | 1 | 1 | 1 | Giải thích API và ví dụ |
| HV2F457E | T00987 | 1 | 1 | 1 | Đổi ví dụ theo yêu cầu |
| HV2F457E | T00992 | 1 | 1 | 1 | Sửa hiểu sai mục tiêu hỏi chữ viết tắt |
| HV2F457E | T01378 | 1 | 1 | 0 | Tự nói ngoài bài rồi liên hệ sáu phần hôm nay |
| HV2CCF09 | T00983 | 1 | 1 | 1 | Làm rõ vai trò model/tool |
| HV2CCF09 | T00994 | 1 | 1 | 1 | Bổ sung giới hạn demo |
| HV2CCF09 | T01004 | 1 | 1 | 1 | Hỏi tiếp tác động cụ thể |
| HV2CCF09 | T01422 | 1 | 1 | 1 | Phản hồi giới hạn kiến thức bài |
| HV2CCF09 | T01441 | 1 | 1 | 1 | Xác nhận lý do công cụ ghi cần khóa |
| HV949369 | T00660 | 1 | 1 | 1 | Chỉ rõ chỗ hiểu sai ML |
| HV949369 | T00662 | 1 | 1 | 1 | Phân biệt cách học và loại đầu ra |
| HV949369 | T00669 | 0 | 1 | 1 | Nhắc quiz, chưa sửa mệnh đề temperature 2 làm xác suất bằng nhau |
| HV949369 | T00676 | 1 | 1 | 1 | Xác nhận cơ chế dữ liệu mới |
| HV949369 | T01907 | 1 | 1 | 1 | Tóm tắt đúng yêu cầu phạm vi |
| HVE1F2C5 | T00846 | 1 | 1 | 1 | Góp ý prompt tự viết |
| HVE1F2C5 | T00885 | 1 | 1 | 1 | Có ví dụ đúng và sai ngữ cảnh, đáp ứng yêu cầu |
| HVE1F2C5 | T00973 | 0 | 1 | 1 | Hỏi ngược lệch capabilities |
| HVE1F2C5 | T01141 | 0 | 1 | 0 | Từ chối khi chính mạch trước vừa nhắc vòng lặp |
| HVE1F2C5 | T01728 | 0 | 1 | 1 | Xin ví dụ nhưng tiếp tục lặp đáp án quiz |

Đã sửa điểm đáp ứng của T00885 từ 0 lên 1 sau khi đọc lại câu hỏi và đáp án. Câu hỏi cần ví dụ thực tế và sai ngữ cảnh, câu trả lời cung cấp cả hai. Việc lấy ví dụ từ slide tự nó chưa đủ để chấm không đáp ứng. Trong mẫu chọn chủ đích 20 phản hồi có 15/20 đạt tiêu chí đáp ứng, chỉ dùng mô tả mẫu được đọc.

## So với số đông và hai insight

1. Hành vi tự giải thích xuất hiện ở nhiều người nhưng mức độ khác nhau. T01441 của HV2CCF09 dùng hậu quả gửi email để phân loại công cụ, T00676 của HV949369 giải thích vì sao model cần dữ liệu mới. Hai người có 11/38 và 8/36 tin hỏi sâu/nêu ý. HV2F457E có 3/49 dù là người có nhiều tin nhất trong bốn người. Cần hướng dẫn người học tự đưa lý do hoặc ví dụ thay vì dùng số tin làm mục tiêu. H2 chưa được xác nhận chỉ bằng số đếm và mẫu chọn chủ đích này.

2. Nút thắt của AI xuất hiện khi người học cần thay cách giải thích. T00918 của HV2F457E trả lệch sang bài quiz khác, T01728 của HVE1F2C5 tiếp tục đáp quiz khi cần ví dụ. Cùng người thứ hai còn có T00973 hỏi capabilities nhưng nhận câu hỏi tool calling. Pattern lệch mục tiêu xuất hiện ở ít nhất hai người trong mẫu chọn chủ đích, chưa suy tỷ lệ toàn bộ.

Đề xuất sản phẩm là thử luồng làm rõ vướng mắc → ví dụ mới → một câu giải thích lại của người học. Ưu tiên nhận diện ý định hỏi mới khi có quiz đang mở và giữ ngữ cảnh qua các lượt sửa câu hỏi.

Tracking thiếu là `teach_back_evaluated` với learner_id giả, lesson_id, question_id, rubric_version, score_before, score_after và thời điểm buổi lớp. Sổ cần version bản viết và event chỉnh sửa có nội dung để phân biệt bấm nhận xét lại với sửa thực.

## Trả lời sếp

Chưa đủ chứng cứ để kết luận Preclass giúp hiểu bài trước lớp. Có tín hiệu sử dụng phù hợp nhu cầu và cơ sở tiếp tục thử nghiệm AI có đo chất lượng.

| Con số | Định nghĩa | Mẫu số |
|---|---|---|
| 209/590 = 35.42% | Có ít nhất một video đạt độ phủ hợp đoạn ≥80%, 7/10–30/11 | 590 người có dấu vết video đã lọc |
| 179/595 = 30.08% | Gửi ≥1 tin AI ngoài hai mẫu nút, vẫn tính tin cộc lốc | 595 người hoạt động cùng cửa sổ |
| 26/317 = 8.20% | Có ≥1 ý sổ không trống từ 17/11 | 317 người hoạt động từ ngày ra mắt |

Đề xuất ưu tiên một thử nghiệm nhỏ cải thiện AI bám câu hỏi, đo tỷ lệ giải thích lại đạt rubric và độ trễ, rồi quyết định tăng đầu tư. Tracking thiếu bài kiểm tra chuyển giao có thời điểm lớp để chứng minh hiểu trước lớp. Các tương quan hiện tại có thiên lệch tự chọn, và nhóm pro được chọn theo số tin.

Gate 4 có phân tích và dẫn chứng model, còn cần các thành viên đọc lại và bảo vệ kết luận.
