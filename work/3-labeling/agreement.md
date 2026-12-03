# Độ khớp (Chặng 3)

## 1. Bảng tổng hợp độ khớp (30 tin phiếu gắn tay)

Ba thành viên (**N1: Nguyễn Hà Anh**, **N2: Đàm Hồng Thái**, **N3: Nguyễn Văn Tuấn**) gắn độc lập trên `data/hand_label_sheet.csv` → `work/3-labeling/hand-labels.csv`, sau đó chốt `nhan_chot` theo đa số 2/3 (7 ca) và đối chiếu ngữ cảnh log gốc `T01300` cho ca lệch 3/3 duy nhất (`T01301`). Model đánh giá mù hoàn toàn trên file tách riêng không chứa cột nhãn tay (`Prompt v1` và `Prompt v2` đều dùng **Gemini Flash**).

| So sánh | Toàn bộ (30 tin) | % | Nửa 1 (`stt 1–15`, dev) | Nửa 2 (`stt 16–30`, test giữ kín) | Hệ số Kappa |
|---|---:|---:|---:|---:|---:|
| **Cả 3 người khớp tuyệt đối (`N1 = N2 = N3`)** | **22 / 30** | **73,3%** | 13 / 15 (86,7%) | 9 / 15 (60,0%) | Fleiss' $\kappa = 0,769$ |
| Trung bình từng cặp người–người *(N1–N2: 22/30 · N1–N3: 28/30 · N2–N3: 23/30)* | **24,3 / 30** | **81,1%** | — | — | — |
| **Model (Prompt v1) với `nhan_chot`** | **27 / 30** | **90,0%** | 14 / 15 (93,3%) | **13 / 15 (86,7%)** | Cohen's $\kappa = 0,877$ |
| **Model (Prompt v2) với `nhan_chot`** *(sửa từ lỗi nửa 1, kiểm mù nửa 2)* | **25 / 30** | **83,3%** | **15 / 15 (100,0%)** | **10 / 15 (66,7%)** | Cohen's $\kappa = 0,794$ |

**Nhận xét quan trọng từ việc chia đôi 15 / 15 và so Model vs. Người:**
- **Phát hiện regression nhờ tách nửa giữ kín (`16–30`):** Khi sửa Prompt v1 → v2 dựa trên lỗi nửa 1 (`T00399`) và siết thêm Luật 10, điểm trên **nửa 1 tăng lên 15/15 (100%)**, nhưng điểm trên **nửa 2 giữ kín lại TỤT từ 13/15 (86,7%) xuống 10/15 (66,7%)**! Nguyên nhân là câu dặn *"không chắc là chép slide thì giữ `tu_hoi`"* trong Prompt v2 đã sửa đúng `#30 T02188` (`tu_hoi`) nhưng gây **over-correction**, làm mất cả 3 tin chép slide thật `#24 T01544`, `#25 T01075`, `#26 T01068` (recall `bam_nut` giảm từ `8/8` xuống `5/8`) và đánh lệch thêm `#21 T00350` sang `ngoai_bai`.
- **Quyết định thực tế:** Giữ **Prompt v1** cho bản gắn nhãn 300 tin (`labels.csv`, đạt **86,7%** trên tập giữ kín và $\kappa = 0,877$), đồng thời rút ra đề xuất kỹ thuật: thay vì bắt LLM đoán Luật 10 ("nghi chép slide"), đội sản phẩm nên **khớp bằng bảng danh sách câu gợi ý slide cố định (lookup table)** trước khi đưa qua LLM.
- **Model vs. Người–Người:** Prompt v1 khớp `nhan_chot` (**90,0%**, $\kappa = 0,877$) **cao hơn** mức khớp trung bình giữa 3 người (**81,1%**, Fleiss' $\kappa = 0,769$). Các điểm 3 người lệch nhau nhiều nhất (4/8 ca ở `#24, #25, #26, #30` về Luật 10 và `#20 T01301` thiếu ngữ cảnh AI xen giữa) cũng trùng khít với chỗ model dễ sai — chứng tỏ giới hạn hiện tại nằm ở **độ rõ của luật nghi chép và thiếu ngữ cảnh câu trả lời AI lượt trước**, không phải do năng lực model.

---

## 2. Bảng nhầm lẫn (Prompt v1): hàng là `nhan_chot`, cột là nhãn model

| `nhan_chot` \ `model v1` | `coc_loc` | `ngoai_bai` | `bam_nut` | `dap_ngan` | `tu_hoi` | `hoi_sau` | `neu_y_rieng` | Recall v1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`coc_loc`** (1) | **1** | 0 | 0 | 0 | 0 | 0 | 0 | 100% |
| **`ngoai_bai`** (3) | 0 | **3** | 0 | 0 | 0 | 0 | 0 | 100% |
| **`bam_nut`** (8) | 0 | 0 | **8** | 0 | 0 | 0 | 0 | 100% |
| **`dap_ngan`** (4) | 0 | 0 | 0 | **3** | 0 | 1 | 0 | 75% |
| **`tu_hoi`** (8) | 0 | 0 | 1 | 0 | **6** | 1 | 0 | 75% |
| **`hoi_sau`** (4) | 0 | 0 | 0 | 0 | 0 | **4** | 0 | 100% |
| **`neu_y_rieng`** (2) | 0 | 0 | 0 | 0 | 0 | 0 | **2** | 100% |

*(Độ chính xác từng nhãn không bị ảo do nhãn dễ: riêng 2 nhãn khó `hoi_sau` = 4/4 và `neu_y_rieng` = 2/2 đều đạt 100%; các tin prompt injection như `T00186` đều bị chặn chuẩn vào `ngoai_bai`, không làm model bị lái.)*

---

## 3. Ba tin model (Prompt v1) gắn sai

| Mã tin | Nhãn chốt | Model v1 gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| **`T00399`** *(stt 5, nửa 1)* | `tu_hoi` | `hoi_sau` | **Định nghĩa Luật 3 chưa đủ sắc / bị từ nối `"thế"` đánh lừa:** Tin trước hỏi về phần quan trọng nhất trong 4 thành phần prompt, tin này bắt đầu bằng `"thế..."` nhưng đã **đổi sang ý mới** (hỏi về *pipeline tuần tự*). Model thấy từ nối liền gắn `hoi_sau` thay vì kiểm tra có cùng ý không *(Prompt v2 đã sửa đúng ca này)*. |
| **`T01301`** *(stt 20, nửa 2)* | `dap_ngan` | `hoi_sau` | **Thiếu ngữ cảnh câu trả lời AI xen giữa:** Trên phiếu gắn tay cột `loi_ai_dang_duoc_tra_loi` bị trống (do `kieu = question`), chỉ có `tin_truoc = "giải thích bài học"`. Khi tra log gốc `T01300` mới thấy Snoop vừa hỏi lại *"chỗ nào bạn muốn rõ?"* và học viên chỉ đáp cụt 2 chữ *"phần pdf"* (Luật 11 → `dap_ngan`). Chính 3 người khi không xem log `T01300` cũng chia làm 3 nhãn khác nhau! |
| **`T02188`** *(stt 30, nửa 2)* | `tu_hoi` | `bam_nut` | **Luật 10 ("nghi chép") trong Prompt v1 quá nhạy:** Vì câu hỏi viết chuẩn chính tả, có dấu chấm hỏi và đối lập hẳn với tin gõ sai chính tả ngay trước đó, model đoán là chép câu gợi ý trên slide. Tuy nhiên khác với `#24–26`, câu này chỉ xuất hiện 1 lần duy nhất trong toàn bộ `05_tutor_chat.csv` (không có bằng chứng chép slide) nên đa số 2/3 chốt `tu_hoi`. |

---

## 4. Phân bố nhãn trên mẫu ngẫu nhiên 300 tin sạch (Bước 5 & 7)

**Phạm vi & cách chạy:** Lấy mẫu ngẫu nhiên **300 tin** từ tập `2.027` tin sạch sau lọc 80 TK test/UAT (`random.Random(2026).sample(clean_chats, 300)`), gắn bằng model **Gemini Flash** theo 6 lô × 50 tin với **Prompt phiên bản 1** (bản đạt kết quả tốt hơn trên nửa giữ kín `16–30`), lưu tại `work/3-labeling/labels.csv` (chỉ gồm mã tin, nhãn và lý do ngắn ≤ 12 chữ).

### Phân bố Bộ nhãn A (Mức độ chủ động & độ sâu — thang ICAP)

| Mức ICAP | Nhãn A | Số tin (/300) | Tỷ lệ | Tổng theo tầng |
|---|---|---:|---:|---:|
| 0 · Không về bài | `coc_loc` | 23 | 7,7% | **14,7%** (44 tin) |
| 0 · Không về bài | `ngoai_bai` | 21 | 7,0% | |
| 1 · Bị động | `bam_nut` | 92 | 30,7% | **34,3%** (103 tin) |
| 1 · Bị động | `dap_ngan` | 11 | 3,7% | |
| 2 · Chủ động | `tu_hoi` | 96 | 32,0% | **32,0%** (96 tin) |
| 3 · Đào sâu | `hoi_sau` | 40 | 13,3% | **19,0%** (57 tin) |
| 4 · Kiến tạo | `neu_y_rieng` | 17 | 5,7% | |

### Phân bố Bộ nhãn B (Nhu cầu nội dung khi nhắn AI)

| Nhãn B | Số tin (/300) | Tỷ lệ | Ý nghĩa hành động cho đội sản phẩm |
|---|---:|---:|---|
| `hieu_khai_niem` | 174 | 58,0% | Nhu cầu áp đảo: người học cần giải thích cơ chế/khái niệm ngay tại đoạn vướng. |
| `ho_tro_lam_bai` | 31 | 10,3% | Cải thiện lời giải thích đáp án ngay trong Checkpoint / Mini-lab. |
| `lam_quen_thu_app` | 24 | 8,0% | Thêm gợi ý câu hỏi trọng tâm khi mở khung chat để chuyển hóa lượt chào thử. |
| `khong_nhu_cau_hoc` *(Khác/Nhiễu)* | 21 | **7,0%** | Đạt chuẩn `< 10%`; tách nhiễu và gia cố guardrail chống prompt injection. |
| `thao_luan_cung_ai` | 20 | 6,7% | Phản hồi thực chất với bạn học AI rất ít so với 16.577 lần bạn học AI tự lên tiếng. |
| `tom_tat_tong_quan` | 18 | 6,0% | Bổ sung khung "Tóm tắt 3 ý chính" đầu bài giảm câu hỏi xin tóm tắt lặp lại. |
| `van_hanh_dinh_huong` | 12 | 4,0% | Bổ sung hướng dẫn ôn tập/link lớp học trong giao diện. |

### Đối chiếu Giả thuyết Chặng 2 & Định nghĩa thẻ "Dùng Trợ giảng AI" trên Dashboard
- **Kiểm Giả thuyết 2 (Chặng 2): ĐƯỢC XÁC NHẬN HOÀN TOÀN.** Gần một nửa (**49,0%** = 147/300 tin) là không về bài (`14,7%`: cộc lốc/ngoài bài) hoặc bị động (`34,3%`: bấm nút/đáp ngắn). Chỉ **51,0%** là chủ động trở lên, và chỉ **19,0%** (57/300) đạt mức đào sâu (`hoi_sau` 13,3%) hoặc kiến tạo (`neu_y_rieng` 5,7%).
- **Quyết định cho thẻ KPI "Dùng Trợ giảng AI" trên Dashboard:** **KHÔNG tính `bam_nut`, `coc_loc` và `ngoai_bai`** là "chủ động dùng Trợ giảng AI" ở thẻ chính (`29,6%` học viên có tin tự viết, luôn ghi chú con số gộp `34,7%` bên cạnh), đồng thời bổ sung biểu đồ phân bố Bộ nhãn A (ICAP) vào bản cập nhật Dashboard cuối ở Chặng 4.
