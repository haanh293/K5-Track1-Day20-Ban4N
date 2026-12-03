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
