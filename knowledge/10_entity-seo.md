## 1. Entity SEO là gì?

Entity SEO là tối ưu nội dung xoay quanh **thực thể** (entities) — tức các đối tượng có danh tính rõ ràng mà Google hiểu qua Knowledge Graph: người, tổ chức, khái niệm, sản phẩm, địa điểm, sự kiện...

Google không chỉ khớp từ khóa, mà **hiểu mối quan hệ giữa các thực thể** để đánh giá trang web có thực sự bao phủ chủ đề sâu hay không.

---

## 2. Tại sao Entity SEO quan trọng?

- **Topical Authority**: Google đánh giá website có "thẩm quyền chủ đề" qua mật độ và chiều sâu bao phủ entities liên quan.
- **Semantic Search**: Tìm kiếm ngữ nghĩa dựa trên entities, không chỉ string matching.
- **Knowledge Panel & Rich Results**: Nội dung tối ưu entities dễ được Google trích xuất làm featured snippet.
- **AI/LLM Discovery**: Các LLM cũng xây dựng hiểu biết dựa trên entities, không chỉ keywords.

---

## 3. Cách nhận diện Entities từ từ khóa chính

### Bước 1: Phân tích từ khóa chính
Từ `main_keyword`, đặt câu hỏi:
- Chủ đề này liên quan đến **người/tổ chức** nào?
- Có **khái niệm chuyên ngành** nào cần giải thích?
- Có **sản phẩm/công cụ** cụ thể nào liên quan?
- Liên quan đến **địa điểm/thời gian** cụ thể nào?
- Có **quy trình/phương pháp** nào được nhắc đến?

### Bước 2: Liệt kê 3-7 entities chính
- Ưu tiên entities mà Google có trong Knowledge Graph.
- Entities phải trực tiếp liên quan đến chủ đề, không lan man.

### Ví dụ

| Từ khóa chính | Entities |
|---|---|
| "cách rang cà phê tại nhà" | cà phê Arabica, cà phê Robusta, máy rang cà phê, nhiệt độ rang, cà phê nhân xanh |
| "Google cập nhật Spam tháng 3/2026" | Google Search, Spam Update, SpamBrain, Google Search Console, webspam |
| "thiết kế website WordPress" | WordPress, Elementor, WooCommerce, hosting, tên miền, theme |
| "SEO on-page cho người mới" | on-page SEO, title tag, meta description, heading H1, internal link, Google Search Console |

---

## 4. Cách rải Entities tự nhiên trong nội dung

### Vị trí ưu tiên (theo thứ tự quan trọng)

1. **Mở bài** (đoạn đầu tiên): Nhắc 1-2 entity chính cùng với main_keyword.
2. **Heading H2/H3**: Khi entity phù hợp là subtopic, dùng làm heading.
3. **Thân bài**: Rải entities trong ngữ cảnh tự nhiên, giải thích khi cần.
4. **Kết bài**: Nhắc lại entity chính, kết nối với call-to-action.

### Quy tắc rải Entity

| Quy tắc | Giải thích |
|---|---|
| **Tự nhiên** | Entity phải nằm trong câu có nghĩa, không phải liệt kê |
| **Ngữ cảnh** | Mỗi lần nhắc entity phải kèm thông tin bổ sung có giá trị |
| **Không nhồi nhét** | Mỗi entity cần nhắc 2-4 lần/bài (tùy độ dài), không lặp vô nghĩa |
| **Biến thể** | Có thể dùng biến thể tự nhiên: "Google" → "công cụ tìm kiếm Google", "gã khổng lồ tìm kiếm" |
| **Co-occurrence** | Khi nhắc entity A, nên có entity liên quan B gần đó (Google + Search Console, WordPress + plugin) |

### Ví dụ ĐÚNG ✅
```
Google vừa phát hành bản cập nhật Spam tháng 3/2026, nhắm vào các website sử dụng 
kỹ thuật spam link. Hệ thống SpamBrain — công cụ AI phát hiện spam của Google — 
đã được nâng cấp để nhận diện chính xác hơn. Nếu website của bạn bị ảnh hưởng, 
hãy kiểm tra ngay trên Google Search Console.
```

### Ví dụ SAI ❌
```
Google cập nhật Spam. Google SpamBrain. Google Search Console. Spam Update 2026. 
Webspam Google. Đây là bài viết về Google Spam Update.
```

---

## 5. Mối liên hệ Entity — Topical Map — Internal Link

- **Central Entity** của website (xem `00_glossary-seo.md`) xác định "trọng tâm" cho toàn bộ topical map.
- Mỗi bài trong topical map bổ sung **sub-entities** cho Central Entity.
- **Internal links** giúp Google hiểu mối quan hệ giữa các entities → dùng **anchor text chứa entity** khi link.

**Ví dụ**: Website về cà phê (Central Entity: "cà phê")
- Bài Core: "Cà phê hạt rang xay" → Entities: cà phê Arabica, rang xay, pha phin
- Bài Outer: "Nguồn gốc cà phê Arabica" → Entities: cà phê Arabica, Ethiopia, vùng trồng
- Internal link anchor: `[cà phê Arabica có nguồn gốc từ Ethiopia](/nguon-goc-ca-phe-arabica)` → anchor text chứa entity

---

## 6. Checklist Entity SEO cho mỗi bài viết

- [ ] Đã nhận diện 3-7 entities từ `main_keyword`
- [ ] Đã liệt kê entities vào frontmatter (trường `entities`)
- [ ] Mở bài có nhắc đến entity chính
- [ ] Heading H2/H3 chứa entity khi phù hợp
- [ ] Entities rải đều trong thân bài, có ngữ cảnh
- [ ] Kết bài nhắc lại entity chính
- [ ] Internal links dùng anchor text chứa entity/keyword liên quan
- [ ] Không nhồi nhét entities — mỗi lần nhắc đều có giá trị thông tin
