# Kỹ năng Marketing cho AI Agents

Bộ sưu tập các kỹ năng (skills) dành cho AI agent, tập trung vào các tác vụ marketing. Được xây dựng cho các technical marketer và founder muốn sử dụng AI coding assistants (như Antigravity, Claude Code, Cursor) để hỗ trợ tối ưu hóa chuyển đổi, viết quảng cáo (copywriting), SEO, analytics, và growth engineering.

 **Tối ưu cho Antigravity**: Repository này bao gồm:
- **Hỗ trợ Tự động hóa**: Các script Python/JS được tích hợp sẵn trong skills để thực thi ngay lập tức.
- **Nội dung Song ngữ**: Các hướng dẫn chính có sẵn bằng cả tiếng Anh và tiếng Việt.
- **Tương thích AI Tổng quát**: Prompt và hướng dẫn được tinh chỉnh cho mọi LLM tiên tiến.

Được xây dựng bởi [Corey Haines](https://corey.co?ref=marketingskills) và được tối ưu hóa cho cộng đồng Việt Nam.

## Skills là gì?

Skills là các file markdown cung cấp kiến thức chuyên môn và quy trình làm việc (workflow) cho AI agent. Khi bạn thêm chúng vào dự án, trợ lý AI của bạn có thể nhận biết khi nào bạn đang làm việc trên một tác vụ marketing và áp dụng đúng các framework và thực tiễn tốt nhất.

## Cài đặt (Setup)

Đơn giản là mở thư mục này trong trình soạn thảo code AI của bạn (VSCode/Cursor/Antigravity). Không cần cài đặt gì thêm.

## Cách sử dụng (Usage)

Khi đã mở dự án, chỉ cần nhờ trợ lý AI giúp đỡ các tác vụ marketing:

```
"Giúp tôi tối ưu trang landing page này để tăng chuyển đổi"
"Viết email ra mắt tính năng mới"
"Audit SEO cho trang chủ của tôi"
```

Bạn cũng có thể gọi trực tiếp các skill:

```
/page-cro
/email-sequence
/seo-audit
```

## Danh mục Skills

### Tối ưu Chuyển đổi (Conversion Optimization)
- `page-cro`: Tối ưu bất kỳ trang marketing nào
- `signup-flow-cro`: Quy trình đăng ký
- `onboarding-cro`: Kích hoạt người dùng sau đăng ký
- `form-cro`: Form thu thập lead

### Nội dung & Copy (Content & Copy)
- `copywriting`: Viết nội dung trang marketing
- `copy-editing`: Biên tập và chuốt lại nội dung
- `email-sequence`: Chuỗi email tự động
- `social-content`: Nội dung mạng xã hội
- `social-planner`: Lập kế hoạch content tuần/tháng cho Facebook & Instagram — caption đầy đủ, export Excel theo màu topic
- `style-mimicker`: Học và lưu phong cách viết cá nhân (VD: "Binhnn Digital"), áp dụng cho mọi skill viết nội dung

### SEO & Khám phá (SEO & Discovery)
- `seo-audit`: Audit SEO kỹ thuật và on-page
- `programmatic-seo`: Tạo trang SEO quy mô lớn (Scaling)
- `competitor-alternatives`: Trang so sánh đối thủ
- `schema-markup`: Dữ liệu có cấu trúc

### Chiến lược & Kiếm tiền (Strategy & Monetization)
- `marketing-ideas`: 140 ý tưởng marketing SaaS
- `marketing-psychology`: Các mô hình tâm lý học
- `launch-strategy`: Ra mắt sản phẩm
- `pricing-strategy`: Chiến lược giá

## 🚀 Quy trình SEO Tổng thể (Mới)

Repository này hiện bao gồm một **Quy trình SEO 10 Bước (10-Step SEO Workflow)** giúp tự động hóa toàn bộ quá trình từ nghiên cứu đến mở rộng quy mô.

### Cách chạy trong VSCode / Antigravity
1.  **Mở Dự án**: Mở thư mục `marketingskills-main` trong VSCode (hoặc Antigravity).
2.  **Kích hoạt Lệnh**: Gõ `Run SEO Workflow` vào khung chat, hoặc yêu cầu: *"Start a full SEO project for [Topic]"* (Bắt đầu dự án SEO cho [Chủ đề]).

**Ví dụ Test**:
- *"Chạy full for bán cà phê hạt"* (Bắt đầu quy trình đầy đủ 10 bước)
- *"Gen content separate for bán điện thoại"* (Chỉ chạy Bước 5/6 để tạo nội dung)

### Các Tính năng Chính
-   **Tự động hóa Python**: Tự động tạo thư mục, file Excel, và file Markdown.
-   **Nhận biết Ngữ cảnh**: Luôn đọc lịch sử dự án trước khi thực hiện bước tiếp theo.
-   **Nhập vai (Role-Play)**: Tự động phát hiện nếu dự án là "Cà phê", "Công nghệ", hay "SaaS" để đóng vai chuyên gia phù hợp (ví dụ: Barista am hiểu về hạt Robusta).

## License

MIT - Sử dụng thoải mái.
