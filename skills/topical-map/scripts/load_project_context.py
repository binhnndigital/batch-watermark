"""
Load Project Context — Đọc dữ liệu từ file Excel của Topical Map project.

Sử dụng:
    - load_project_context(project_name)       → Đọc tất cả Excel files trong project
    - find_article_context(project_name, title) → Tìm bài viết theo title, trả về metadata + internal links
    - find_project_by_title(title)              → Tìm project chứa bài viết có title matching
"""

import os
import glob
import pandas as pd
from difflib import SequenceMatcher

# ==============================================================================
# CONFIG
# ==============================================================================

PROJECTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "..", "projects")

EXCEL_FILES = {
    "core": "core-section.xlsx",
    "outer": "outer-section.xlsx",
    "master": "master-plan.xlsx",
}

# Cột bắt buộc trong mỗi loại file
SECTION_COLUMNS = ["Title", "Description", "Main Keyword", "URL"]
MASTER_COLUMNS = ["Title", "URL", "Description", "Internal Links"]


# ==============================================================================
# HELPERS
# ==============================================================================

def _find_excel(project_path, filename):
    """Tìm file Excel ở cả root project và subfolder data/."""
    candidates = [
        os.path.join(project_path, filename),
        os.path.join(project_path, "data", filename),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def _read_excel_safe(filepath):
    """Đọc Excel file, trả về DataFrame hoặc None nếu lỗi."""
    if filepath is None:
        return None
    try:
        df = pd.read_excel(filepath)
        # Chuẩn hóa tên cột: strip whitespace
        df.columns = [col.strip() for col in df.columns]
        return df
    except Exception as e:
        print(f"⚠️ Không đọc được {filepath}: {e}")
        return None


def _fuzzy_match(query, candidate, threshold=0.6):
    """So sánh 2 chuỗi, trả về True nếu similarity >= threshold."""
    query_lower = str(query).lower().strip()
    candidate_lower = str(candidate).lower().strip()
    
    # Exact match
    if query_lower == candidate_lower:
        return True
    
    # Contains match
    if query_lower in candidate_lower or candidate_lower in query_lower:
        return True
    
    # Fuzzy match
    ratio = SequenceMatcher(None, query_lower, candidate_lower).ratio()
    return ratio >= threshold


def _list_projects():
    """Liệt kê tất cả project folders (loại trừ demo)."""
    projects_path = os.path.abspath(PROJECTS_DIR)
    if not os.path.exists(projects_path):
        return []
    
    projects = []
    for name in os.listdir(projects_path):
        full_path = os.path.join(projects_path, name)
        if os.path.isdir(full_path) and name != "demo":
            projects.append(name)
    return projects


# ==============================================================================
# MAIN FUNCTIONS
# ==============================================================================

def load_project_context(project_name):
    """
    Đọc tất cả file Excel trong project và trả về structured context.
    
    Returns:
        dict: {
            "project_name": str,
            "project_path": str,
            "core_articles": list[dict],       # Từ core-section.xlsx
            "outer_articles": list[dict],       # Từ outer-section.xlsx
            "master_plan": list[dict],          # Từ master-plan.xlsx
            "all_urls": dict[str, str],         # {Title → URL} từ tất cả files
            "all_articles_count": int,
            "files_found": list[str],           # Các file Excel đã tìm thấy
        }
    """
    project_path = os.path.abspath(os.path.join(PROJECTS_DIR, project_name))
    
    if not os.path.exists(project_path):
        print(f"❌ Project không tồn tại: {project_path}")
        return None

    context = {
        "project_name": project_name,
        "project_path": project_path,
        "core_articles": [],
        "outer_articles": [],
        "master_plan": [],
        "all_urls": {},
        "all_articles_count": 0,
        "files_found": [],
    }

    # --- Đọc Core Section ---
    core_path = _find_excel(project_path, EXCEL_FILES["core"])
    core_df = _read_excel_safe(core_path)
    if core_df is not None:
        context["files_found"].append(core_path)
        for _, row in core_df.iterrows():
            article = {col: str(row.get(col, "")).strip() for col in SECTION_COLUMNS if col in core_df.columns}
            article["section_type"] = "core"
            context["core_articles"].append(article)
            if "Title" in article and "URL" in article:
                context["all_urls"][article["Title"]] = article["URL"]

    # --- Đọc Outer Section ---
    outer_path = _find_excel(project_path, EXCEL_FILES["outer"])
    outer_df = _read_excel_safe(outer_path)
    if outer_df is not None:
        context["files_found"].append(outer_path)
        for _, row in outer_df.iterrows():
            article = {col: str(row.get(col, "")).strip() for col in SECTION_COLUMNS if col in outer_df.columns}
            article["section_type"] = "outer"
            context["outer_articles"].append(article)
            if "Title" in article and "URL" in article:
                context["all_urls"][article["Title"]] = article["URL"]

    # --- Đọc Master Plan ---
    master_path = _find_excel(project_path, EXCEL_FILES["master"])
    master_df = _read_excel_safe(master_path)
    if master_df is not None:
        context["files_found"].append(master_path)
        for _, row in master_df.iterrows():
            article = {col: str(row.get(col, "")).strip() for col in MASTER_COLUMNS if col in master_df.columns}
            context["master_plan"].append(article)
            if "Title" in article and "URL" in article:
                context["all_urls"][article["Title"]] = article["URL"]

    context["all_articles_count"] = len(context["all_urls"])

    print(f"✅ Loaded project: {project_name}")
    print(f"   📄 Core articles: {len(context['core_articles'])}")
    print(f"   📄 Outer articles: {len(context['outer_articles'])}")
    print(f"   📄 Master plan entries: {len(context['master_plan'])}")
    print(f"   🔗 Total unique URLs: {context['all_articles_count']}")
    print(f"   📂 Files found: {context['files_found']}")

    return context


def find_article_context(project_name, article_title):
    """
    Tìm bài viết theo title trong project, trả về metadata đầy đủ.
    
    Returns:
        dict: {
            "found": bool,
            "title": str,
            "description": str,
            "main_keyword": str,
            "url": str,
            "section_type": "core" | "outer",
            "internal_links": str,                    # Từ cột Internal Links trong master-plan
            "suggested_internal_links": list[dict],   # [{title, url}] — bài liên quan để chèn link
            "all_project_urls": dict[str, str],       # Tất cả {Title → URL} trong project
        }
    """
    ctx = load_project_context(project_name)
    if ctx is None:
        return {"found": False, "error": f"Project '{project_name}' không tồn tại."}

    result = {
        "found": False,
        "title": article_title,
        "description": "",
        "main_keyword": "",
        "url": "",
        "section_type": "",
        "internal_links": "",
        "suggested_internal_links": [],
        "all_project_urls": ctx["all_urls"],
    }

    # --- Tìm trong Core + Outer ---
    all_articles = ctx["core_articles"] + ctx["outer_articles"]
    matched_article = None
    best_score = 0

    for article in all_articles:
        title = article.get("Title", "")
        if not title:
            continue
        
        query_lower = article_title.lower().strip()
        title_lower = title.lower().strip()
        
        # Exact match → best
        if query_lower == title_lower:
            matched_article = article
            best_score = 1.0
            break
        
        # Contains match
        if query_lower in title_lower or title_lower in query_lower:
            score = 0.9
            if score > best_score:
                matched_article = article
                best_score = score
        
        # Fuzzy match
        ratio = SequenceMatcher(None, query_lower, title_lower).ratio()
        if ratio > best_score and ratio >= 0.6:
            matched_article = article
            best_score = ratio

    if matched_article:
        result["found"] = True
        result["title"] = matched_article.get("Title", article_title)
        result["description"] = matched_article.get("Description", "")
        result["main_keyword"] = matched_article.get("Main Keyword", "")
        result["url"] = matched_article.get("URL", "")
        result["section_type"] = matched_article.get("section_type", "")

    # --- Tìm Internal Links từ Master Plan ---
    for entry in ctx["master_plan"]:
        entry_title = entry.get("Title", "")
        if _fuzzy_match(article_title, entry_title, threshold=0.6):
            result["internal_links"] = entry.get("Internal Links", "")
            break

    # --- Tạo danh sách suggested internal links ---
    # Logic: Lấy các bài cùng project nhưng KHÁC bài đang viết
    current_url = result["url"]
    for title, url in ctx["all_urls"].items():
        if url != current_url and url:
            result["suggested_internal_links"].append({
                "title": title,
                "url": url,
            })

    # --- In kết quả ---
    if result["found"]:
        print(f"\n✅ Tìm thấy bài viết: '{result['title']}'")
        print(f"   📝 Description: {result['description'][:80]}...")
        print(f"   🔑 Main Keyword: {result['main_keyword']}")
        print(f"   🔗 URL: {result['url']}")
        print(f"   📂 Section: {result['section_type']}")
        print(f"   🔗 Internal Links (master-plan): {result['internal_links'][:80]}...")
        print(f"   📊 Available links for interlinking: {len(result['suggested_internal_links'])}")
    else:
        print(f"\n⚠️ Không tìm thấy bài '{article_title}' trong project '{project_name}'.")
        print(f"   Đã scan {len(all_articles)} bài (Core: {len(ctx['core_articles'])}, Outer: {len(ctx['outer_articles'])})")

    return result


def find_project_by_title(article_title):
    """
    Scan tất cả projects để tìm project chứa bài viết có title matching.
    
    Returns:
        dict: {
            "found": bool,
            "project_name": str | None,
            "matched_title": str | None,
            "all_projects": list[str],
        }
    """
    projects = _list_projects()
    
    if not projects:
        print("❌ Không tìm thấy project nào.")
        return {"found": False, "project_name": None, "matched_title": None, "all_projects": []}

    best_match = None
    best_score = 0
    best_project = None

    for project_name in projects:
        ctx = load_project_context(project_name)
        if ctx is None:
            continue
        
        all_articles = ctx["core_articles"] + ctx["outer_articles"]
        for article in all_articles:
            title = article.get("Title", "")
            if not title:
                continue
            
            query_lower = article_title.lower().strip()
            title_lower = title.lower().strip()
            
            # Exact
            if query_lower == title_lower:
                print(f"✅ Tìm thấy trong project '{project_name}': '{title}'")
                return {
                    "found": True,
                    "project_name": project_name,
                    "matched_title": title,
                    "all_projects": projects,
                }
            
            # Contains
            if query_lower in title_lower or title_lower in query_lower:
                score = 0.9
            else:
                score = SequenceMatcher(None, query_lower, title_lower).ratio()
            
            if score > best_score and score >= 0.6:
                best_score = score
                best_match = title
                best_project = project_name

    if best_project:
        print(f"✅ Tìm thấy (fuzzy {best_score:.0%}) trong project '{best_project}': '{best_match}'")
        return {
            "found": True,
            "project_name": best_project,
            "matched_title": best_match,
            "all_projects": projects,
        }

    print(f"⚠️ Không tìm thấy bài '{article_title}' trong bất kỳ project nào.")
    print(f"   Các project đã scan: {projects}")
    return {"found": False, "project_name": None, "matched_title": None, "all_projects": projects}


# ==============================================================================
# CLI — Chạy trực tiếp để test
# ==============================================================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python load_project_context.py <project_name>")
        print("  python load_project_context.py <project_name> <article_title>")
        print("  python load_project_context.py --find <article_title>")
        sys.exit(1)
    
    if sys.argv[1] == "--find":
        title = " ".join(sys.argv[2:])
        find_project_by_title(title)
    elif len(sys.argv) >= 3:
        project = sys.argv[1]
        title = " ".join(sys.argv[2:])
        find_article_context(project, title)
    else:
        project = sys.argv[1]
        load_project_context(project)
