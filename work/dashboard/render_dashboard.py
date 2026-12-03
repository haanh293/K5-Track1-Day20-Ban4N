from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).with_name("dashboard.png")
W, H = 1800, 1470
im = Image.new("RGB", (W, H), "#f2f5f9")
d = ImageDraw.Draw(im)
FONT = "C:/Windows/Fonts/arial.ttf"
BOLD = "C:/Windows/Fonts/arialbd.ttf"

def f(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)

def box(x, y, w, h, color="white", radius=16):
    d.rounded_rectangle((x, y, x+w, y+h), radius=radius, fill=color)

def text(x, y, value, size=19, color="#172033", bold=False):
    d.text((x, y), value, font=f(size, bold), fill=color)

box(30, 25, 1740, 125, "#14243d", 18)
text(60, 47, "Preclass · Sức khỏe học tập", 34, "white", True)
text(60, 101, "10/09–30/11/2026 · giờ Việt Nam · lọc labcoach-k3 và dev (26 tài khoản)", 18, "#c5d2e4")

kpis = [
    ("Người hoạt động", "580", "2.089 tài khoản sau lọc · session_started"),
    ("Video đạt độ phủ ≥90%", "69,1%", "2.033 / 2.945 cặp người học–video"),
    ("Dùng trợ giảng AI", "51,2%", "297 / 580 người hoạt động"),
    ("Viết trong Sổ hiểu bài", "4,7%", "27 / 580 · quan sát 17–30/11"),
    ("Activation trong 7 ngày", "Chưa tính", "Các nguồn không có cohort khớp"),
    ("North Star: tự viết rồi ôn", "Thiếu tracking", "Cần nối entry với sự kiện ôn"),
]
for i, (label, value, detail) in enumerate(kpis):
    x, y = 30 + (i % 3) * 590, 170 + (i // 3) * 145
    box(x, y, 565, 125)
    text(x+20, y+15, label, 17, "#526178")
    text(x+20, y+42, value, 32, "#155eef", True)
    text(x+20, y+91, detail, 15, "#64748b")

box(30, 480, 850, 435)
box(900, 480, 870, 435)
text(55, 505, "Số liệu theo tính năng", 25, bold=True)
feature_rows = [
    ("VIDEO", "2.033 / 2.945 · 69,1%", "Cặp người–video có hợp đoạn phát đạt ≥90% độ dài"),
    ("TRỢ GIẢNG AI", "2.079 tin · 297 người", "1.790 câu hỏi · 207 trả lời · 82 lượt gọi tên"),
    ("SỔ HIỂU BÀI", "103 ý · 27 người", "487 lượt mở · 115 người · 165 sự kiện nhận xét"),
]
for i, (name, metric, definition) in enumerate(feature_rows):
    y = 565 + i * 105
    text(55, y, name, 16, "#1756ba", True)
    text(210, y, metric, 19, bold=True)
    text(210, y+34, definition, 15, "#64748b")
    d.line((55, y+75, 850, y+75), fill="#e5eaf1", width=2)
text(55, 890, "Sổ ra mắt 17/11; số liệu là output hoặc proxy.", 14, "#64748b")

text(925, 505, "Phân nhóm người dùng", 25, bold=True)
segments = [("Ghé qua", 367, 63.3), ("Học đều", 98, 16.9), ("Chủ động", 115, 19.8)]
for i, (name, count, pct) in enumerate(segments):
    y = 585 + i * 85
    text(945, y, name, 19)
    text(1100, y, str(count), 19, bold=True)
    text(1200, y, f"{pct:.1f}%".replace(".", ","), 18, "#526178")
    box(1320, y+4, 380, 20, "#e6edf7", 8)
    box(1320, y+4, int(380*pct/100), 20, "#3b82f6", 8)
text(945, 850, "Chủ động: ≥5 tin hoặc ≥1 ý trong Sổ.", 14, "#64748b")
text(945, 875, "Học đều: phiên trên ≥3 ngày; nhóm loại trừ lẫn nhau.", 14, "#64748b")

box(30, 940, 1740, 460)
text(55, 965, "Insight và bước tiếp theo", 25, bold=True)
insights = [
    ("69,1% cặp đạt độ phủ 90%; 1.981 cặp có sự kiện kết thúc duy nhất.", "Dùng độ phủ làm proxy và bổ sung câu hỏi kiểm tra mức hiểu bài."),
    ("115 người mở Sổ, 27 người viết (chênh 88 người).", "Đo phễu mở → viết → nhận xét → ôn."),
    ("2.089 tài khoản sau lọc; 580 người đã bắt đầu phiên.", "Không xem phần còn lại là rời bỏ; cần ngày bắt đầu và lịch lớp."),
]
for i, (finding, action) in enumerate(insights):
    y = 1030 + i * 105
    text(60, y, finding, 19, bold=True)
    text(85, y+37, action, 17, "#526178")
text(55, 1370, "Retention tuần lịch: 30,7% (207/674 user-week), chỉ là proxy; tuần lớp và North Star cần tracking tốt hơn.", 14, "#64748b")
im.save(OUT)
