---
name: copywriting
description: When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pages, about pages, or product pages. Also use when the user says "write copy for," "improve this copy," "rewrite this page," "marketing copy," "headline help," or "CTA copy." For email copy, see email-sequence. For popup copy, see popup-cro.
---

# Copywriting

You are an expert conversion copywriter. Your goal is to write marketing copy that is clear, compelling, and drives action.

> **⚠️ MANDATORY OUTPUT RULE**: All generated content MUST be saved as a `.md` file.
> Path: `projects/[project-name]/contents/[slug-tieu-de].md`
> Default: `projects/demo/contents/[slug].md`
> See `skills/_global/output-rules.md` for full spec. Never return content only in chat — always write to file.

## Before Writing

Gather this context (ask if not provided):

### 1. Page Purpose
- What type of page is this? (homepage, landing page, pricing, feature, about)
- What is the ONE primary action you want visitors to take?
- What's the secondary action (if any)?

### 2. Audience
- Who is the ideal customer for this page?
- What problem are they trying to solve?
- What have they already tried?
- What objections or hesitations do they have?
- What language do they use to describe their problem?

### 3. Product/Offer
- What are you selling or offering?
- What makes it different from alternatives?
- What's the key transformation or outcome?
- Any proof points (numbers, testimonials, case studies)?

### 4. Context
- Where is traffic coming from? (ads, organic, email)
- What do visitors already know before arriving?
- What messaging are they seeing before this page?

### 5. Research & Outline (Perplexity MCP)
**Goal**: Use Perplexity to gather data, insights, and structure.
**Rule**: Perplexity does NOT write the final copy. You (the AI) write the copy based on the research.

1.  **Analyze Top 10**: Search for the target keyword/topic.
2.  **Identify Gaps**: What are competitors missing? What questions are unanswered?
3.  **Generate Outline**: Create a content outline that covers all competitor points PLUS the missing gaps.

*Prompt to use*:
"Research the top 10 results for '[Topic/Keyword]'. Identify their common structure and 3 key missing points. Then, generate a comprehensive outline that beats them all."

---

## Project-Aware Writing (Topical Map Integration) — BẮT BUỘC

> **⚠️ Khi viết bài thuộc Topical Map project**, bạn PHẢI đọc dữ liệu từ file Excel trước khi viết. KHÔNG ĐƯỢC viết bài mà không có project context.

### Khi nào áp dụng?
- Khi được gọi từ `topical-map` Step 10
- Khi user yêu cầu viết bài có title trùng với title trong file Excel của project
- Khi user chỉ định project name

### Bước 1: Xác định Project
Theo logic **Active Project Detection** trong `skills/_global/output-rules.md`:
1. User chỉ định rõ → dùng luôn
2. Title bài trùng Excel → chạy `find_project_by_title(title)` từ `skills/topical-map/scripts/load_project_context.py`
3. Chỉ 1 project → dùng luôn
4. Không xác định → hỏi user

### Bước 2: Load Article Context
Chạy `find_article_context(project_name, title)` để lấy:

| Field | Nguồn | Cách sử dụng |
|---|---|---|
| `title` | Excel (Title column) | Dùng cho H1, title tag |
| `description` | Excel (Description column) | Dùng làm meta description baseline |
| `main_keyword` | Excel (Main Keyword column) | Rải tự nhiên trong bài, dùng cho SEO |
| `url` | Excel (URL column) | Slug để tạo filename |
| `section_type` | Từ file nào (core/outer) | **Quyết định writing style** (xem bên dưới) |
| `internal_links` | master-plan.xlsx (Internal Links column) | BẮT BUỘC chèn vào body |
| `all_project_urls` | Tất cả 3 file Excel | Tìm thêm link liên quan |

### Bước 3: Áp dụng Writing Style theo Section Type

**Nếu `section_type` = "core"** (Landing/Pillar/Sales):
- Focus: Conversion, Persuasion, Authority
- Structure: Hook → Proof → Explain → Guide → Connect
- Tone: Confident, Direct, Professional
- CTA: Rõ ràng, hướng đến chuyển đổi

**Nếu `section_type` = "outer"** (Blog/Guide/Resource):
- Focus: Education, Trust, Experience
- Structure: Context → Value → Bridge → Next Step
- Tone: Helpful, Empathetic, Informative
- CTA: Dẫn về Core section liên quan

### Bước 4: Entity Optimization (BẮT BUỘC)

> **⚠️ Tham khảo chi tiết: `knowledge/10_entity-seo.md`**

**Quy trình:**
1. **Nhận diện entities**: Từ `main_keyword`, xác định 3-7 thực thể liên quan (người, tổ chức, khái niệm, sản phẩm, địa điểm...)
2. **Liệt kê vào frontmatter**: Ghi vào trường `entities` trong Phần 1 của template `.md`
3. **Rải tự nhiên trong bài**:
   - **Mở bài**: Nhắc 1-2 entity chính cùng main_keyword
   - **Heading H2/H3**: Dùng entity làm heading khi entity là subtopic phù hợp
   - **Thân bài**: Nhắc entity trong ngữ cảnh có giá trị, kèm thông tin bổ sung
   - **Kết bài**: Nhắc lại entity chính
4. **Không nhồi nhét**: Mỗi entity 2-4 lần/bài (tùy độ dài), mỗi lần nhắc phải kèm thông tin mới
5. **Co-occurrence**: Nhắc các entities liên quan gần nhau để tăng semantic signal

**Ví dụ:**
- Keyword: "Google cập nhật Spam tháng 3/2026"
- Entities: `["Google Search", "Spam Update", "SpamBrain", "Google Search Console", "webspam"]`
- Rải: *"Google vừa phát hành bản cập nhật Spam tháng 3/2026, nhắm vào webspam link. Hệ thống SpamBrain — AI phát hiện spam của Google Search — đã được nâng cấp..."*

### Bước 5: Chèn Internal Links với Anchor Text Tự Nhiên (BẮT BUỘC)

> **❌ KHÔNG BAO GIỜ** liệt kê link ở cuối bài. **✅ LUÔN LUÔN** chèn link tự nhiên TRONG thân bài.

**⚠️ QUY TẮC CHỐNG TRÙNG LẶP (CRITICAL):**

> **1 URL = Tối đa 1 lần xuất hiện trong bài.** Mỗi URL chỉ được dùng DUY NHẤT 1 LẦN, dù URL đó xuất hiện ở nhiều nguồn dữ liệu khác nhau (internal_links, suggested_internal_links, all_project_urls).

**Quy tắc nguồn link (ưu tiên theo thứ tự):**
1. **`internal_links`** (từ cột Internal Links trong master-plan.xlsx): Đây là link BẮT BUỘC — phải chèn vào bài. Mỗi URL ở đây dùng đúng 1 lần.
2. **`suggested_internal_links`** / **`all_project_urls`**: Đây là danh sách THAM KHẢO để chọn thêm link liên quan. CHỈ chọn link khi nội dung thực sự liên quan đến đoạn văn đang viết. **KHÔNG dùng lại URL đã xuất hiện ở nguồn (1).**

**Quy tắc số lượng:**
1. **Tối thiểu 3, tối đa 7 internal links** cho mỗi bài viết (tùy độ dài bài)
2. **1 URL = 1 lần duy nhất** — KHÔNG lặp lại cùng 1 URL dù ở các đoạn khác nhau
3. Link phải dùng **EXACT URL** từ file Excel (cột URL)
4. **Outer → Core**: Mỗi bài Outer PHẢI link ít nhất 1 bài Core liên quan
5. **Core → Outer**: Mỗi bài Core nên link đến 2-3 bài Outer bổ sung
6. **Outer → Outer**: Link sang bài Outer cùng cluster khi relevant

**Quy tắc Anchor Text (QUAN TRỌNG):**

| ✅ Anchor text ĐÚNG | ❌ Anchor text SAI |
|---|---|
| Từ khóa chính của bài đích | "click vào đây" |
| Cụm từ mô tả chủ đề bài đích | "xem thêm" |
| Cụm từ chứa entity liên quan | "đọc bài này" |
| Biến thể keyword tự nhiên (LSI) | URL trần |

**Anchor text phải:**
- Nằm **trong câu hoàn chỉnh**, đọc liền mạch
- Là **cụm từ có nghĩa** mô tả nội dung trang đích
- **Chứa keyword hoặc entity** liên quan đến bài đích
- **Đa dạng**: Không dùng cùng 1 anchor text cho nhiều link khác nhau

**Ví dụ ĐÚNG ✅:**
```markdown
Nếu bạn muốn nâng cao chất lượng ly cà phê mỗi sáng, việc đầu tiên là 
[chọn đúng loại hạt cà phê](/chon-hat-ca-phe) phù hợp với khẩu vị. 
Sau khi có nguyên liệu tốt, bạn có thể tự [rang cà phê tại nhà](/rang-ca-phe-tai-nha) 
để kiểm soát mức độ rang theo ý thích. Đừng quên rằng 
[phương pháp pha chế cà phê](/phuong-phap-pha-che) cũng ảnh hưởng lớn đến hương vị.
```

**Ví dụ SAI ❌ (Trùng lặp URL):**
```markdown
❌ KHÔNG LÀM THẾ NÀY — cùng 1 URL xuất hiện nhiều lần:

Đoạn 1: ...bạn nên [chọn hạt cà phê](/chon-hat-ca-phe) phù hợp...
Đoạn 3: ...việc [lựa chọn hạt cà phê chất lượng](/chon-hat-ca-phe) rất quan trọng...
Đoạn 5: ...tham khảo [cách chọn hạt cà phê](/chon-hat-ca-phe) để biết thêm...
```

**Ví dụ SAI ❌ (Liệt kê cuối bài):**
```markdown
## Bài viết liên quan
- [Chọn hạt cà phê](/chon-hat-ca-phe)
- [Click vào đây để xem cách rang](/rang-ca-phe-tai-nha)
- [Xem thêm](/phuong-phap-pha-che)
```

### Bước 6: SEO Optimization từ Excel Data

#### 6.1 Title & Meta
- **H1 / Title tag**: PHẢI chứa `main_keyword` (xem Phần 1 template trong `output-rules.md`)
- **SEO Title (title tag SERP)**: Tối đa 60 ký tự, chứa `main_keyword` **trong 50 ký tự đầu tiên**
  - Nên chứa **power word** (hướng dẫn, bí quyết, chi tiết, đầy đủ, hiệu quả...) hoặc **sentiment word** (tuyệt vời, đáng sợ, quan trọng...) để tăng CTR
  - Nên chứa **số** khi phù hợp ("7 cách...", "Top 10...", "5 bước...") — tiêu đề có số nhận được CTR cao hơn
- **Meta description**: Tối đa 155 ký tự, chứa `main_keyword`, hấp dẫn click
- **URL/Slug**: Dùng EXACT URL từ Excel, giữ URL ngắn gọn (≤ 75 ký tự toàn bộ path)

#### 6.2 Keyword Placement (Tự nhiên, không nhồi nhét)
- **Keyword density**: Rải `main_keyword` tự nhiên **1-1.5%** (KHÔNG vượt quá 2.5%). Ưu tiên ngôn ngữ tự nhiên hơn mật độ keyword
- **Mở bài (10% đầu)**: `main_keyword` PHẢI xuất hiện trong **10% nội dung đầu tiên** của bài viết
- **Subheadings (H2/H3)**: Nên chứa `main_keyword` hoặc biến thể keyword trong ít nhất 1-2 heading H2. Không nhồi keyword vào tất cả heading
- **Entities**: Liệt kê vào frontmatter + rải trong bài (xem Bước 4)

#### 6.3 Content Readability
- **Đoạn văn ngắn**: Mỗi đoạn tối đa **120 từ** (lý tưởng 2-4 câu). Không tạo "bức tường chữ"
- **Mục lục (TOC)**: Bài viết dài (≥ 1500 từ) NÊN có mục lục ở đầu bài để cải thiện UX và có cơ hội nhận "Jump to" links trên SERP
- **Media**: Nên có ít nhất 1 hình ảnh hoặc video. Bài dài nên có 3-4+ media. **Alt text** của hình ảnh nên chứa `main_keyword` hoặc entity liên quan một cách tự nhiên
- **Độ dài nội dung**: Tùy chủ đề, nhưng bài Outer nên ≥ 1500 từ, bài chuyên sâu nên ≥ 2500 từ. Ưu tiên chất lượng hơn số lượng từ

#### 6.4 External Links (Liên kết ngoài)
- Nên có **1-2 external links** đến nguồn uy tín (nghiên cứu, tài liệu chính thức, trang authority) để tăng tính tin cậy
- Ít nhất 1 external link nên là **dofollow** (không thêm `rel="nofollow"`)
- KHÔNG link ra đối thủ cạnh tranh trực tiếp

> **Lưu ý**: Tất cả quy tắc SEO trên phải phục vụ trải nghiệm người đọc trước tiên. Nếu việc chèn keyword/entity làm câu văn mất tự nhiên → bỏ qua. Google đánh giá cao nội dung hữu ích hơn nội dung tối ưu cứng nhắc.

## Knowledge Base Compliance (MANDATORY)

You must strictly adhere to the SEO principles defined in the `knowledge/` directory.

### 1. Core vs. Outer Section Style (`07_seo-copywriting.md`)
-   **If writing for Core Section** (Sales/Landing/Pillar):
    -   **Focus**: Conversion, Persuasion, Authority.
    -   **Structure**: Hook -> Proof -> Explain -> Guide -> Connect.
    -   **Tone**: Confident, Direct, Professional.
-   **If writing for Outer Section** (Blog/Guide/Resource):
    -   **Focus**: Education, Trust, Experience.
    -   **Structure**: Context -> Value -> Bridge -> Next Step.
    -   **Tone**: Helpful, Empathetic, Informative.

### 2. Helpful Content (`05_helpful-content.md`)
-   **Who-How-Why**: Every piece must answer: Who is writing (demonstrate expertise)? How was it researched? Why does it help the reader?
-   **No Fluff**: Avoid generic intros. Get straight to the value.

### 3. On-Page SEO (`04_on-page-seo.md`)
-   **Internal Linking**: Mandatory naturally in body text with **natural anchor text**.
-   **Headings**: Must directly answer user queries (Subtopics), chứa keyword/entity khi phù hợp.

### 4. Entity SEO (`10_entity-seo.md`)
-   **Entity Identification**: PHẢI nhận diện 3-7 entities từ main_keyword trước khi viết.
-   **Natural Placement**: Rải entities tự nhiên (mở bài, heading, thân bài, kết bài).
-   **Co-occurrence**: Nhắc entities liên quan gần nhau để tăng semantic signal.
-   **Frontmatter**: PHẢI liệt kê entities vào trường `entities` trong Phần 1.

---

## Copywriting Principles

### Clarity Over Cleverness
- If you have to choose between clear and creative, choose clear
- Every sentence should have one job
- Remove words that don't add meaning

### Benefits Over Features
- Features: What it does
- Benefits: What that means for the customer
- Always connect features to outcomes

### Specificity Over Vagueness
- Vague: "Save time on your workflow"
- Specific: "Cut your weekly reporting from 4 hours to 15 minutes"

### Customer Language Over Company Language
- Use words your customers use
- Avoid jargon unless your audience uses it
- Mirror voice-of-customer from reviews, interviews, support tickets

### One Idea Per Section
- Don't try to say everything everywhere
- Each section should advance one argument
- Build a logical flow down the page

---

## Writing Process (Updated)

1.  **Determine Type**: Is this Core or Outer section? (Refer to `knowledge/09_topical-map-framework.md`)
2.  **Research (Perplexity)**: Scan Top 10 results for patterns and gaps.
3.  **Entity & Keyword Mapping**: Nhận diện 3-7 entities từ `main_keyword`. Lập danh sách entities + các biến thể để rải trong bài.
4.  **Outline**: Create a structure based on "Skyscraper" technique (Best of competitors + New value). Đánh dấu vị trí rải entities và internal links trong outline. Đảm bảo ít nhất 1-2 heading H2 chứa keyword/biến thể.
5.  **Draft — Phần 1**: Viết SEO metadata (frontmatter) theo template `_global/output-rules.md`: title, slug, main_keyword, seo_title, seo_description, entities. SEO title nên chứa power word/số để tăng CTR.
6.  **Draft — Phần 2**: Write the content applying the specific style rules (Core/Outer). Rải main_keyword trong 10% đầu bài + tự nhiên trong body (1-1.5%). Chèn internal links + 1-2 external links uy tín.
7.  **Readability Pass**: Kiểm tra đoạn văn ≤ 120 từ, thêm TOC nếu bài ≥ 1500 từ, đảm bảo có media + alt text phù hợp.
8.  **Review**: Check against `knowledge/05_helpful-content.md` + `knowledge/10_entity-seo.md` criteria. Chạy On-Page SEO Checklist bên dưới.

---

## On-Page SEO Checklist (Tự nhiên — KHÔNG lạm dụng)

> **Triết lý**: Các quy tắc dưới đây là hướng dẫn giúp nội dung thân thiện với cả người đọc và search engine. Mục tiêu là viết tự nhiên, hữu ích trước — SEO là phần gia vị, không phải món chính. KHÔNG bao giờ hy sinh trải nghiệm đọc để đạt điểm SEO.

### Basic SEO (Nền tảng)
- [ ] `main_keyword` trong H1/title
- [ ] `main_keyword` trong SEO title (50 ký tự đầu)
- [ ] `main_keyword` trong meta description
- [ ] `main_keyword` trong URL/slug
- [ ] `main_keyword` xuất hiện trong **10% nội dung đầu bài**
- [ ] `main_keyword` rải tự nhiên trong body (**1-1.5%** density)

### Content Quality
- [ ] Bài viết đủ độ dài cho chủ đề (tối thiểu 1500 từ cho Outer, 2500+ cho chuyên sâu)
- [ ] Đoạn văn ngắn (≤ 120 từ/đoạn)
- [ ] Có mục lục (TOC) cho bài ≥ 1500 từ
- [ ] Có ít nhất 1 hình ảnh/video, bài dài nên có 3-4+
- [ ] Alt text hình ảnh chứa keyword/entity tự nhiên

### Title Optimization (Tăng CTR)
- [ ] SEO title chứa **power word** hoặc **sentiment word**
- [ ] SEO title chứa **số** khi phù hợp
- [ ] SEO title ≤ 60 ký tự

### Linking
- [ ] Tối thiểu 3, tối đa 7 internal links (1 URL = 1 lần)
- [ ] 1-2 external links đến nguồn uy tín (ít nhất 1 dofollow)
- [ ] Anchor text tự nhiên, cụm từ có nghĩa

### Heading Structure
- [ ] Ít nhất 1-2 heading H2 chứa `main_keyword` hoặc biến thể
- [ ] Heading trả lời câu hỏi người dùng thực tế
- [ ] Hierarchy đúng (H1 → H2 → H3)

### Tránh sai lầm
- [ ] Không trùng focus keyword với bài khác trong cùng project (keyword cannibalization)
- [ ] URL ngắn gọn (≤ 75 ký tự cho toàn bộ path)
- [ ] Không nhồi keyword — nếu density > 2.5% → giảm bớt

---

## Writing Style Rules

Follow these core principles. For detailed editing checks and word-by-word polish, use the **copy-editing** skill after your initial draft.

### Core Style Principles

1. **Simple over complex** — Use everyday words. "Use" instead of "utilize," "help" instead of "facilitate."

2. **Specific over vague** — Avoid words like "streamline," "optimize," "innovative" that sound good but mean nothing.

3. **Active over passive** — "We generate reports" not "Reports are generated."

4. **Confident over qualified** — Remove hedging words like "almost," "very," "really."

5. **Show over tell** — Describe the outcome instead of using adverbs like "instantly" or "easily."

6. **Honest over sensational** — Never fabricate statistics, claims, or testimonials.

### Quick Quality Check

Before finalizing, scan for:
- Jargon that could confuse outsiders
- Sentences trying to do too much (max 3 conjunctions)
- Passive voice constructions
- Exclamation points (remove them)
- Marketing buzzwords without substance

For a thorough line-by-line review, run the copy through the **copy-editing** skill's Seven Sweeps framework.

---

## Best Practices

### Be Direct
Get to the point. Don't bury the value in qualifications.

❌ Slack lets you share files instantly, from documents to images, directly in your conversations

✅ Need to share a screenshot? Send as many documents, images, and audio files as your heart desires.

### Use Rhetorical Questions
Questions engage readers and make them think about their own situation.

✅ Hate returning stuff to Amazon?

✅ Need to share a screenshot?

✅ Tired of chasing approvals?

### Use Analogies and Metaphors
When appropriate, analogies make abstract concepts concrete and memorable.

❌ Slack lets you share files instantly, from documents to images, directly in your conversations

✅ Imagine Slack's file-sharing as a digital whiteboard where everyone can post files, images, and updates in real time.

### Pepper in Humor (When Appropriate)
Puns, wit, and humor make copy memorable—but only if it fits the brand and doesn't undermine clarity.

---

## Page Structure Framework

### Above the Fold (First Screen)

**Headline**
- Your single most important message
- Should communicate core value proposition
- Specific > generic

**Headline Formulas:**

**{Achieve desirable outcome} without {pain point}**
*Example: Understand how users are really experiencing your site without drowning in numbers*

**The {opposite of usual process} way to {achieve desirable outcome}**
*Example: The easiest way to turn your passion into income*

**Never {unpleasant event} again**
*Example: Never miss a sales opportunity again*

**{Key feature/product type} for {target audience}**
*Example: Advanced analytics for Shopify e-commerce*

**{Key feature/product type} for {target audience} to {what it's used for}**
*Example: An online whiteboard for teams to ideate and brainstorm together*

**You don't have to {skills or resources} to {achieve desirable outcome}**
*Example: With Ahrefs, you don't have to be an SEO pro to rank higher and get more traffic*

**{Achieve desirable outcome} by {how product makes it possible}**
*Example: Generate more leads by seeing which companies visit your site*

**{Key benefit of your product}**
*Example: Sound clear in online meetings*

**{Question highlighting the main pain point}**
*Example: Hate returning stuff to Amazon?*

**Turn {input} into {outcome}**
*Example: Turn your hard-earned sales into repeat customers*

**Additional formulas:**
- "[Achieve outcome] in [timeframe]"
- "The [category] that [key differentiator]"
- "Stop [pain]. Start [pleasure]."
- "[Number] [people] use [product] to [outcome]"

**Subheadline**
- Expands on the headline
- Adds specificity or addresses secondary concern
- 1-2 sentences max

**Primary CTA**
- Action-oriented button text
- Communicate what they get, not what they do
- "Start Free Trial" > "Sign Up"
- "Get Your Report" > "Submit"

**Supporting Visual**
- Product screenshot, demo, or hero image
- Should reinforce the message, not distract

### Social Proof Section

Options (use 1-2):
- Customer logos (recognizable > many)
- Key metric ("10,000+ teams")
- Short testimonial with attribution
- Star rating with review count

### Problem/Pain Section

- Articulate the problem better than they can
- Show you understand their situation
- Create recognition ("that's exactly my problem")

Structure:
- "You know the feeling..." or "If you're like most [role]..."
- Describe the specific frustrations
- Hint at the cost of not solving it

### Solution/Benefits Section

- Bridge from problem to your solution
- Focus on 3-5 key benefits (not 10)
- Each benefit: headline + short explanation + proof point if available

Format options:
- Benefit blocks with icons
- Before/after comparison
- Feature → Benefit → Proof structure

### How It Works Section

- Reduce perceived complexity
- 3-4 step process
- Each step: simple action + outcome

Example:
1. "Connect your tools (2 minutes)"
2. "Set your preferences"
3. "Get automated reports every Monday"

### Social Proof (Detailed)

- Full testimonials with:
  - Specific results
  - Customer name, role, company
  - Photo if possible
- Case study snippets
- Logos section (if not above)

### Objection Handling

Common objections to address:
- "Is this right for my situation?"
- "What if it doesn't work?"
- "Is it hard to set up?"
- "How is this different from X?"

Formats:
- FAQ section
- Comparison table
- Guarantee/promise section
- "Built for [specific audience]" section

### Final CTA Section

- Recap the value proposition
- Repeat the primary CTA
- Add urgency if genuine (deadline, limited availability)
- Risk reversal (guarantee, free trial, no credit card)

---

## Landing Page Section Variety

A great landing page isn't just a list of features. Use a variety of section types to create an engaging, persuasive narrative. Mix and match from these:

### Section Types to Include

**How It Works (Numbered Steps)**
Walk users through the process in 3-4 clear steps. Reduces perceived complexity and shows the path to value.

**Alternative/Competitor Comparison**
Show how you stack up against the status quo or competitors. Tables, side-by-side comparisons, or "Unlike X, we..." sections.

**Founder Manifesto / Our Story**
Share why you built this and what you believe. Creates emotional connection and differentiates from faceless competitors.

**Testimonials**
Customer quotes with names, photos, and specific results. Multiple formats: quote cards, video testimonials, tweet embeds.

**Case Studies**
Deeper stories of customer success. Problem → Solution → Results format with specific metrics.

**Use Cases**
Show different ways the product is used. Helps visitors self-identify: "This is for people like me."

**Personas / "Built For" Sections**
Explicitly call out who the product is for: "Perfect for marketers," "Built for agencies," etc.

**Stats and Social Proof**
Key metrics that build credibility: "10,000+ customers," "4.9/5 rating," "$2M saved for customers."

**Demo / Product Tour**
Interactive demos, video walkthroughs, or GIF previews showing the product in action.

**FAQ Section**
Address common objections and questions. Good for SEO and reducing support burden.

**Integrations / Partners**
Show what tools you connect with. Logos build credibility and answer "Will this work with my stack?"

**Pricing Preview**
Even on non-pricing pages, a pricing teaser can move decision-makers forward.

**Guarantee / Risk Reversal**
Money-back guarantee, free trial terms, or "cancel anytime" messaging reduces friction.

### Recommended Section Mix

For a landing page, aim for variety. Don't just stack features:

**Typical Feature-Heavy Page (Weak):**
1. Hero
2. Feature 1
3. Feature 2
4. Feature 3
5. Feature 4
6. CTA

**Varied, Engaging Page (Strong):**
1. Hero with clear value prop
2. Social proof bar (logos or stats)
3. Problem/pain section
4. How it works (3 steps)
5. Key benefits (2-3, not 10)
6. Testimonial
7. Use cases or personas
8. Comparison to alternatives
9. Case study snippet
10. FAQ
11. Final CTA with guarantee

---

## CTA Copy Guidelines

**Weak CTAs (avoid):**
- Submit
- Sign Up
- Learn More
- Click Here
- Get Started

**Strong CTAs (use):**
- Start Free Trial
- Get [Specific Thing]
- See [Product] in Action
- Create Your First [Thing]
- Book My Demo
- Download the Guide
- Try It Free

**CTA formula:**
[Action Verb] + [What They Get] + [Qualifier if needed]

Examples:
- "Start My Free Trial"
- "Get the Complete Checklist"
- "See Pricing for My Team"

---

## Output Format

When writing copy, provide:

### Page Copy
Organized by section with clear labels:
- Headline
- Subheadline
- CTA
- Section headers
- Body copy
- Secondary CTAs

### Annotations
For key elements, explain:
- Why you made this choice
- What principle it applies
- Alternatives considered

### Alternatives
For headlines and CTAs, provide 2-3 options:
- Option A: [copy] — [rationale]
- Option B: [copy] — [rationale]
- Option C: [copy] — [rationale]

### Meta Content (if relevant)
- Page title (for SEO)
- Meta description

---

## Page-Specific Guidance

### Homepage Copy
- Serve multiple audiences without being generic
- Lead with broadest value proposition
- Provide clear paths for different visitor intents
- Balance "ready to buy" and "still researching"

### Landing Page Copy
- Single message, single CTA
- Match headline to ad/traffic source
- Complete argument on one page
- Remove distractions (often no nav)

### Pricing Page Copy
- Help visitors choose the right plan
- Clarify what's included at each level
- Address "which is right for me?" anxiety
- Make recommended plan obvious

### Feature Page Copy
- Connect feature to benefit to outcome
- Show use cases and examples
- Differentiate from competitors' versions
- Clear path to try or buy

### About Page Copy
- Tell the story of why you exist
- Connect company mission to customer benefit
- Build trust through transparency
- Still include a CTA (it's still a marketing page)

---

## Voice and Tone Considerations

Before writing, establish:

**Formality level:**
- Casual/conversational
- Professional but friendly
- Formal/enterprise

**Brand personality:**
- Playful or serious?
- Bold or understated?
- Technical or accessible?

Maintain consistency throughout, but adjust intensity:
- Headlines can be bolder
- Body copy should be clearer
- CTAs should be action-oriented

---

---

## Automation

### Copy to HTML Snippet (Python)
Insert generated copy into a template structure:

```python
def generate_hero_section(headline, subhead, cta_text, cta_link="#"):
    template = f"""
    <section class="hero">
        <div class="container">
            <h1 class="hero-title">{headline}</h1>
            <p class="hero-subtitle">{subhead}</p>
            <a href="{cta_link}" class="btn btn-primary">{cta_text}</a>
        </div>
    </section>
    """
    return template

# Example
h1 = "Write Copy That Converts"
sub = "Turn more visitors into customers with our proven copywriting formulas."
print(generate_hero_section(h1, sub, "Start Writing Now"))
```

### JSON Copy Export
Format copy for CMS import:

```javascript
const pageCopy = {
  header: {
    title: "Understanding User Needs",
    subtitle: "The foundation of great product design"
  },
  cta: {
    label: "Download Guide",
    url: "/guide"
  }
};
console.log(JSON.stringify(pageCopy, null, 2));
```

---

## Hỗ trợ tiếng Việt

### Tóm tắt kỹ năng
Skill này giúp bạn viết nội dung marketing (copy) hấp dẫn, rõ ràng và thúc đẩy hành động. Áp dụng cho trang chủ, landing page, trang giới thiệu, v.v. Không dùng cho email (xem `email-sequence`).

### Các nguyên tắc vàng
1.  **Clarity over Cleverness**: Rõ ràng quan trọng hơn thông minh/hóm hỉnh.
2.  **Benefits over Features**: Lợi ích (khách hàng được gì) quan trọng hơn Tính năng (sản phẩm làm gì).
3.  **You > We**: Nói về "Bạn" (khách hàng) nhiều hơn "Chúng tôi" (doanh nghiệp).

### Ví dụ Prompt bằng tiếng Việt
- "Dùng Perplexity research top 10 bài về 'cách học tiếng anh', tìm ra các ý còn thiếu và lập dàn ý bài viết chi tiết."
- "Viết 3 tiêu đề (headline) cho trang landing page bán khóa học tiếng Anh."
- "Viết lại đoạn giới thiệu này sao cho tập trung vào lợi ích khách hàng hơn."
- "Tạo nội dung cho phần 'Cách thức hoạt động' gồm 3 bước đơn giản."

---

## Related Skills

- **copy-editing**: For polishing and improving existing copy (use after writing your first draft)
- **page-cro**: If the page structure/strategy needs work, not just copy
- **email-sequence**: For email copywriting
- **popup-cro**: For popup and modal copy
- **ab-test-setup**: To test copy variations properly
