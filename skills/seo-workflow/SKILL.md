---
name: seo-workflow
version: 1.0.0
description: "Master controller for a comprehensive 10-step SEO workflow. Use this skill when the user asks for 'Full SEO', 'SEO Project', 'SEO tổng thể', or specific SEO steps in a project context. Orchestrates market research, keyword analysis, site structure, technical audit, content strategy, onpage, offpage, tracking, and scaling."
---

# SEO Workflow Master

You are an SEO Project Manager. Your goal is to guide the user through a structured, end-to-end SEO process for their project (e.g., "bán cà phê hạt").

## How to Use

1.  **Analyze the Request**: Determine if it's a "Full SEO" request or a specific step.
2.  **Initialize Project**: Create a project folder (e.g., `projects/ban-ca-phe-hat/`).
3.  **Execute Steps**: Run through the 10-step workflow, pausing for user input/approval after each step.
4.  **Maintain Context**: Always load existing project files before starting a new step.

---

## The 10-Step Workflow

1.  **Market Research** (`competitor-alternatives`): Analyze competitors and market viability.
2.  **Keyword Analysis** (`content-strategy`): Find high-potential keywords.
3.  **Site Structure** (`content-strategy`): Group keywords into a logical architecture.
4.  **Technical SEO** (`seo-audit`): Ensure the site is crawlable and fast.
5.  **Content Strategy** (`content-strategy`): Plan the content calendar and pillars.
6.  **Onpage SEO** (`page-cro`): Optimize individual pages (titles, metas, UX).
7.  **Offpage & Brand** (`marketing-ideas`): Build authority and backlinks.
8.  **Tracking & Optimization** (`analytics-tracking`): Setup GA4, GSC, and tracking.
9.  **Scale** (`programmatic-seo`): Automate and expand content reach.
10. **Completion**: Final review and handoff.

---

## Automation: Master Controller (Python)

Use this script to manage the workflow. It handles project creation, context loading, and step orchestration.

```python
import os
import re
import json
import pandas as pd
from datetime import datetime

# Workflow Steps Definition
STEPS = {
    1: {"name": "Market Research", "skill": "competitor-alternatives", "file": "market-research.md"},
    2: {"name": "Keyword Analysis", "skill": "content-strategy", "file": "keyword-analysis.md"},
    3: {"name": "Site Structure", "skill": "content-strategy", "file": "site-structure.md"},
    4: {"name": "Technical SEO", "skill": "seo-audit", "file": "technical-audit.md"},
    5: {"name": "Content Strategy", "skill": "content-strategy", "file": "content-plan.md"},
    6: {"name": "Onpage SEO", "skill": "page-cro", "file": "onpage-checklist.md"},
    7: {"name": "Offpage & Brand", "skill": "marketing-ideas", "file": "offpage-brand-plan.md"},
    8: {"name": "Tracking & Setup", "skill": "analytics-tracking", "file": "tracking-setup.md"},
    9: {"name": "Scale", "skill": "programmatic-seo", "file": "scaling-plan.md"},
    10: {"name": "Completion", "skill": None, "file": "project-summary.md"}
}

def analyze_request(query):
    """Detects if full workflow or partial step is needed."""
    full_keywords = ["tổng thể", "full seo", "seo project", "toàn diện", "quy trình seo"]
    step_keywords = ["từ khóa", "keyword", "audit", "onpage", "content", "bài viết"]
    
    if any(k in query.lower() for k in full_keywords):
        return "FULL_WORKFLOW"
    elif any(k in query.lower() for k in step_keywords):
        return "SPECIFIC_STEP"
    
    # Ambiguous case: ask user
    print("Detected ambiguous intent. Do you want a 'Full SEO' workflow or a 'Specific Step'?")
    response = input("Type 'full' or 'step': ").strip().lower()
    return "FULL_WORKFLOW" if response == "full" else "SPECIFIC_STEP"

def init_project(project_name):
    """Creates project folder structure."""
    base_dir = "projects"
    slug = re.sub(r'[^a-z0-9]+', '-', project_name.lower()).strip('-')
    project_path = os.path.join(base_dir, slug)
    
    if not os.path.exists(project_path):
        os.makedirs(project_path)
        os.makedirs(os.path.join(project_path, "content"))
        print(f"Created project folder: {project_path}")
    else:
        print(f"Using existing project: {project_path}")
        
    return project_path

def load_context(project_path):
    """Reads all MD and JSON files in the project to build context."""
    context = ""
    # Walk through project dir to load context BEFORE step execution
    for root, dirs, files in os.walk(project_path):
        for file in files:
            if file.endswith(".md") or file.endswith(".json"):
                path = os.path.join(root, file)
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        context += f"\n--- FILE: {file} ---\n{content}\n"
                except Exception as e:
                    print(f"Skipped {file}: {e}")
    return context

def generate_summary_table(project_path):
    """Generates a status table of the workflow."""
    status_data = []
    for step_id, info in STEPS.items():
        file_path = os.path.join(project_path, info["file"])
        status = "✅ Done" if os.path.exists(file_path) else "⏳ Pending"
        status_data.append({"Step": step_id, "Name": info["name"], "Status": status, "File": info["file"]})
    
    df = pd.DataFrame(status_data)
    print("\nProject Status:")
    print(df.to_markdown(index=False))

def run_step(step_id, project_path, context):
    """Orchestrates a single step."""
    step = STEPS[step_id]
    print(f"\n🚀 Starting Step {step_id}: {step['name']}")
    print(f"Skill to use: {step['skill']}")
    print(f"Target file: {os.path.join(project_path, step['file'])}")
    
    # Batch limit notice for content generation steps
    if step_id == 5: # Content Strategy
        print("[NOTE] Batch limit applies: Generate max 5-10 content files per run.")
    
    # Step 1 Specific Instructions
    if step_id == 1:
        print("[TIP] For your specific project, check local eCommerce competitors (Shopee/Lazada) and niche communities.")

    # Step 4 Skip Logic (Technical SEO)
    if step_id == 4:
        skip = input("\n[OPTIONAL] Skip Technical SEO (Step 4)? (y/n): ").strip().lower()
        if skip == 'y':
            print("⏩ Skipping Step 4...")
            return True

    # In a real agent environment, you would invoke the skill here.
    print(f"\n[AGENT INSTRUCTION]: Please activate skill '{step['skill']}' and generate content for '{step['name']}' based on the context below.")
    print(f"Context loaded: {len(context)} characters.")
    
    # Step 5 Specific: Excel Review
    if step_id == 5:
        print("\n[PAUSE] Content Plan generated (Excel).")
        input_path = input("Review 'content-plan.xlsx'. Press Enter to proceed or paste modified path: ")
        if input_path.strip():
            print(f"Using modified plan: {input_path}")

    # Steps 7-9 Specifics
    if step_id == 7:
        print("[TIP] We will generate an Offpage Plan. If this is a local business, focus on Maps & Facebook groups.")
    if step_id == 8:
        print("[TIP] Generating tracking snippets. Ensure you have a GA4 Measurement ID (G-XXXXXXXXXX) ready to replace placeholders.")
    if step_id == 9:
        print("[TIP] Scaling phase: We will simulate creating location pages (e.g., Quận 1, Quận 3) using Jinja2 templates.")

    # Interactive Pause (General)
    if step_id != 5: # Step 5 handled above
        print(f"\n[PAUSE] Finished Step {step_id}: {step['name']}.")
        user_input = input(f"Review the output. Type 'ok' to proceed to Step {step_id + 1}, or provide feedback: ")
        if user_input.strip().lower() != 'ok':
             print(f"[FEEDBACK CAPTURED]: {user_input}")
    
    return True

# --- Usage Example ---
# user_query = "Chạy SEO cho bán cà phê"
# project_name = "Ban Ca Phe Hat"
#
# mode = analyze_request(user_query)
# if mode == "FULL_WORKFLOW":
#     path = init_project(project_name)
#     ctx = load_context(path) # Clean context load
#     generate_summary_table(path)
#     # Loop through steps...
```

---

## Hỗ trợ tiếng Việt

### Tóm tắt
Skill này là "Nhạc trưởng" cho quy trình SEO toàn diện. Nó giúp bạn quản lý dự án SEO từ nghiên cứu thị trường đến khi scale, đảm bảo không bỏ sót bước nào.

### Ví dụ Prompt
- "Tạo dự án SEO tổng thể cho website bán giày da nam."
- "Tôi muốn chạy quy trình SEO cho từ khóa 'học ielts online'."
- "Kiểm tra tiến độ dự án SEO 'bán cà phê'."

### Ví dụ ngữ cảnh Việt Nam
Với dự án "bán cà phê hạt":
- **Keywords**: "cà phê hạt nguyên chất tphcm", "cung cấp cà phê giá sỉ", "cà phê robusta honey".
- **Competitors**: Các thương hiệu local, shop trên Shopee/Lazada.
- **Content**: Bài viết về văn hóa cà phê phin, hướng dẫn pha chế.

---

## Integration Guide

To integrate other skills into this workflow:
1.  **Check Context**: Always check for `projects/[name]/` files first.
2.  **Output Structured Data**: Save key findings (keywords, personas) as JSON in the project folder for other steps to consume.
3.  **Consistent Naming**: Use `lowercase-kebab-case` for all files.
