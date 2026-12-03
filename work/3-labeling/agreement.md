# Độ khớp và phân bố nhãn · Chặng 3

## Tình trạng dữ liệu đối chiếu

Không tính độ khớp người–người hoặc model–nhãn chốt: `data/hand_label_sheet.csv` hiện để trống `nhan_nguoi_1`; chưa có nhãn người thứ nhất hay `nhan_chot` để làm chuẩn. Các giá trị `nhan_nguoi_2` trong `hand-labels.csv` là lượt AI đã được ghi ở cột này theo yêu cầu thao tác trước đó, không phải người gắn nhãn độc lập. Không dùng chúng như nhãn vàng.

| So sánh | Khớp / 30 | % |
|---|---:|---:|
| Người 1 với người 2 | Chưa tính | — |
| Model với nhãn chốt | Chưa tính | — |
| Model sau sửa với nhãn chốt | Chưa tính | — |

## Bảng nhầm lẫn

Chưa lập được: chưa có bộ dự đoán model và nhãn chốt tương ứng. Không điền số 0 vì đó sẽ hàm ý đã so sánh mà không có trường hợp khớp.

## Ba tin model gắn sai

Chưa xác định được vì chưa có đầu ra model trên 30 tin và đáp án chốt. Không thể gắn mã tin sai một cách có căn cứ.

## Phân bố nhãn

Lượt nhãn AI thứ hai trên 30 tin tay (không phải phân bố mẫu 300):

| Nhãn A | Số tin | Tỷ lệ |
|---|---:|---:|
| `tu_hoi` | 9 | 30,0% |
| `bam_nut` | 5 | 16,7% |
| `hoi_sau` | 4 | 13,3% |
| `ngoai_bai` | 4 | 13,3% |
| `coc_loc` | 3 | 10,0% |
| `dap_ngan` | 3 | 10,0% |
| `neu_y_rieng` | 2 | 6,7% |
| **Tổng** | **30** | **100%** |

Phân bố trên 300 tin chưa có vì chưa chạy model; không coi phân bố 30 tin chọn sẵn là ước lượng toàn bộ chat.
