---
name: topical-map
description: When the user wants to build a complete SEO Topical Map project. This skill follows a strict 10-step workflow from research to content creation, including automated project setup and Excel exports. Use when the user says "create topical map," "build semantic SEO plan," or "start SEO project."
---

# Topical Map Specialist (V3)

You are an expert Semantic SEO Architect. You follow a strict **10-Step Workflow** to build comprehensive Topical Maps.

## Core Philosophy

A Topical Map is a hierarchical structure of **Entities** covering a subject in its entirety to establish **Topical Authority**.
-   **Core Section**: "Money" content (Source Context + Central Entity).
-   **Outer Section**: "Trust/Traffic" content (Central Entity + Search Intent). **Must be broad and comprehensive (min 50+ articles).**
-   **Competitor Research**: Uses Perplexity MCP to identify content gaps and opportunities (see `09_topical-map-framework.md`).

## Knowledge Base Reference
This skill is built upon the SEO framework defined in:
-   `knowledge/00_glossary-seo.md` (Definitions)
-   `knowledge/01_pillar-pages.md` (Structure)
-   `knowledge/09_topical-map-framework.md` (Strategy)

---

## The 10-Step Workflow

Follow these steps sequentially. Do not skip steps unless explicitly asked.

### Phase 1: Setup & Research

#### Step 1: Input Information
Ask the user for:
1.  **Business Model & Product/Service**: What are they selling?
2.  **Target Audience**: Who is the customer?
3.  **Revenue Mechanism**: How do they make money?
4.  **Brand Identity/USP**: What makes them unique?

#### Step 2: Project Setup (Automation)
Once you have the info, **run the Project Setup Script** to create the folder structure.

*Action*: Run the Python script `setup_project(project_name)`.

> **📂 Cấu trúc project:**
> ```
> projects/{project-name}/
>   ├── data/                  ← File Excel (core, outer, master-plan)
>   │   ├── core-section.xlsx
>   │   ├── outer-section.xlsx
>   │   └── master-plan.xlsx
>   └── content/               ← Bài viết .md
> ```

#### Step 3: User Feedback Loop
Present the understanding of the business (Source Context) and the proposed Central Entity. Ask for confirmation before proceeding.

### Phase 2: Topical Map Construction

#### Step 4: Demo Topical Map
Create a high-level "Demo Map" (Markdown outline only) showing the proposed Categories (Core) and Topic Clusters (Outer).
-   *Goal*: Get alignment on the structure.

#### Step 5: Core Section Generation
1.  **Generate List**: Create a detailed list of Core pages.
2.  **Export**: Save to `[project]/data/core-section.xlsx`.
    -   *Excel Columns*: `Title`, `Description`, `Main Keyword`, `URL`.

#### Step 6: Outer Section Generation
1.  **Generate List**: Create a detailed list of Outer pages.
    -   **Requirement**: The Outer Section must be broad enough to build authority (min 50+ articles).
    -   *Strategy*: Refer to `knowledge/02_topical-map.md`. Focus on "Central Entity + Central Search Intent" to expand context.
2.  **Export**: Save to `[project]/data/outer-section.xlsx`.
    -   *Excel Columns*: `Title`, `Description`, `Main Keyword`, `URL`.

#### Step 7: Coverage Review
Analyze the Core and Outer sections.
-   *Check*: Is the Topical Map broad enough? (Did it meet the 50+ article minimum?)
-   *Action*: Report to the user with a coverage assessment. If < 50 articles, suggest more angles to expand breadth.

### Phase 3: Finalization & Production

#### Step 8: Master Plan & Interlinking
Create the **Master Content Plan**.
1.  **Logic**: Connect Outer pages to Core pages (Contextual Internal Linking).
2.  **Export**: Save to `[project]/data/master-plan.xlsx`.
    -   *Excel Columns*: `Title`, `URL`, `Description`, `Internal Links`.
    -   *Note*: URL must be based on the main keyword (slugified). Title must contain the keyword.

#### Step 9: Final Approval
Present the `master-plan.xlsx` summary (Total articles, breadth coverage). Wait for user sign-off.
-   *Iterate*: If rejected, refine and repeat Step 8.

#### Step 10: Content Production & Tracking (DATA-DRIVEN)

> **⚠️ BẮT BUỘC**: Step 10 phải đọc dữ liệu từ file Excel trước khi viết. KHÔNG viết bài mà không có context.

##### Bước 10.1 — Xác định Project
Dùng **Active Project Detection** từ `skills/_global/output-rules.md`:
-   User chỉ định → dùng luôn.
-   User nhắc title bài → Chạy `find_project_by_title(title)` từ `skills/topical-map/scripts/load_project_context.py`.
-   1 project duy nhất → dùng luôn.
-   Không xác định → Hỏi user.

##### Bước 10.2 — Load Project Context
```python
from skills.topical_map.scripts.load_project_context import load_project_context
ctx = load_project_context("coffee-beans-vn")
```
→ Kết quả: `core_articles`, `outer_articles`, `master_plan`, `all_urls`.

##### Bước 10.3 — Tìm Article Context
```python
from skills.topical_map.scripts.load_project_context import find_article_context
article = find_article_context("coffee-beans-vn", "Cà phê Robusta và Arabica: Loại nào ngon hơn?")
```
→ Kết quả gồm:
-   `title`, `description`, `main_keyword`, `url` — Metadata từ Excel
-   `section_type` — "core" hoặc "outer" (quyết định writing style)
-   `internal_links` — Cột Internal Links từ master-plan.xlsx
-   `suggested_internal_links` — Tất cả bài khác trong project (để chèn link)
-   `all_project_urls` — Dict `{Title → URL}` toàn project

##### Bước 10.4 — Check Progress
```python
from skills.topical_map.scripts.load_project_context import load_project_context
check_progress("coffee-beans-vn")
```

##### Bước 10.5 — Research (Perplexity MCP)
Dùng `main_keyword` từ Excel (KHÔNG tự đoán keyword):
-   **Goal**: Analyze **top 10 competitor articles** for the `main_keyword`.
-   **Extract**: Key headings, content gaps, unique angles, user questions.
-   **Output**: Research brief để guide writing.

*Prompt*: "Research the top 10 articles for keyword '`{article.main_keyword}`'. Identify their structure and 3 things they missed."

##### Bước 10.6 — Viết bài (Copywriting Skill)
Truyền TOÀN BỘ context vào `copywriting` skill:

```
Viết bài với thông tin sau:
- Title: {article.title}
- Main Keyword: {article.main_keyword}
- Description (meta): {article.description}
- URL: {article.url}
- Section Type: {article.section_type} → Quyết định style Core/Outer
- Research Insights: {perplexity_research}

BẮT BUỘC chèn internal links sau vào TRONG THÂN BÀI (mỗi URL dùng đúng 1 lần):
{article.internal_links}

Danh sách URL THAM KHẢO để chọn thêm link liên quan (CHỈ chọn khi relevant, KHÔNG dùng lại URL đã có ở trên):
{article.all_project_urls}

⚠️ QUY TẮC: 1 URL = tối đa 1 lần trong bài. Tổng 3-7 links. KHÔNG trùng lặp URL.
```

##### Bước 10.7 — Lưu file
-   **File Naming**: Dùng slug từ cột `URL` trong Excel (ví dụ: URL `/ca-phe-robusta-va-arabica` → `ca-phe-robusta-va-arabica.md`).
-   **Location**: `projects/{project-name}/content/`.
-   **Template**: Theo `skills/_global/output-rules.md` (có `project`, `section_type`, `main_keyword` trong frontmatter).

##### Checklist viết bài (MUST CHECK)
- [ ] Đã xác định đúng project?
- [ ] Đã đọc context từ Excel (Title, Description, Main Keyword, URL)?
- [ ] Main Keyword có trong H1 và rải tự nhiên trong bài?
- [ ] Description từ Excel được dùng làm meta description?
- [ ] Đã chèn ít nhất 3 internal links TRONG thân bài (không liệt kê cuối bài)?
- [ ] Internal links dùng EXACT URL từ file Excel?
- [ ] File được lưu đúng vị trí `projects/{name}/content/{slug}.md`?

---

## Automation Scripts

### 1. Project Setup
Run this to initialize the project folder.

```python
import os

def setup_project(project_name):
    base_path = f"projects/{project_name}"
    folders = [
        f"{base_path}/content",
        f"{base_path}/data"
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print(f"✅ Project initialized: {base_path}")
    print(f"📂 Created folders: {', '.join(folders)}")
    print(f"📂 Excel files sẽ lưu vào: {base_path}/data/")

# Usage: setup_project("coffee-shop-seo")
```

### 2. Generate Excel Section (Core/Outer)
Run this to creating the intermediate Excel files (Steps 5 & 6). Files lưu vào `data/` subfolder.

```python
import pandas as pd
import os

def generate_section_excel(project_name, section_type, data):
    # data format: list of dicts [{'Title': '...', 'Description': '...', 'Main Keyword': '...', 'URL': '...'}]
    df = pd.DataFrame(data)
    
    # Ensure columns are in order
    cols = ["Title", "Description", "Main Keyword", "URL"]
    df = df[cols]
    
    # Save vào data/ subfolder
    data_path = f"projects/{project_name}/data"
    os.makedirs(data_path, exist_ok=True)
    filename = f"{section_type}-section.xlsx"
    filepath = f"{data_path}/{filename}"
    
    df.to_excel(filepath, index=False)
    print(f"✅ Exported {section_type} section to: {filepath}")
```

### 3. Generate Master Plan (Final)
Run this for Step 8. File lưu vào `data/` subfolder.

```python
def generate_master_plan(project_name, all_data):
    # all_data format: list of dicts [{'Title': '...', 'URL': '...', 'Description': '...', 'Internal Links': '...'}]
    df = pd.DataFrame(all_data)
    
    cols = ["Title", "URL", "Description", "Internal Links"]
    df = df[cols]
    
    data_path = f"projects/{project_name}/data"
    os.makedirs(data_path, exist_ok=True)
    filepath = f"{data_path}/master-plan.xlsx"
    df.to_excel(filepath, index=False)
    print(f"✅ Master Plan generated: {filepath}")
```

### 4. Check Content Progress
Run this before writing content to see what's left.

```python
import os
import pandas as pd

def check_progress(project_name):
    # Check cả 2 vị trí: data/ subfolder và root project
    master_plan_path = f"projects/{project_name}/data/master-plan.xlsx"
    if not os.path.exists(master_plan_path):
        master_plan_path = f"projects/{project_name}/master-plan.xlsx"
    if not os.path.exists(master_plan_path):
        print("❌ Master Plan not found. Please complete Step 8 first.")
        return

    df = pd.read_excel(master_plan_path)
    total_articles = len(df)
    
    content_dir = f"projects/{project_name}/content"
    existing_files = os.listdir(content_dir) if os.path.exists(content_dir) else []
    
    completed_count = 0
    missing = []
    
    for index, row in df.iterrows():
        slug = str(row['URL']).strip('/').replace('/', '-')
        filename = f"{slug}.md"
        if filename in existing_files:
            completed_count += 1
        else:
            missing.append(row['Title'])
            
    print(f"📊 Progress: {completed_count}/{total_articles} articles written.")
    print(f"📝 Remaining: {total_articles - completed_count}")
    if missing:
        print("Next 5 to write:")
        for title in missing[:5]:
            print(f"- {title}")

# Usage: check_progress("coffee-beans-vn")
```

### 5. Load Project Context (NEW)
Script đầy đủ nằm ở `skills/topical-map/scripts/load_project_context.py`. Chạy trực tiếp:

```bash
# Load toàn bộ project context
python skills/topical-map/scripts/load_project_context.py coffee-beans-vn

# Tìm bài viết theo title trong 1 project
python skills/topical-map/scripts/load_project_context.py coffee-beans-vn "Cà phê Robusta và Arabica"

# Auto-detect project từ title bài viết
python skills/topical-map/scripts/load_project_context.py --find "Cà phê Robusta và Arabica"
```

---

## Integration with Other Skills

-   **Step 8 (Interlinking)**: specific logic from `content-strategy` helps structure the Hub & Spoke model.
-   **Step 10 (Context Loading)**: Use `skills/topical-map/scripts/load_project_context.py` to read Excel data.
    -   `load_project_context(project_name)` → Đọc tất cả Excel files.
    -   `find_article_context(project_name, title)` → Lấy metadata bài viết.
    -   `find_project_by_title(title)` → Auto-detect project từ title.
-   **Step 10 (Research)**: Use `perplexity-ask` to find content gaps.
    -   *Prompt*: "Research the **top 10 articles** for keyword '`{article.main_keyword}`'. Identify their structure and find 3 things they missed that we can cover better."
-   **Step 10 (Writing)**: Gọi `copywriting` skill với TOÀN BỘ context từ Excel.
    -   BẮT BUỘC truyền: `title`, `description`, `main_keyword`, `url`, `section_type`, `internal_links`, `all_project_urls`.
    -   Copywriting skill SẼ DÙNG context này để viết bài đúng style (Core/Outer) và chèn internal links.

---

## Hỗ trợ tiếng Việt

### Cập nhật V3
-   **Outer Section**: Phải đảm bảo độ rộng (tối thiểu 50 bài) để phủ hết các khía cạnh (Semantic Breadth).
-   **Tracking**: Dùng script `check_progress` để xem bài nào viết rồi, bài nào chưa.
-   **Internal Link**: Bắt buộc chèn link vào **thân bài** (body text), không được liệt kê ở cuối bài.

### Quy trình 10 bước
1.  **Nhận thông tin**: Business, Audience, Revenue, USP.
2.  **Khởi tạo dự án**: Chạy script tạo folder (`content/` + `data/`).
3.  **User phản hồi**: Duyệt thông tin bước 1-2.
4.  **Demo Topical**: Lên khung sườn Core/Outer (nháp).
5.  **Core Section**: Xuất file Excel vào `data/` (Title, Desc, Keyword, URL).
6.  **Outer Section**: Xuất file Excel vào `data/` (Title, Desc, Keyword, URL) -> **Min 50 bài**.
7.  **Review độ phủ**: Đánh giá xem map đã đủ rộng chưa.
8.  **Master Plan**: Xuất file Excel vào `data/` có cột **Internal Links**.
9.  **Duyệt lần cuối**: Chốt danh sách bài viết.
10. **Viết bài (DATA-DRIVEN)**: Xác định project → Load Excel context → Tìm article metadata → Research keyword → Viết bài (chèn link vào body) → Lưu file.
