# Độ khớp (Chặng 3)

*(Phần Bước 6 đang chờ hoàn tất 30 nhãn tay độc lập `nhan_nguoi_1`, `nhan_nguoi_2`, `nhan_nguoi_3` và chốt `nhan_chot` trên `data/hand_label_sheet.csv` → `hand-labels.csv`. Bản dự đoán baseline của model Prompt v1 trên 30 tin đã chạy xong và giữ kín ở ngoài repo để không làm thiên lệch quá trình gắn tay.)*

| So sánh | Khớp / 30 | % | Ghi chú |
|---|---:|---:|---|
| Cả 3 người khớp tuyệt đối (N1 = N2 = N3) | *(chờ ghép 3 cột gắn tay)* | | Kèm độ khớp từng cặp: N1–N2, N1–N3, N2–N3 |
| Model (prompt v1) với nhãn chốt | *(chờ `nhan_chot`)* | | Sẽ chấm toàn bộ 30 tin & tách nửa 1 (`stt 1–15`) vs nửa 2 (`stt 16–30`) |
| Model (prompt v2) với nhãn chốt | *(chờ sửa v2 trên nửa 1, kiểm trên nửa 2)* | | Đánh giá khách quan trên 15 tin giữ kín (`stt 16–30`) |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| *(chờ đối chiếu `nhan_chot`)* | | | |

## Phân bố nhãn trên mẫu ngẫu nhiên 300 tin sạch (Bước 5 & 7)

**Phạm vi & cách chạy:** Lấy mẫu ngẫu nhiên **300 tin** từ tập `2.027` tin sạch sau lọc 80 TK test/UAT (`random.Random(2026).sample(clean_chats, 300)`), gắn bằng model **Gemini Flash** theo 6 lô × 50 tin với Prompt phiên bản 1 (`work/3-labeling/labels.csv`, chỉ gồm mã tin, nhãn và lý do ngắn ≤ 12 chữ).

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
| `ho_tro_lam_bai` | 31 | 10,3% | Cần cải thiện giải thích đáp án ngay trong Checkpoint / Mini-lab. |
| `lam_quen_thu_app` | 24 | 8,0% | Thêm gợi ý câu hỏi trọng tâm khi mở khung chat để chuyển hóa lượt chào thử. |
| `khong_nhu_cau_hoc` *(Khác/Nhiễu)* | 21 | **7,0%** | Dưới ngưỡng 10%; tách nhiễu và gia cố guardrail chống prompt injection. |
| `thao_luan_cung_ai` | 20 | 6,7% | Tỷ lệ phản hồi thực chất với bạn học AI còn nhỏ so với 16.577 lần AI tự lên tiếng. |
| `tom_tat_tong_quan` | 18 | 6,0% | Bổ sung khung "Tóm tắt 3 ý chính" đầu bài giảm câu hỏi xin tóm tắt lặp lại. |
| `van_hanh_dinh_huong` | 12 | 4,0% | Bổ sung hướng dẫn ôn tập/link lớp học trong giao diện. |

### Đối chiếu Giả thuyết Chặng 2 & Định nghĩa thẻ "Dùng Trợ giảng AI" trên Dashboard
- **Kiểm Giả thuyết 2 (Chặng 2): ĐƯỢC XÁC NHẬN RÕ RÀNG.** Gần một nửa (**49,0%** = 147/300 tin) là không về bài (`14,7%`: cộc lốc/ngoài bài) hoặc bị động (`34,3%`: bấm nút/đáp ngắn). Chỉ **51,0%** là chủ động trở lên, và chỉ **19,0%** (57/300) thực sự đạt mức đào sâu (`hoi_sau` 13,3%) hoặc kiến tạo (`neu_y_rieng` 5,7%).
- **Quyết định cho thẻ KPI "Dùng Trợ giảng AI" trên Dashboard:** Giữ nguyên quy tắc Chặng 2 — **KHÔNG tính `bam_nut` và `coc_loc`/`ngoai_bai`** là "chủ động dùng Trợ giảng AI" trong thẻ chính (`29,6%` tự viết, đồng thời luôn ghi chú bên cạnh con số gộp `34,7%` để minh bạch). Biểu đồ phân bố mức chủ động Bộ nhãn A sẽ được đưa vào bản cập nhật Dashboard cuối cùng (cùng Phần C ở Chặng 4).
