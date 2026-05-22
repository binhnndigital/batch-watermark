# Global Output Rules — Content Skills

> **MANDATORY**: Mọi yêu cầu liên quan đến tạo nội dung (viết mới, chỉnh sửa, tối ưu, rewrite) phải xuất kết quả ra file `.md`.

## Output Path Convention

```
projects/[project-name]/contents/[slug-tieu-de].md
```

### Path Rules
1. **Project folder**: Xác định qua **Active Project Detection** (xem bên dưới). Default: `projects/demo/`
2. **Contents subfolder**: Luôn đặt file `.md` trong subfolder `contents/`
3. **File naming**: Slug tiếng Việt không dấu, viết thường, dùng dấu gạch nối
   - "Cách chọn màu tóc phù hợp" → `cach-chon-mau-toc-phu-hop.md`
   - "SEO cho người mới bắt đầu" → `seo-cho-nguoi-moi-bat-dau.md`
   - "Is SEO Dead in 2026" → `is-seo-dead-in-2026.md`

### Examples
```
projects/demo/contents/cach-chon-mau-toc-phu-hop.md
projects/amiro-hair-studio/contents/5-sai-lam-khi-nhuom-toc.md
projects/binhnn-digital/contents/seo-co-chet-khong.md
```

---

## Mandatory Content Creation Workflow (BẮT BUỘC)

> **⚠️ QUY TRÌNH VIẾT BÀI MỚI:** Mỗi khi bắt đầu viết 1 bài content mới, bạn PHẢI tuân thủ nghiêm ngặt luồng công việc 3 bước sau:

1. **Bước 1 - Tạo Outline**: Tuyệt đối không viết bài ngay. Đầu tiên, hãy sử dụng skill `outline-content` để tạo một dàn ý chi tiết và một Writer Briefing. Trả kết quả dàn ý này ra file `.md` (lưu vào thư mục `projects/[project-name]/outlines/[slug].md`).
2. **Bước 2 - Chờ phê duyệt**: Cung cấp đường dẫn file outline cho user và chờ user xác nhận hoặc yêu cầu "hãy viết theo outline".
3. **Bước 3 - Tiến hành viết bài**: Chỉ viết bài hoàn chỉnh (vào thư mục `contents/`) sau khi user đã đồng ý với outline.

---

## Active Project Detection (BẮT BUỘC)

> **⚠️ TRƯỚC khi viết bất kỳ nội dung nào**, bạn PHẢI xác định đúng project đang hoạt động.

### Logic ưu tiên (theo thứ tự)

1. **User chỉ định rõ project name** → Dùng luôn (ví dụ: "viết bài cho project coffee-beans-vn")
2. **Tìm theo Title/Keyword**: Nếu user yêu cầu viết bài có title cụ thể → Chạy script `find_project_by_title(title)` từ `skills/topical-map/scripts/load_project_context.py` để scan tất cả `projects/*/` tìm file Excel chứa title matching.
3. **Chỉ có 1 project** (ngoài `demo/`) → Dùng luôn project đó.
4. **Nhiều project, không xác định được** → Hỏi user: *"Bạn đang muốn viết cho project nào?"* và liệt kê danh sách projects.

### Khi đã xác định project

1. **Load project context**: Chạy `load_project_context(project_name)` để đọc tất cả file Excel.
2. **Tìm article context**: Chạy `find_article_context(project_name, article_title)` để lấy metadata (Description, Main Keyword, URL, Internal Links).
3. **Truyền context vào skill**: Mọi thông tin từ Excel PHẢI được truyền vào quá trình viết bài.

### Script tham chiếu
```
skills/topical-map/scripts/load_project_context.py
```

---

## Which Skills Must Follow This Rule

| Skill | Applies? | Notes |
|---|---|---|
| `content-optimizer` | ✅ YES | Tối ưu bài đã có → .md (bài hoàn chỉnh sau optimize) |
| `copywriting` | ✅ YES | All new page copy → .md |
| `copy-editing` | ✅ YES | Edited/rewritten content → .md |
| `page-cro` | ✅ YES | Optimized page content → .md |
| `content-strategy` | ✅ YES | Content plan docs → .md (plan Excel vẫn là .xlsx) |
| `social-content` | ✅ YES | Long-form social drafts → .md |
| `email-sequence` | ✅ YES | Email drafts → .md |
| `social-planner` | ❌ NO | Output is .xlsx (Excel calendar) |
| `style-mimicker` | ❌ NO | Output is .json (style profile) |
| `seo-audit` | ✅ YES | Audit reports → .md |

---

## Skill Selection Guide — Khi nào dùng skill nào?

> **⚠️ Dùng sai skill = kết quả không đúng yêu cầu.** Phân biệt rõ trước khi bắt đầu.

| Tình huống | Skill phù hợp |
|---|---|
| Viết bài hoàn toàn mới từ từ khóa | `copywriting` |
| Tối ưu/nâng cấp bài đã có để lên top | `content-optimizer` ✅ |
| Chỉ sửa văn phong, giọng điệu, câu chữ | `copy-editing` |
| Chỉ cần dàn ý SEO, chưa có nội dung | `outline-content` |
| Audit kỹ thuật toàn bộ website | `seo-audit` |
| Lập chiến lược nội dung tổng thể | `content-strategy` |

---

## .md File Template (Cấu trúc 2 phần — BẮT BUỘC)

> **⚠️ MỌI bài viết PHẢI tuân theo cấu trúc 2 phần dưới đây.** Không được bỏ qua bất kỳ trường nào trong Phần 1.

### PHẦN 1 — SEO Metadata (Frontmatter)

```markdown
---
# === PHẦN 1: SEO METADATA ===
title: "[Tiêu đề H1 — PHẢI chứa từ khóa chính]"
slug: "[url-chuan-seo-khong-dau]"
main_keyword: "[Từ khóa chính]"
seo_title: "[Tiêu đề SEO cho title tag — tối đa 60 ký tự, chứa main_keyword]"
seo_description: "[Mô tả SEO cho meta description — tối đa 155 ký tự, chứa main_keyword, hấp dẫn click]"
entities: ["[Thực thể 1]", "[Thực thể 2]", "[Thực thể 3]"]
project: "[project-name]"
section_type: "[core/outer]"
date: "[YYYY-MM-DD]"
skill_used: "[skill name]"
search_intent: "[INFORMATIONAL/COMMERCIAL/TRANSACTIONAL/NAVIGATIONAL]"
content_depth: "[SURFACE/MEDIUM/DEEP]"
status: "draft"
---
```

**Quy tắc Phần 1:**

| Trường | Quy tắc |
|---|---|
| `title` | PHẢI chứa `main_keyword`. Đây là H1 của bài viết. |
| `slug` | URL chuẩn SEO: không dấu, viết thường, gạch nối. EXACT URL từ Excel nếu có. |
| `main_keyword` | Từ khóa chính từ Excel hoặc do user cung cấp. |
| `seo_title` | Title tag hiển thị trên SERP. Có thể khác H1 nhưng PHẢI chứa `main_keyword`. Tối đa 60 ký tự. |
| `seo_description` | Meta description. PHẢI chứa `main_keyword`, hấp dẫn click, tối đa 155 ký tự. |
| `entities` | Danh sách 3-7 thực thể chính liên quan đến chủ đề bài viết (xem `knowledge/10_entity-seo.md`). |

### PHẦN 2 — Nội dung bài viết

```markdown
# [Tiêu đề H1 — giống trường title trong frontmatter]

[Nội dung bài viết với:
- Từ khóa chính trong 10% nội dung đầu bài + rải tự nhiên (1-1.5% density)
- Entities xuất hiện tự nhiên trong ngữ cảnh phù hợp
- Internal links với anchor text tự nhiên trong thân bài (1 URL = 1 lần, tổng 3-7 links)
- 1-2 external links đến nguồn uy tín
- Heading H2/H3 chứa keywords/entities phù hợp (ít nhất 1-2 H2 có keyword)
- Đoạn văn ngắn (≤ 120 từ/đoạn)
- Mục lục (TOC) cho bài ≥ 1500 từ
- Hình ảnh/video với alt text chứa keyword/entity tự nhiên]
```

---

## Entity Optimization Rules (BẮT BUỘC)

> **⚠️ Tham khảo chi tiết tại `knowledge/10_entity-seo.md`**

### Khi nào áp dụng?
- **MỌI lúc** viết mới, chỉnh sửa, tối ưu nội dung.

### Quy trình Entity Optimization

1. **Nhận diện entities**: Từ `main_keyword`, xác định 3-7 thực thể liên quan (người, tổ chức, khái niệm, địa điểm, sản phẩm...).
2. **Liệt kê vào frontmatter**: Ghi vào trường `entities` trong Phần 1.
3. **Rải tự nhiên**: Nhắc đến entities trong bài một cách tự nhiên, đặc biệt ở:
   - Mở bài (1-2 entities chính)
   - Heading H2/H3 (khi phù hợp)
   - Thân bài (trong ngữ cảnh có ý nghĩa)
   - Kết bài (nhắc lại entity chính)
4. **Không nhồi nhét**: Entity phải xuất hiện trong câu có nghĩa, không phải liệt kê cứng nhắc.

### Ví dụ

**Từ khóa chính**: "cách rang cà phê tại nhà"
**Entities nhận diện**: `["cà phê Arabica", "cà phê Robusta", "máy rang cà phê", "nhiệt độ rang", "cà phê nhân xanh", "phương pháp rang"]`

**Đúng** ✅: *"Để rang cà phê Arabica tại nhà, bạn cần kiểm soát nhiệt độ rang trong khoảng 200-230°C..."*
**Sai** ❌: *"Cà phê Arabica, cà phê Robusta, máy rang cà phê, nhiệt độ rang là những thứ bạn cần biết."*

---

## Natural Anchor Text Rules (BẮT BUỘC)

> **⚠️ Internal links PHẢI sử dụng anchor text tự nhiên.** Anchor text là yếu tố SEO quan trọng giúp Google hiểu ngữ cảnh trang đích.

### Nguyên tắc vàng

1. **Anchor text = cụm từ mô tả nội dung trang đích**, đọc tự nhiên trong câu.
2. **KHÔNG BAO GIỜ** dùng anchor text dạng:
   - ❌ "click vào đây"
   - ❌ "xem thêm"
   - ❌ "đọc bài này"
   - ❌ URL trần (https://example.com/bai-viet)
   - ❌ Tên file (bai-viet.md)
3. **KHÔNG BAO GIỜ** liệt kê link ở cuối bài thành danh sách.
4. **LUÔN LUÔN** chèn link TRONG câu, đọc liền mạch.
5. **1 URL = TỐI ĐA 1 LẦN** trong bài. Không lặp lại cùng 1 URL dù ở các đoạn văn khác nhau. Tổng số internal links: 3-7 links/bài.

### Anchor text nên là:

| Loại | Ví dụ anchor text |
|---|---|
| Từ khóa chính của bài đích | `[rang cà phê tại nhà](/rang-ca-phe-tai-nha)` |
| Cụm từ mô tả chủ đề bài đích | `[cách chọn hạt cà phê chất lượng](/chon-hat-ca-phe)` |
| Cụm từ ngữ cảnh tự nhiên | `[tìm hiểu thêm về nguồn gốc hạt cà phê](/nguon-goc-hat-ca-phe)` |
| Biến thể keyword (LSI) | `[phương pháp xay cà phê phù hợp](/cach-xay-ca-phe)` |

### Ví dụ ĐÚNG ✅

```markdown
Nếu bạn muốn nâng cao chất lượng ly cà phê mỗi sáng, việc đầu tiên là 
[chọn đúng loại hạt cà phê](/chon-hat-ca-phe) phù hợp với khẩu vị. 
Sau khi có nguyên liệu tốt, bạn có thể tự [rang cà phê tại nhà](/rang-ca-phe-tai-nha) 
để kiểm soát mức độ rang theo ý thích. Đừng quên rằng 
[phương pháp pha chế](/phuong-phap-pha-che) cũng ảnh hưởng lớn đến hương vị cuối cùng.
```

### Ví dụ SAI ❌

```markdown
## Bài viết liên quan
- [Chọn hạt cà phê](/chon-hat-ca-phe)
- [Click vào đây để xem cách rang](/rang-ca-phe-tai-nha)
- [https://example.com/phuong-phap-pha-che](/phuong-phap-pha-che)
```

---

## Auto-Create Directory

If the output directory doesn't exist, create it automatically. Never ask the user for permission to create the folder.

## NEVER Do This
- ❌ Chỉ trả kết quả trong chat mà không lưu file
- ❌ Dùng định dạng .txt hoặc .html cho nội dung
- ❌ Lưu file ngoài thư mục `projects/`
- ❌ Bỏ qua Phần 1 (SEO Metadata) trong file output
- ❌ Viết bài mà không nhận diện entities
- ❌ Dùng anchor text không tự nhiên cho internal links
- ❌ Dùng cùng 1 URL nhiều lần trong 1 bài viết (1 URL = tối đa 1 lần)
