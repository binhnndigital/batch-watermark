# 📁 Thư Mục Data — Hướng Dẫn Sử Dụng

Đặt tất cả file dữ liệu tháng vào thư mục này trước khi chạy skill `monthly-report`.

---

## Các loại file được hỗ trợ

| Loại file | Mô tả | Ví dụ tên file |
|---|---|---|
| `.csv` | Số liệu dạng bảng | `ga-thang2-2026.csv` |
| `.xlsx` / `.xls` | Báo cáo Excel | `facebook-ads-t2.xlsx` |
| `.png` / `.jpg` | Ảnh kết quả, screenshot báo cáo | `google-ads-screenshot.png` |
| `.md` / `.txt` | Ghi chú, nhận xét bổ sung | `notes-thang2.md` |

---

## Gợi ý đặt tên file

Đặt tên file rõ ràng để AI nhận biết nội dung:

```
data/
├── ga-thang2-2026.csv          ← Google Analytics tháng 2
├── facebook-ads-t2.xlsx        ← Số liệu Facebook Ads
├── google-ads-t2.xlsx          ← Số liệu Google Ads
├── email-campaign-t2.csv       ← Kết quả Email Marketing
├── kpi-tong-hop.xlsx           ← KPI tổng hợp toàn phòng
├── chien-dich-valentine.png    ← Screenshot chiến dịch Valentine
└── notes-thang2.md             ← Ghi chú thêm
```

---

## Cấu trúc CSV mẫu (GA4 / Analytics)

```csv
Ngày,Phiên,Người dùng,Trang xem,Thời gian TB,Tỷ lệ thoát,Chuyển đổi
01/02/2026,420,380,1240,2m15s,62%,8
02/02/2026,385,340,980,1m58s,65%,5
...
```

---

## Cấu trúc Excel mẫu (Chiến dịch Ads)

| Tên chiến dịch | Ngân sách | Clicks | Impressions | CTR | CPC | Conversions | Cost |
|---|---|---|---|---|---|---|---|
| Valentine_Lead_Gen | 5,000,000 | 1,240 | 85,000 | 1.46% | 4,032 | 34 | 4,500,000 |

---

> **Lưu ý**: AI sẽ tự động đọc và phân tích tất cả file trong thư mục này. Không cần chỉnh sửa gì thêm.
