# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Mọi metric dưới đây đều tính được trực tiếp từ 8 file CSV gốc (trên tập sạch sau khi lọc ở Bước 2, khung đo giao nhau **06/10–30/11/2026** trừ Sổ hiểu bài tính từ ngày ra mắt **17/11–30/11/2026**), nối trực tiếp với Core Action ở Chặng 1.

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Tỷ lệ Học trọn vẹn (North Star)** | % học viên hoạt động (06/10–30/11) vừa **xem hết ≥ 1 video thực** (đoạn khử trùng ≥ 80% độ dài) **VÀ** có ≥ 1 **xử lý chủ động** (tự viết ≥ 1 tin chat AI không tính nút bấm, hoặc viết ≥ 1 ý chính không rỗng vào Sổ hiểu bài). | `03_videos` (`do_dai_giay`), `04_video_events` (`cac_doan_da_xem`), `05_tutor_chat` (`cau_hoc_vien_viet`), `07_notebook_entries` (`hoc_vien_viet`) | **Outcome** | Nối thẳng Core Action của *Cả Preclass*: chứng minh người học không chỉ mở bài mà đã tiếp nhận nội dung và chủ động xử lý kiến thức; khó "gian" bằng spam bấm nút hay mở tab. |
| 2 | **Tỷ lệ Activation trong 7 ngày (Chỉ báo sớm)** | % học viên hoạt động hoàn thành **≥ 1 video thực (≥ 80%)** trong vòng **7 ngày** kể từ ngày đầu tiên có dấu vết hoạt động trên app. | `02_app_sessions`, `04_video_events`, `05_tutor_chat`, `08_notebook_events` (`thoi_diem_vn`), `03_videos` (`do_dai_giay`) | **Outcome** | Đo sớm khoảnh khắc "aha" đầu tiên; không dùng `ngay_tao_tai_khoan` vì >2.000 tài khoản được nhập hàng loạt ngày 10/09 & 05/11. |
| 3 | **Tỷ lệ xem hết video (Tính năng Video · Engagement độ sâu)** | % cặp `(ma_hv, video)` có độ dài hợp lệ đạt tổng thời lượng đoạn xem đã **khử trùng lặp ≥ 80%** `do_dai_giay`. *(Đo bổ sung cấp người: % người mở video xem hết ≥ 1 bài.)* | `04_video_events` (`ma_hv`, `video`, `cac_doan_da_xem`), `03_videos` (`video`, `do_dai_giay`) | **Outcome** | Phản ánh mức tiếp nhận trọn vẹn nội dung bài giảng thay vì chỉ bấm mở (`video_opened`) hay tua tới giây cuối (`video_ended`). |
| 4 | **Tỷ lệ chủ động dùng Trợ giảng AI (Tính năng AI · Engagement độ rộng/sâu)** | % học viên hoạt động (06/10–30/11) có ≥ 1 tin **tự viết** gửi Snoop hoặc bạn học AI *(loại trừ 2 câu tự điền do bấm nút trên slide và sau câu trả lời sai)*. | `05_tutor_chat` (`ma_hv`, `thoi_diem_vn`, `cau_hoc_vien_viet`, `kieu`) | **Output → Outcome proxy** *(kiểm sâu ở Chặng 3)* | Tách người học chủ động đặt câu hỏi/trả lời khỏi người chỉ bấm nút có sẵn; bản thân số tin nhắn vẫn là output nên cần gắn nhãn độ sâu ở Chặng 3. |
| 5 | **Tỷ lệ viết Sổ hiểu bài & Tỷ lệ sửa lại (Tính năng Sổ hiểu bài · Engagement độ sâu)** | **Viết:** % học viên hoạt động từ **17/11–30/11** có viết ≥ 1 ý chính không rỗng vào Sổ. **Sửa lại:** % người viết có nhờ Snoop nhận xét ≥ 2 lần (`so_lan_nho_nhan_xet ≥ 2`). | `07_notebook_entries` (`ma_hv`, `hoc_vien_viet`, `so_lan_nho_nhan_xet`, `tao_luc_vn`), `08_notebook_events` (`su_kien`, `thoi_diem_vn`) | **Outcome** | Phản ánh đúng active recall (tự diễn đạt lại và chỉnh sửa theo góp ý Snoop), dùng mẫu số công bằng từ ngày tính năng ra mắt. |
| 6 | **Retention tuần học W1 (Retention 6 thành phần)** | % học viên hoạt động lần đầu trước/vào `23/11/2026` quay lại có **hành vi học** (`04`, `05`, `08`) trong khoảng **ngày 7–13** sau ngày hoạt động đầu tiên. | `02_app_sessions`, `04_video_events`, `05_tutor_chat`, `08_notebook_events` (`ma_hv`, `thoi_diem_vn`) | **Outcome** | Bám đúng nhịp tự nhiên theo tuần/buổi học đã kết luận ở Chặng 1, đo giá trị lặp lại thay vì DAU cứng hàng ngày. |
| 7 | **Chỉ số canh chừng (Guardrail)** | Bộ 3 tín hiệu chống "bận giả" và trải nghiệm kém: **(a)** % dòng `video_segments_flushed` có `ly_do_ghi = hidden` (tab ẩn); **(b)** % tin chat AI là tin bấm nút tự điền; **(c)** độ trễ phản hồi AI `p95` (`do_tre_ms`). | `04_video_events` (`ly_do_ghi`), `05_tutor_chat` (`cau_hoc_vien_viet`, `do_tre_ms`) | **Guardrail (Output / Chất lượng)** | Nếu đội sản phẩm cố ép tăng thời lượng xem hay số tin chat bằng autoplay/gợi ý quá đà, tỷ lệ tab ẩn, tỷ lệ bấm nút hoặc độ trễ AI sẽ phình to ngay lập tức. |

**Activation:**
- **Sự kiện bắt đầu:** Ngày đầu tiên tài khoản học viên hợp lệ phát sinh bất kỳ dấu vết hoạt động nào (`02`, `04`, `05`, `08`) trong khung `06/10–30/11/2026` *(không lấy `ngay_tao_tai_khoan` vì nhập danh sách hàng loạt)*.
- **Sự kiện activation:** Hoàn thành xem thực **≥ 1 video** (tổng đoạn xem đã khử trùng ≥ 80% `do_dai_giay`).
- **Khung thời gian:** Trong vòng **7 ngày** kể từ ngày bắt đầu *(đủ 1 chu kỳ tuần học)*. → Kết quả: **184 / 588 = 31,3%** *(so với 207 / 588 = 35,2% nếu tính mọi thời điểm)*.

**Retention (6 thành phần):**
1. **Ai:** Học viên thật đã lọc sạch 80 tài khoản dev/coach/không ghi/UAT (tập `2.035`), có phát sinh hoạt động trong khung chung `06/10–30/11` và có ngày đầu tiên hoạt động **≤ `23/11/2026`** (để đảm bảo đủ cửa sổ quan sát trọn tuần kế tiếp trước ngày cắt data `30/11`).
2. **Mốc bắt đầu:** Ngày hoạt động đầu tiên (`d0`) của học viên trong khung `06/10–30/11`.
3. **Hành vi tính là quay lại:** Phát sinh ít nhất 1 hành vi học tập (`04_video_events`, `05_tutor_chat`, hoặc `08_notebook_events`) — không chỉ mở app rồi thoát.
4. **Nhịp:** **Tuần học (7 ngày)** — khớp kết luận nhịp ở Chặng 1 (học theo lịch buổi/tuần học, giảm cuối tuần).
5. **Kỳ đo:** **Tuần 1 (W1: ngày 7–13 kể từ `d0`)** *(kèm theo dõi phụ cohort tuần lịch lớn nhất W46 → W47 → W48)*.
6. **Mẫu số:** **533** học viên đủ điều kiện cửa sổ W1 → Kết quả: **172 / 533 = 32,3%** *(nếu tính mọi hành vi gồm cả mở app `02` là 178 / 533 = 33,4%; riêng cohort chính khoá W46 `09/11–15/11` quay lại W47 đạt **177 / 401 = 44,1%**, W48 đạt **170 / 401 = 42,4%**)*.

**North Star:** Tỷ lệ Học trọn vẹn (**19,2%** = 113/588) · **Chỉ báo sớm:** Activation 7 ngày (**31,3%** = 184/588) · **Chỉ số canh chừng:** Tỷ lệ flush video tab ẩn (**61,3%**), tỷ trọng tin AI bấm nút (**32,3%**), độ trễ AI p95 (**5,6s**).

---

## Ba giả thuyết
1. Người học **có sử dụng Trợ giảng AI (đặc biệt là tự viết câu hỏi/trả lời thay vì chỉ bấm nút)** thì **xem hết video và quay lại ở tuần sau nhiều hơn** nhóm chỉ xem video thụ động, vì việc gỡ vướng ngay lúc học giúp họ không bị đứt mạch và nản giữa chừng.
2. Một tỷ lệ lớn tin nhắn gửi Trợ giảng AI thực chất là **hành vi bị động (bấm nút tự điền hoặc tin cộc lốc)** chứ không phải hỏi đào sâu hay nêu ý riêng, vì thao tác bấm nút đòi hỏi ít nỗ lực nhận thức hơn tự đặt câu hỏi.
3. Trong nhóm hoạt động sau ngày 17/11, người học **viết Sổ hiểu bài** thì **giữ nhịp quay lại và hoàn thành bài cao hơn** nhóm chỉ mở xem giao diện hoặc không dùng Sổ, vì việc tự diễn đạt lại ý chính tạo cảm giác học có ích rõ rệt hơn.

---

## Lọc tài khoản (Bước 2)

Sau khi kiểm tra toàn bộ `01_learners.csv` (2.115 tài khoản) kết hợp rà soát hành vi bất thường trên cả 6 file log, nhóm **lọc bỏ 80 tài khoản không phải học viên thật** (còn **2.035 tài khoản hợp lệ**), gồm 4 nhóm có bằng chứng rõ ràng:

1. **`nhom_lop = dev` (5 tài khoản, 3 có hoạt động: `HV11B9E8`, `HV3A97C8`, `HVE51EB5`):** Tài khoản đội phát triển. Riêng 3 tài khoản này chiếm **134 tin chat (6,1% tổng log chat)**, 228 dòng phiên và 1.278 sự kiện video; `HV11B9E8` đứng #1 toàn hệ thống về số tin nhắn (81 tin, bắt đầu test từ `16/09` với câu ngoài bài `T00001`–`T00003`), `HV3A97C8` hoạt động liên tục 33 ngày.
2. **`nhom_lop = labcoach-k3` (21 tài khoản, 0 hoạt động):** Nhóm trợ giảng/coach hỗ trợ lớp, không phải học viên — cần loại để tránh làm méo mẫu số tài khoản.
3. **`nhom_lop = (không ghi)` (53 tài khoản, 9 có hoạt động):** Không thuộc bất kỳ danh sách lớp học nào; 47 tài khoản tạo lẻ ngày `15/09` và các tài khoản còn lại tạo rải rác đúng mốc đặc biệt (`13/10`, `17/11` — đúng ngày ra mắt Sổ hiểu bài, `26/11`, `29/11`). Hành vi mang tính kiểm thử/khách nội bộ: `HV730E6C` hỏi tác giả slide và spam *"hi/chào"* (13 tin); `HVA13D3D` tạo đúng `17/11`, tạo bản ghi rỗng trong `07_notebook_entries` và nhắn *"hi"*.
4. **Tài khoản UAT ẩn trong lớp thật — `HV34D7BF` (1 tài khoản thuộc `AI20K Level 3-4`):** Phát hiện nhờ quét hành vi bất thường (không có chữ "test" trong tên nhóm):
   - Một mình chiếm **42 / 75 lượt `logged_out` (56%)** toàn hệ thống (48 `logged_in`, 51 `session_started` — tổng 163 dòng phiên, cao nhất dataset!).
   - Bắt đầu test từ đêm `05/11` (ngay ngày nhập tài khoản, 4 ngày trước buổi học đầu `09/11`), lặp lại câu *"hi"* ở 5 buổi khác nhau (`05/11`, `08/11`, `10/11`, `13/11`, `27/11`).
   - Là tài khoản mở Sổ hiểu bài sớm nhất `17/11` (21 lượt mở) và là **tài khoản duy nhất trong toàn bộ data** bấm `so_hieu_bai_bang_the_opened` (3/3 lượt) nhưng viết **0 ý** (`07_notebook_entries = 0`).

**Mức độ biến động các con số chính sau khi lọc:**

| Chỉ số | Gốc (chưa lọc: 2.115 TK) | Chỉ lọc `dev` + `labcoach` (2.089 TK) | Lọc sạch 80 TK — **Phương án chọn** (2.035 TK) | Thay đổi (Gốc → Lọc sạch) |
|---|---:|---:|---:|---:|
| Tài khoản có hoạt động (mọi thời điểm) | 686 | 683 | **673** | -13 TK (-1,9%) |
| Tổng dòng `02_app_sessions` | 5.560 | 5.332 | **5.113** | -447 dòng (-8,0%) |
| Tổng lượt `logged_out` | 75 | 62 | **14** | -61 lượt (-81,3%) |
| Tổng dòng `04_video_events` | 47.673 | 46.395 | **45.800** | -1.873 dòng (-3,9%) |
| Tổng tin `05_tutor_chat` (mọi thời điểm) | 2.213 | 2.079 | **2.027** | -186 tin (-8,4%) |
| Người mở Sổ hiểu bài (`08`) | 116 | 115 | **112** | -4 người (-3,4%) |
| Người viết Sổ hiểu bài không rỗng (`07`) | 27 | 26 | **25** | -2 người (-7,4%) |

*(Ghi chú thêm về tài khoản chưa từng dùng: trong 2.035 học viên hợp lệ, có **1.362 tài khoản (66,9%) chưa phát sinh bất kỳ dấu vết nào** — đặc biệt `2A` (0/148), `2B` (1/148) và `AI20K Level 2` (17/362) gần như không dùng Preclass. Vì vậy lấy mẫu số là tổng 2.035 tài khoản sẽ phản ánh tỷ lệ tiếp cận/triển khai lớp học, không phản ánh chất lượng sản phẩm với người đã dùng.)*

---

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| **N1** | Lọc tài khoản | Lọc **80 TK** (`5 dev`, `21 labcoach-k3`, `53 (không ghi)`, `1 UAT ẩn HV34D7BF`) → còn **2.035 TK** hợp lệ | **673** HV hoạt động (mọi lúc); **2.027** tin chat; **14** lượt `logged_out` | **Bỏ A:** Không lọc gì (`2.115 TK`)<br>**Bỏ B:** Chỉ lọc tên rõ `dev + labcoach` (`2.089 TK`, giữ `(không ghi)` & `HV34D7BF`) | **A:** 686 HV; 2.213 tin; 75 logout<br>**B:** 683 HV; 2.079 tin; 62 logout | Chỉ 13 tài khoản nội bộ/UAT hoạt động đã thổi phồng **8,4% tổng tin chat**, **8,0% dòng phiên** và **81,3% tổng `logged_out`** (riêng `HV34D7BF` chiếm 42/75 logout và 3/3 lượt `bang_the` nhưng viết 0 ý). |
| **N2** | Ai là người hoạt động, trong khoảng thời gian nào | Hoạt động ở **bất kỳ file nào** (`02, 04, 05, 06, 07, 08`) nhưng cắt trong **khung giao nhau `06/10–30/11`** (khi `02`, `04`, `05` cùng ghi; riêng Sổ hiểu bài dùng `17/11–30/11`) | **588** HV hoạt động (`06/10–30/11`) → dùng AI chat = **34,7%** (204/588); tự viết AI = **29,6%** (174/588) | Gộp toàn bộ thời gian `16/09–30/11` (không đồng bộ mốc bắt đầu ghi giữa các file) | **673** HV hoạt động → dùng AI chat = **43,1%** (290/673); tự viết AI = **38,6%** (260/673) | File `05` ghi từ `16/09` sớm hơn `02` (`25/09`) và `04` (`06/10`), nên có **73 học viên K4 (`3A`: 59, `3B`: 14)** chỉ có log chat trước khi video/session bắt đầu ghi. Gộp toàn thời gian làm lệch mẫu số và thổi phồng giả tỷ lệ dùng AI thêm **+8,4 điểm %**. |
| **N3** | Thế nào là xem hết (và một lượt xem là gì) | **Đơn vị:** cặp duy nhất `(người × video)` có độ dài hợp lệ (**4.897 cặp**, loại 30 cặp rơi vào 6 video thiếu `do_dai_giay`). **Luật:** tổng đoạn xem **đã khử trùng ≥ 80%** `do_dai_giay` | **42,6%** theo cặp (**2.088 / 4.897**); **35,5%** theo người mở video (**207 / 583**) | **Bỏ A:** Đếm theo `video_ended / video_opened` (đơn vị lượt mở)<br>**Bỏ B:** Tin sự kiện `video_ended` theo cặp<br>**Bỏ C:** Cộng đoạn xem **không khử trùng** ≥ 80% | **A:** 23,4% (2.220 / 9.504)<br>**B:** 40,3% (1.972 / 4.897)<br>**C:** 43,5% (2.132 / 4.897) | (1) Một người mở lại video nhiều lần làm `video_opened` kéo tụt giả tỷ lệ xuống 23,4%. (2) Cộng không khử trùng làm **942 cặp vượt > 100%** độ dài. (3) Tin `video_ended` dính **87 cặp (4,4%) xem < 80%** (61 cặp < 50% do tua tới cuối) và bỏ sót **203 cặp** xem thật ≥ 80% nhưng dừng trước đoạn outro. |
| **N4** | Ai dùng Sổ hiểu bài, mẫu số | **Hành vi:** viết ≥ 1 ý chính không rỗng (`07_notebook_entries`). **Mẫu số:** học viên hoạt động **từ ngày Sổ ra mắt `17/11–30/11` (313 người)** | **8,0%** viết sổ (**25 / 313**); mở sổ là **35,8%** (112 / 313); sửa ≥ 2 lần = **64,0%** người viết (16 / 25) | **Bỏ A:** Mở tab là tính dùng (`so_hieu_bai_opened`), chia toàn bộ 2.035 TK<br>**Bỏ B:** Viết ≥ 1 ý nhưng chia tổng 2.035 TK hoặc 588 HV `06/10–30/11` | **A:** 5,5% (112 / 2.035)<br>**B:** 1,2% (25 / 2.035) hoặc 4,3% (25 / 588) | Mở tab chỉ là bấm xem giao diện (mất 77,7% từ Mở → Viết), chưa tạo giá trị active recall. Mẫu số 2.035 hay 588 đều bất công với tính năng mới ra mắt `17/11` (làm tỷ lệ giảm giả tới **6,5 lần**). |
| **N5** | Thế nào là quay lại | Đếm **số ngày có hoạt động khác nhau** (≥ 2 ngày) để đo quay lại chung, và **Cohort Week-1 Retention** (quay lại có hành vi học ngày 7–13) cho nhịp tuần học | **67,9%** hoạt động ≥ 2 ngày (**399 / 588**); **32,3%** W1 Retention học tập (**172 / 533**) | Đếm số lần `session_started ≥ 2` trong `02_app_sessions.csv` | **55,4%** có ≥ 2 phiên (**326 / 588**) | `session_started` mắc 2 sai số ngược nhau: **(1)** **95 người** hoạt động ≥ 2 ngày khác nhau nhưng chỉ ghi 0–1 `session_started` (để nguyên tab/token đăng nhập qua nhiều ngày); **(2)** **22 người** có ≥ 2 `session_started` nhưng tất cả trong **1 ngày duy nhất** (F5/mở lại cùng buổi rồi bỏ). |

---

## Kiểm tay 10 cặp người × video (Bước 4)

Chọn ngẫu nhiên thuần túy **10 cặp `(ma_hv, video)`** (`seed = 2026`) từ 4.897 cặp hợp lệ, đọc toàn bộ từng dòng dấu vết trong `04_video_events.csv` (so sánh đoạn xem, thời gian đồng hồ thực, tua, dừng, chuyển tab):

**Khớp: 10 / 10** theo kết luận cuối cùng (`Xem hết` vs `Chưa xem hết`) — nhưng phát hiện **1 ca chứng minh luật `video_ended` sai hoàn toàn (Cặp #4)**, **2 ca phồng >200% nếu không khử trùng (Cặp #8, #9)** và **2 ca biên cần lưu ý về chất lượng tracking (Cặp #1, #10)**.

| # | Cặp `(ma_hv, video)` | Độ dài | Raw / Khử trùng (%) | `video_ended` | Hành vi đọc từ log gốc | Luật ≥ 80% | Kiểm tay | Khớp? |
|---|---|---:|---:|:---:|---|:---:|:---:|:---:|
| 1 | `HV2FBEA3`, `d12-r1-v03` | 190,1s | 190,1s / **100,0%** | Có | Phát liền `0-150.1` → `150.1-190.1`, dừng 1 lần, không chuyển tab. *Lưu ý biên:* thời gian đồng hồ chỉ 135s (~1,4×) dù `toc_do_phat = 1` (nghi bật tốc độ 1,5× nhưng player không ghi `toc_do_phat` — 99,94% dòng trong data đều ghi `1`). | Xem hết | Xem hết *(ca biên tốc độ)* | Khớp |
| 2 | `HV770C8E`, `d02-r2-v02` | 192,4s | 197,7s / **100,0%** | Có | Xem 4p50s, dừng ghi chú nhiều lần, tua lại đoạn `11→5.7s` nghe lại kỹ. | Xem hết | Xem hết | Khớp |
| 3 | `HVCC00DD`, `d01-r1-v01` | 343,8s | 0,0s / **0,0%** | Không | Mở 3 lần, 12 dòng `ly_do = hidden` rỗng, tua `0→40.8→88.9s` không phát đoạn nào. | Chưa xem hết | Chưa xem hết | Khớp |
| 4 | `HVD29C27`, `d26-r1-v06` | 845,2s | 461,6s / **47,9%** | **Có (2 lần!)** | `09:19:02` mở từ `440.7s` → đúng **1 giây sau** (`09:19:03`) flush `440.7-845.2` + `video_ended`! `09:19:26` mở `317.4s`, tua thẳng `788.1s` → `video_ended`. **Luật `video_ended` kết luận SAI, luật ≥ 80% bắt đúng!** | Chưa xem hết | Chưa xem hết | Khớp |
| 5 | `HV2CCF09`, `d06-r1-v01` | 321,0s | 321,0s / **100,0%** | Có | Xem liền `0-270.3` → `270.3-321` trong 6p15s thực, dừng 1 lần, không chuyển tab. | Xem hết | Xem hết | Khớp |
| 6 | `HV566E01`, `d01-r1-v02` | 369,8s | 411,7s / **100,0%** | Có | Xem kỹ 13p27s, dừng nhiều lần và tua ngược `235.6→197.7s` để nghe lại. | Xem hết | Xem hết | Khớp |
| 7 | `HVF499D2`, `d06-r1-v02` | 230,2s | 0,0s / **0,0%** | Không | Đúng 1 dòng `video_opened`, không có bất kỳ flush hay tua nào. | Chưa xem hết | Chưa xem hết | Khớp |
| 8 | `HVABD9DD`, `d01-r1-v02` | 369,8s | **757,7s (205%)** / **100,0%** | Có | Lần 1 (`15:28–15:35`) xem trọn 7p11s có tua lại `215.8→197.7`; 1 giờ sau mở xem nhanh lại lần 2 → chứng minh phải khử trùng. | Xem hết | Xem hết | Khớp |
| 9 | `HVFA5331`, `d02-r2-v03` | 174,2s | **466,3s (268%)** / **100,0%** | Có | `08/11` xem trọn 5p32s (`0→174.2s`); `24/11` mở ôn lại tua đi tua lại nhiều đoạn. | Xem hết | Xem hết | Khớp |
| 10 | `HVEB835D`, `d01-r1-v04` | 122,5s | 134,3s / **100,0%** | Có | Xem trong 10p24s, có tua lại `79.7→67.9s` để nghe kỹ nhưng chuyển tab `hidden` 5 lần *(ca biên: vừa xem vừa chuyển tab tra cứu)*. | Xem hết | Xem hết *(ca biên tab ẩn)* | Khớp |

---

## Đối chiếu với AI (Bước 4)

Nhóm chạy một phiên AI hoàn toàn độc lập (model Gemini Flash, ngữ cảnh mới không nhắc trước về 5 ngã rẽ hay quy tắc lọc) trên đúng thư mục `data/` với hai câu hỏi nguyên văn của đề bài.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- **Câu trả lời của AI (dán nguyên):**
  > **33,50%** số người có mở video (**199 / 594** người trong `04_video_events.csv`, ghi nhận từ 06/10/2026) — tương đương **9,41%** nếu tính trên toàn bộ **2.115** tài khoản trong `01_learners.csv` (hoặc **29,01%** trên **686** người học có phát sinh hoạt động trên hệ thống).
  > **Cách tính:** Lấy các khoảng `cac_doan_da_xem` trong `04_video_events.csv` cho từng cặp `(ma_hv, video)`, gộp các đoạn bị chồng lấn để không đếm trùng rồi chia cho `do_dai_giay` trong `03_videos.csv`; người học được tính là xem hết nếu có ít nhất 1 video đạt độ phủ **≥ 90%** thời lượng (ngưỡng ≥ 95% là **194 / 594 = 32,66%**).
  > *Lưu ý:* Nếu chỉ đếm theo sự kiện `su_kien == "video_ended"` thì có **214 / 594 = 36,03%** (tức **10,12%** trên 2.115 tài khoản), nhưng trong đó có 20 người thực chất xem < 80% thời lượng (chỉ tua tới cuối video).
- **Số của chúng tôi:**
  - **Theo cặp `(người × video)` (chỉ số chính tính năng Video):** **42,64%** (`2.088 / 4.897` cặp có độ dài hợp lệ đạt ≥ 80% khử trùng).
  - **Theo cấp người dùng (để so ngang với AI):** **35,51%** (`207 / 583` học viên hợp lệ mở video có độ dài) — hoặc **35,20%** (`207 / 588` học viên hoạt động `06/10–30/11`).
- **Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:**
  1. **AI không lọc 80 tài khoản không phải học viên thật** (`dev`, `labcoach-k3`, `(không ghi)`, UAT `HV34D7BF`) nên mẫu số của AI là `594` (lẫn 11 tài khoản test/UAT trong `04_video_events`) và `2.115` tổng tài khoản.
  2. **Khác đơn vị và ngưỡng:** AI chỉ báo cấp người dùng ở ngưỡng khắt khe **≥ 90%**, bỏ qua góc nhìn tỷ lệ hoàn thành theo từng bài video (`42,64%` trên 4.897 cặp) và không ghi chú 6 video thiếu `do_dai_giay` (30 cặp). Tuy nhiên điểm tốt của AI là đã tự biết khử trùng đoạn xem và cảnh báo nhóm tua tới cuối `video_ended`.
  3. **Bên nào đúng hơn:** Số của nhóm đúng hơn về **tính sạch dữ liệu** (đã loại dev/UAT) và **tính sản phẩm** (báo đủ cả 2 cấp độ: hoàn thành theo bài 42,6% & theo người 35,5% ở ngưỡng thực tế 80% tránh phạt người tắt ở phần outro).

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **Câu trả lời của AI (dán nguyên):**
  > **43,59%** số người học có hoạt động (**299 / 686** người có log ở bất kỳ bảng hoạt động nào từ `02`–`08`), hoặc **14,14%** nếu tính trên toàn bộ **2.115** tài khoản trong `01_learners.csv` (do phần lớn tài khoản tạo hàng loạt chưa từng mở app).
  > **Cách tính:** Đếm số `ma_hv` duy nhất có gửi tin nhắn trong `05_tutor_chat.csv` (299 người, log từ 16/09/2026).
  > *Biến thể nhỏ:* Nếu chỉ tính riêng các lượt gọi/được trả lời bởi `Trợ giảng Snoop` trong `05_tutor_chat.csv` thì là **293** người (**42,71%** người có hoạt động / **13,85%** tổng tài khoản); nếu cộng thêm 3 người chỉ nhờ Snoop nhận xét trong Sổ hiểu bài (`07_notebook_entries.csv` / `08_notebook_events.csv`) thì là **302** người (**44,02%** người có hoạt động / **14,28%** tổng tài khoản). Nếu xét cùng khung thời gian có log phiên từ 25/09 (`02_app_sessions.csv`), tỷ lệ là **214 / 611 = 35,02%**.
- **Số của chúng tôi:**
  - **Chủ động tự viết cho AI (chỉ số chính):** **29,59%** (**174 / 588** học viên hoạt động trong khung chung `06/10–30/11`, đã bỏ 30 người chỉ bấm nút tự điền).
  - **Tổng có tương tác chat AI (gồm cả bấm nút):** **34,69%** (**204 / 588** trong khung `06/10–30/11`).
- **Khác ở đâu, vì sao (AI dính trọn 3 lỗi điển hình, làm thổi phồng tới +14 điểm %):**
  1. **Không lọc tài khoản test/UAT:** Giữ nguyên 9 tài khoản `dev`/`(không ghi)`/`HV34D7BF` trong `05_tutor_chat` (186 tin).
  2. **Lệch khung thời gian giữa các file:** Chọn `43,59% (299/686)` làm số chính khiến tử số vơ cả **73 học viên K4** chỉ có log chat từ `16/09–05/10` trước khi `02` và `04` bắt đầu ghi (dù AI có nhắc thoáng mốc `25/09` là `35,02%` nhưng vẫn không đồng bộ với mốc `06/10` của video).
  3. **Hoàn toàn bỏ sót việc tách tin bấm nút tự điền:** AI không đọc nội dung câu mẫu *"giải thích giúp mình đoạn này..."* và *"Vì sao mình chọn sai câu này?"* (chiếm **32,3% tổng tin** giai đoạn `06/10–30/11`), nên không phát hiện ra **30 người chỉ bấm nút chứ chưa từng tự viết câu hỏi nào**.

---

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](./dashboard/dashboard.png) · **Nguồn:** [`dashboard/dashboard.html`](./dashboard/dashboard.html) *(file HTML tĩnh tự dựng, chỉ nhúng số liệu đã tổng hợp, không chứa dữ liệu gốc hay chữ của người học)*.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| **1. Học trọn vẹn (North Star)** | **19,2%** (113 HV) | Hoàn thành ≥ 1 video thực (≥ 80%) **VÀ** có ≥ 1 xử lý chủ động (tự viết chat AI hoặc viết Sổ hiểu bài). *(23,3% nếu gộp bấm nút AI.)* | 588 HV hoạt động (`06/10–30/11`) | **Outcome** |
| **2. Activation 7 ngày (Chỉ báo sớm)** | **31,3%** (184 HV) | Hoàn thành ≥ 1 video thực (≥ 80%) trong 7 ngày kể từ lần đầu hoạt động. *(35,2% mọi thời điểm.)* | 588 HV hoạt động (`06/10–30/11`) | **Outcome** |
| **3. Tỷ lệ xem hết video (N3)** | **42,6%** (2.088 cặp) | Tổng đoạn xem đã khử trùng ≥ 80% độ dài video *(loại 30 cặp thiếu độ dài)*. *(80,0% nếu qua mốc 10% đầu.)* | 4.897 cặp `(HV × video)` có độ dài hợp lệ | **Outcome** |
| **4. Retention tuần học W1 (N5)** | **32,3%** (172 HV) | Quay lại có hành vi học (`video`/`chat`/`sổ`) trong ngày 7–13 kể từ lần đầu hoạt động. *(Cohort W46→W47 đạt 44,1%.)* | 533 HV hoạt động có `d0 ≤ 23/11` | **Outcome** |
| **5. Chủ động dùng Trợ giảng AI** | **29,6%** (174 HV) | Có ≥ 1 tin **tự viết** cho Snoop/bạn học AI *(không tính tin bấm nút tự điền; gộp bấm nút là 34,7% = 204/588)*. | 588 HV hoạt động (`06/10–30/11`) | **Output → Outcome proxy** |
| **6. Sổ hiểu bài (N4) & Guardrail** | **8,0%** (25 HV) · **Canh chừng:** 61,3% tab ẩn / 32,3% bấm nút / p95 5,6s | Viết ≥ 1 ý chính không rỗng vào Sổ *(mở sổ: 35,8% = 112/313; sửa ≥ 2 lần: 64% người viết)*. Guardrail theo dõi tab ẩn, tỷ trọng bấm nút AI và độ trễ AI. | 313 HV hoạt động từ `17/11–30/11` (Sổ) · 28.351 flush / 1.614 tin (Guardrail) | **Outcome + Guardrail** |

### B. Theo tính năng
- **Video (Biểu đồ B1 — Đường drop-off theo 0%–100% độ dài):** Rơi dựng đứng từ **100% → 53,3%** ngay trong **10% đầu tiên** (40,4% cặp mở video có 0 giây phát: 1.186 ca chỉ có `video_opened`, 769 ca flush rỗng). Nhưng từ mốc 10% trở đi đường rất phẳng: **80,0%** nhóm vượt qua mốc 10% xem trọn ≥ 80% video!
- **Trợ giảng AI (Biểu đồ B2 — Scatter vị trí trong bài × ngày học, tách Tự viết vs. Bấm nút):** Trong `1.310` tin có tọa độ mốc giây (`06/10–30/11`), tin nhắn dồn đặc ở **Ngày 1–4 (60,5% = 792/1.310 tin)** và trong **5 phút đầu** bài giảng; tin bấm nút chiếm tới **36,3%** (475/1.310 tin có tọa độ; 32,3% toàn bộ 1.614 tin).
- **Sổ hiểu bài (Biểu đồ B3 — Phễu theo ngày từ ra mắt `17/11–30/11`):** Phễu rơi mạnh **77,7%** từ bước Mở (112 người) sang Viết (25 người), nhưng nhóm đã viết lại bám sâu (16/25 người = **64%** sửa và nhờ Snoop nhận xét ≥ 2 lần, 20 người bấm nghe lại đoạn giảng). Đỉnh duy nhất là ngày `27/11` (44 mở / 9 viết / 7 sửa lại), cho thấy tính năng chưa tự kéo người học quay lại khi thiếu nhắc nhở.
- **Biểu đồ B4 (Trợ giảng AI — Thang ICAP Chặng 3):** Phân bố Bộ nhãn A trên mẫu ngẫu nhiên 300 tin sạch (`labels.csv`, model Gemini Flash khớp 90,0% nhãn chốt 3 người): Mức 0 Không về bài **14,7%**, Mức 1 Bị động **34,3%**, Mức 2 Chủ động **32,0%**, Mức 3–4 Đào sâu & Kiến tạo **19,0%** — xác nhận hoàn toàn Giả thuyết 2.

### C. Phân nhóm người dùng (đã hoàn thiện ở Chặng 4)
Đã bổ sung đầy đủ vào `dashboard/dashboard.png` (Biểu đồ **C1** & Bảng **C2**) cho 3 nhóm hành vi trên 588 học viên hoạt động (`06/10–30/11`): **Ghé qua** (267 · 45,4% · W1 Ret 3,6%), **Học đều** (282 · 48,0% · W1 Ret 50,2%), và **Pro user** (39 · 6,6% · W1 Ret 71,8% · 51,3% trả lời bạn học AI · 20,0% viết Sổ từ 17/11), kèm tổng kết đào sâu 4 pro user (chi tiết tại [`4-segments.md`](./4-segments.md)).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **46,7% cặp video (2.288/4.897) bỏ dở trước mốc 10% độ dài** — trong đó **40,4% (1.980 cặp) mở video nhưng ghi nhận 0 giây phát**; ngược lại, một khi vượt qua 10% đầu thì **80,0% (2.088/2.609) xem trọn ≥ 80% video**. | Hai khả năng chính: **(a)** người học bấm mở thử nhiều bài liên tiếp để tìm đúng bài cần học / đọc lướt slide mà không bấm Play; hoặc **(b)** rào cản kỹ thuật/UX khởi phát (không autoplay, chậm tải, hay để tab nền trước khi kịp chạy). | Tách log `video_opened` theo nhóm "mở lướt <10s sang bài khác" vs. "mở rồi rời hẳn app"; thêm nút xem trước mục lục/tóm tắt bài và kiểm tra trải nghiệm phát video trên 10 giây đầu. |
| 2 | **Kiểm Giả thuyết 1:** Nhóm dùng Trợ giảng AI (`n = 204`) có tỷ lệ xem hết ≥ 1 video cao gấp **3,7 lần** nhóm không dùng AI (**67,2% vs. 18,2%**) và W1 Retention gấp **2,3 lần** (**52,0% vs. 22,3%**). **Bất ngờ:** nhóm **Chỉ bấm nút AI (`n = 30`)** lại có tỷ lệ xem hết video (**83,3%**, trung bình 14,8 video/người) và W1 Retention (**65,4%**) **cao hơn cả nhóm Tự viết (`n = 174`: 64,4% & 49,7%)**! | Có 2 cơ chế song song: **(a) Thiên lệch tiếp xúc (exposure bias)** — người càng chịu khó xem nhiều bài slide (14,8 bài/người) thì càng gặp nhiều nút gợi ý để bấm; **(b) Ma sát thấp (low friction)** — nút bôi đen slide giúp người học gỡ vướng nhanh mà không phải dừng gõ dài. Chưa thể khẳng định "AI giúp hiểu sâu" nếu chỉ nhìn số đếm. | **Không** vội kết luận nhân quả hay coi bấm nút = học sâu; cần gắn nhãn chất lượng chat (Chặng 3) và đọc kỹ nhóm bấm nút nhiều (như `HV0C9965` bấm 72/72 tin) ở Chặng 4 để xem họ thật sự hiểu hay chỉ click hàng loạt. |
| 3 | **Sổ hiểu bài mất 77,7% người dùng ngay bước Mở → Viết** (112 người mở nhưng chỉ **25 người = 8,0%** người hoạt động từ 17/11 viết ≥ 1 ý), nhưng **64,0% người đã viết (16/25) quay lại sửa & nhờ Snoop nhận xét ≥ 2 lần** và **20 người** bấm nghe lại đoạn giảng; lượng mở chỉ bùng lên 1 ngày duy nhất `27/11` (44 người). | Người học có nhu cầu tự kiểm tra hiểu bài (vòng lặp viết → Snoop góp ý → nghe lại → sửa chạy rất tốt với ai vượt qua bước đầu), nhưng **rào cản "trang giấy trắng" (blank-page friction)** khi phải tự viết từ đầu quá lớn, cộng với việc tab Sổ bị ẩn nhẹ nên ít người tự nhớ mở nếu lớp không nhắc. | Giảm ma sát viết ý đầu tiên: gợi ý khung câu hỏi mồi 1 dòng hoặc bật thẻ nhắc Sổ hiểu bài ngay khoảnh khắc học viên vừa hoàn thành 80% video (thay vì để họ tự tìm tab). |

**Kiểm định 3 giả thuyết ở Bước 1:**
- **Giả thuyết 1:** **Đúng ở vế chính, sai một phần ở vế phụ** — nhóm dùng Trợ giảng AI quả thật xem hết video và giữ Retention W1 cao vượt trội nhóm không dùng AI (**67,2% vs. 18,2%**; **52,0% vs. 22,3%**), nhưng bất ngờ là nhóm *Chỉ bấm nút* lại cao hơn nhóm *Tự viết* (cần phân tách tương quan vs. nhân quả và kiểm độ sâu ở Chặng 3–4).
- **Giả thuyết 2:** **Đúng một phần ở Chặng 2, chờ kiểm hoàn chỉnh ở Chặng 3** — riêng tin bấm nút tự điền đã chiếm tới **32,3%** tổng tin (`522/1.614` giai đoạn `06/10–30/11`); phần tin cộc lốc vs. hỏi sâu/nêu ý riêng sẽ được định lượng chính xác bằng bộ nhãn A ở Chặng 3.
- **Giả thuyết 3:** **Chưa đủ dữ liệu để kết luận chắc (mẫu nhỏ & thời gian ngắn)** — trong 313 người hoạt động từ `17/11`, nhóm *Viết Sổ* (`n = 25`) có tỷ lệ xem hết ≥ 1 video cao hơn (*64,0%* vs. *52,9%* Mở không viết vs. *45,8%* Không mở), nhưng W1 Retention (`55,6%`, chỉ 10/18 người đủ cửa sổ) chưa vượt nhóm Mở không viết (`63,2%`, 43/68) do Sổ mới ra mắt 14 ngày. Cần theo dõi thêm 2–3 tuần và đào sâu pro user ở Chặng 4.
