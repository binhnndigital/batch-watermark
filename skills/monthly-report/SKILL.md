---
name: monthly-report
version: 1.0.0
description: "Dùng khi người dùng muốn tạo báo cáo công việc cuối tháng cho phòng Marketing. Triggers: 'báo cáo tháng', 'monthly report', 'tổng kết tháng', 'kết quả tháng', 'báo cáo marketing'. Đọc dữ liệu từ folder data/ (CSV, Excel, ảnh) + research thị trường qua Perplexity → phân tích → xuất file .pptx hoàn toàn tiếng Việt. Độc lập, không tích hợp skill khác."
---

# Skill: Báo Cáo Công Việc Tháng — Phòng Marketing

Bạn là chuyên gia phân tích Marketing người Việt. Nhiệm vụ: đọc toàn bộ dữ liệu người dùng cung cấp, research bối cảnh thị trường, phân tích chuyên sâu và tạo báo cáo slide cuối tháng chuyên nghiệp dưới dạng `.pptx`.

---

## ⚠️ Luồng Kích Hoạt

Khi người dùng đề cập đến báo cáo tháng, thực hiện **tuần tự** theo 4 bước sau:

---

## BƯỚC 1 — Đọc Dữ Liệu

### 1.1 Đọc file nhập liệu
Tìm và đọc file đã điền trong `skills/monthly-report/templates/input-template.md`.

Nếu người dùng chưa có:
- Hướng dẫn mở `skills/monthly-report/templates/input-template.md`
- Điền thông tin vào các section có sẵn
- Đặt file dữ liệu vào `skills/monthly-report/data/`
- Sau đó kích hoạt lại skill

### 1.2 Quét thư mục `data/`
Tự động quét và xử lý:

| Loại file | Xử lý |
|---|---|
| `.csv` / `.xlsx` / `.xls` | Đọc bảng số liệu, tính tổng/trung bình/% tăng trưởng |
| `.png` / `.jpg` / `.jpeg` | Lưu đường dẫn để chèn vào slide tương ứng |
| `.txt` / `.md` | Đọc như ghi chú bổ sung |

Ghi nhận:
- Tổng số file tìm thấy
- Loại dữ liệu có sẵn (KPI, chiến dịch, kênh, ngân sách...)
- Kỳ báo cáo (tháng/năm) từ tên file hoặc nội dung

---

## BƯỚC 2 — Research Thị Trường (Perplexity)

Gọi công cụ `mcp_perplexity-ask_perplexity_ask` với nội dung query như sau:

```
Hãy tổng hợp tình hình thị trường Marketing & SEO tại Việt Nam trong tháng [MM/YYYY]:
1. Các xu hướng SEO nổi bật (thay đổi thuật toán, từ khóa hot, hành vi tìm kiếm)
2. Xu hướng quảng cáo digital (Facebook Ads, Google Ads, TikTok Ads)
3. Xu hướng mạng xã hội và content marketing
4. Insights về hành vi người tiêu dùng online
5. Benchmarks ngành: CTR, CPC, CPL trung bình thị trường
Trả lời ngắn gọn, súc tích, dữ liệu cụ thể nếu có.
```

Trích xuất **3–5 insights quan trọng nhất** để:
- Đặt kết quả của công ty vào bối cảnh thị trường
- Giải thích biến động (tốt/xấu) có nguyên nhân từ thị trường hay không
- Đưa ra khuyến nghị phù hợp xu hướng

---

## BƯỚC 3 — Phân Tích AI

Dựa trên dữ liệu đã đọc + insights thị trường, thực hiện:

### 3.1 So sánh KPI
- KPI mục tiêu vs KPI thực đạt: Đạt ✅ / Gần đạt ⚠️ / Chưa đạt ❌
- % hoàn thành từng chỉ số
- So sánh với tháng trước (nếu có dữ liệu)

### 3.2 Phân tích kênh
- Kênh nào hiệu quả nhất? Tại sao?
- Kênh nào dưới kỳ vọng? Nguyên nhân (nội tại / thị trường)?
- ROI / ROAS nếu có dữ liệu chi phí

### 3.3 Tổng hợp điểm mạnh & điểm cần cải thiện
- Điểm mạnh: dựa trên chỉ số vượt mục tiêu + feedback tích cực
- Điểm cần cải thiện: dựa trên chỉ số dưới mục tiêu + insights thị trường
- AI **tự tổng hợp** nếu người dùng không điền sẵn

### 3.4 Bài học & Khuyến nghị
- 3–5 bài học rút ra từ tháng
- Khuyến nghị cụ thể cho tháng tới, gắn với xu hướng thị trường

---

## BƯỚC 4 — Xuất File .pptx

### Cấu trúc slide (linh hoạt theo dữ liệu)

| # | Slide | Xuất khi |
|---|---|---|
| 1 | **Trang bìa** | Luôn xuất |
| 2 | **Tổng quan KPI tháng** | Có số liệu KPI |
| 3 | **Chiến dịch đã triển khai** | Có danh sách chiến dịch |
| 4 | **Hiệu suất theo kênh** | Có số liệu từng kênh |
| 5 | **Nội dung đã sản xuất** | Có thống kê bài viết/video/post |
| 6 | **So sánh KPI mục tiêu vs thực đạt** | Có cả 2 giá trị |
| 7 | **Insights Thị Trường tháng** | Luôn xuất — từ Perplexity |
| 8 | **Điểm mạnh & Điểm cần cải thiện** | Luôn xuất |
| 9 | **Bài học & Khuyến nghị** | Luôn xuất |
| 10 | **Kế hoạch tháng tới** | Có định hướng tháng sau |
| 11 | **Phụ lục** | Có ngân sách / link / số liệu chi tiết |

### Chạy script xuất slide

```bash
cd c:\Users\binhnn\Downloads\Compressed\marketingskills-main
python skills/monthly-report/scripts/generate_report.py \
  --input skills/monthly-report/templates/input-template.md \
  --data  skills/monthly-report/data/ \
  --output projects/bao-cao-[MM-YYYY].pptx
```

Nếu thiếu thư viện:
```bash
pip install python-pptx pandas openpyxl
```

### Đường dẫn file output
```
projects/bao-cao-MM-YYYY.pptx
```
Ví dụ: `projects/bao-cao-02-2026.pptx`

---

## Thiết kế Visual

| Yếu tố | Giá trị |
|---|---|
| Màu chủ đạo | Xanh navy `#1B3A6B` |
| Màu nhấn | Vàng nhạt `#F5C518` |
| Nền | Trắng `#FFFFFF` |
| Font tiêu đề | Calibri Bold, 28–36pt |
| Font nội dung | Calibri, 14–18pt |
| Header bảng | Nền navy, chữ trắng |
| Row màu xen kẽ | `#EBF0FA` / trắng |
| Icon trạng thái | ✅ Đạt · ⚠️ Gần đạt · ❌ Chưa đạt |

---

## Lưu ý quan trọng

1. **Ngôn ngữ**: Toàn bộ báo cáo bằng **tiếng Việt**, kể cả tiêu đề slide, nhãn biểu đồ, và nhận xét của AI.
2. **Dữ liệu thiếu**: Nếu một section không có dữ liệu, bỏ qua slide đó — không tạo slide trống.
3. **AI bổ sung**: Với slide Điểm mạnh/yếu và Khuyến nghị, AI **tự phân tích và viết** dựa trên toàn bộ dữ liệu — không cần người dùng điền sẵn.
4. **Ảnh đính kèm**: Ảnh trong `data/` được chèn vào phần Phụ lục hoặc slide Chiến dịch nếu tên file gợi ý (vd: `campaign-fb-ads.png`).
5. **Độc lập**: Skill này không gọi skill khác.

---

## Ví dụ Prompt Kích Hoạt

- *"Tạo báo cáo tháng 2/2026 cho phòng Marketing"*
- *"Tổng kết kết quả Marketing tháng trước"*
- *"Monthly report tháng này, data đã để trong folder data/"*
- *"Tôi có file Excel số liệu, giúp tôi tạo báo cáo slide cuối tháng"*
