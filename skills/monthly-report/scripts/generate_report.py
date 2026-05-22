#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================
  generate_report.py — Skill: monthly-report
  Xuất báo cáo Marketing tháng ra file .pptx
  Yêu cầu: pip install python-pptx pandas openpyxl
=============================================================
"""

import os
import re
import glob
import argparse
from datetime import datetime
from pathlib import Path

try:
    import pandas as pd
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.util import Inches, Pt
except ImportError:
    print("❌ Thiếu thư viện. Chạy lệnh sau để cài:")
    print("   pip install python-pptx pandas openpyxl")
    exit(1)

# ─── MÀU SAC THEME ────────────────────────────────────────────
NAVY      = RGBColor(0x1B, 0x3A, 0x6B)   # Xanh navy chủ đạo
YELLOW    = RGBColor(0xF5, 0xC5, 0x18)   # Vàng nhấn
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
DARK_GRAY = RGBColor(0x2D, 0x2D, 0x2D)
LIGHT_BG  = RGBColor(0xEB, 0xF0, 0xFA)   # Nền row xen kẽ
MID_GRAY  = RGBColor(0x70, 0x70, 0x70)
GREEN_OK  = RGBColor(0x1D, 0x8A, 0x4C)
RED_FAIL  = RGBColor(0xCC, 0x2B, 0x2B)
ORANGE    = RGBColor(0xE0, 0x7B, 0x00)

# ─── KÍCH THƯỚC SLIDE (16:9) ──────────────────────────────────
SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)


# ══════════════════════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════════════════════

def add_text_box(slide, text, left, top, width, height,
                 font_size=14, bold=False, color=DARK_GRAY,
                 align=PP_ALIGN.LEFT, italic=False, wrap=True):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf    = txBox.text_frame
    tf.word_wrap = wrap
    p  = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size  = Pt(font_size)
    run.font.bold  = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox


def add_rect(slide, left, top, width, height, fill_color, line_color=None):
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
    else:
        shape.line.fill.background()
    return shape


def section_title(slide, title_text):
    """Dải tiêu đề section màu navy nằm ngang trên cùng."""
    bar = add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(1.2), NAVY)
    add_text_box(slide, title_text,
                 Inches(0.5), Inches(0.2), Inches(12), Inches(0.8),
                 font_size=24, bold=True, color=WHITE, align=PP_ALIGN.LEFT)


def add_table_to_slide(slide, headers, rows, left, top, width, height):
    """Thêm bảng có header navy, row xen kẽ màu."""
    col_count = len(headers)
    row_count  = len(rows) + 1  # +1 cho header
    tbl = slide.shapes.add_table(row_count, col_count, left, top, width, height).table

    # Header
    for ci, h in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        para = cell.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.CENTER
        run = para.runs[0] if para.runs else para.add_run()
        run.font.bold  = True
        run.font.color.rgb = WHITE
        run.font.size  = Pt(11)

    # Data rows
    for ri, row in enumerate(rows):
        bg = LIGHT_BG if ri % 2 == 0 else WHITE
        for ci, val in enumerate(row):
            cell = tbl.cell(ri + 1, ci)
            cell.text = str(val) if val is not None else ""
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            para = cell.text_frame.paragraphs[0]
            run = para.runs[0] if para.runs else para.add_run()
            run.font.size = Pt(10)
            run.font.color.rgb = DARK_GRAY
    return tbl


def bullet_list(slide, items, left, top, width, height,
                font_size=13, color=DARK_GRAY, prefix="•  "):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf    = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = prefix + str(item)
        run.font.size  = Pt(font_size)
        run.font.color.rgb = color


# ══════════════════════════════════════════════════════════════
#  ĐỌC DỮ LIỆU TỪ FILE MARKDOWN ĐÃ ĐIỀN
# ══════════════════════════════════════════════════════════════

def parse_input_md(filepath):
    """Đọc input-template.md đã điền, trả về dict theo section."""
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    data = {}

    # Thông tin cơ bản
    def extract(pattern, text, default=""):
        m = re.search(pattern, text)
        return m.group(1).strip() if m else default

    data["thang"]    = extract(r"\*\*Tháng báo cáo\*\*:\s*(.+)", content)
    data["phong"]    = extract(r"\*\*Phòng ban\*\*:\s*(.+)", content)
    data["nguoi_lap"]= extract(r"\*\*Người lập báo cáo\*\*:\s*(.+)", content)
    data["ngay_lap"] = extract(r"\*\*Ngày lập\*\*:\s*(.+)", content)
    data["nguoi_pd"] = extract(r"\*\*Người phê duyệt\*\*.*?:\s*(.+)", content)

    # --- Parse bảng Markdown → list of rows (line-by-line, an toàn hơn regex) ---
    def parse_md_table(section_name, text):
        """Tìm section có tên chứa section_name, đọc bảng Markdown bên trong."""
        lines = text.splitlines()
        in_section = False
        table_lines = []
        key_lower = section_name.lower()
        for line in lines:
            # Bắt đầu section khi tìm thấy heading có chứa section_name
            if line.startswith("#") and key_lower in line.lower():
                in_section = True
                table_lines = []
                continue
            if in_section:
                # Kết thúc section khi gặp heading mới cùng cấp hoặc cao hơn
                if line.startswith("## ") or line.startswith("# "):
                    break
                if line.strip().startswith("|"):
                    table_lines.append(line.strip())
        if len(table_lines) < 3:
            return {}
        headers = [h.strip() for h in table_lines[0].split("|") if h.strip()]
        rows = []
        for line in table_lines[2:]:  # bỏ separator
            cells = [c.strip() for c in line.split("|")]
            # Loại bỏ ô đầu/cuối rỗng do split |
            cells = [c for c in cells if c != ""]
            # Bỏ hàng separator hoặc toàn trống
            if not cells or all(set(c) <= set("-: ") for c in cells):
                continue
            # Chuẩn hóa độ dài theo số cột header
            while len(cells) < len(headers):
                cells.append("")
            rows.append(cells[:len(headers)])
        return {"headers": headers, "rows": rows} if rows else {}

    # --- Parse bullet list ---
    def parse_bullets(heading, text):
        """Tìm heading có chứa từ khoá, lấy các dòng bullet đặng sau."""
        lines = text.splitlines()
        collecting = False
        result = []
        key_lower = heading.lower()
        for line in lines:
            if line.startswith("#") and key_lower in line.lower():
                collecting = True
                result = []
                continue
            if collecting:
                if line.startswith("## ") or line.startswith("# "):
                    break
                stripped = line.strip()
                if stripped.startswith(("- ", "* ")) and len(stripped) > 2:
                    item = stripped[2:].strip()
                    if item and item not in ("-", "*"):
                        result.append(item)
        return result

    data["kpi_table"]       = parse_md_table("KPI TỔNG QUAN", content)
    data["campaign_table"]  = parse_md_table("CHIẾN DỊCH ĐÃ TRIỂN KHAI", content)
    data["content_table"]   = parse_md_table("NỘI DUNG ĐÃ SẢN XUẤT", content)
    data["budget_table"]    = parse_md_table("NGÂN SÁCH", content)
    data["next_plan_table"] = parse_md_table("Chiến dịch sắp triển khai", content)

    data["diem_manh"]  = parse_bullets("Điểm mạnh tháng này", content)
    data["diem_yeu"]   = parse_bullets("Điểm cần cải thiện", content)
    data["bai_hoc"]    = parse_bullets("BÀI HỌC RÚT RA", content)
    data["uu_tien"]    = parse_bullets("Ưu tiên hàng đầu", content)
    data["can_ho_tro"] = parse_bullets("Cần hỗ trợ", content)

    # SEO / Organic section — dùng line-by-line thay vì lazy regex để tránh backtracking
    def channel_lines(channel, text):
        lines = text.splitlines()
        collecting = False
        result = []
        heading_pat = re.compile(rf"^###\s+{re.escape(channel)}\s*$", re.IGNORECASE)
        for line in lines:
            if heading_pat.match(line):
                collecting = True
                continue
            if collecting:
                # Dừng khi gặp heading ### khác hoặc ## section mới
                if line.startswith("###") or line.startswith("## "):
                    break
                stripped = line.strip().lstrip("- *").strip()
                if stripped:
                    result.append(stripped)
        return result

    data["seo_lines"]      = channel_lines("SEO / Organic", content)
    data["fb_lines"]       = channel_lines("Facebook / Instagram", content)
    data["gg_lines"]       = channel_lines("Google Ads", content)
    data["email_lines"]    = channel_lines("Email Marketing", content)

    # Ghi chú chiến dịch
    m = re.search(r"\*\*Ghi chú thêm.*?\*\*.*?:\n+> (.+)", content)
    data["campaign_note"] = m.group(1).strip() if m else ""

    # Kế hoạch ưu tiên
    m = re.search(r"\*\*Ưu tiên hàng đầu:\*\*\n((?:[-\*]\s*.+\n?)+)", content)
    data["uu_tien_text"] = m.group(1).strip() if m else ""

    return data


def scan_data_folder(data_dir):
    """Quét thư mục data, phân loại file."""
    result = {"csv": [], "excel": [], "images": [], "notes": []}
    if not os.path.isdir(data_dir):
        return result
    for f in os.listdir(data_dir):
        fp = os.path.join(data_dir, f)
        ext = Path(f).suffix.lower()
        if ext == ".csv":             result["csv"].append(fp)
        elif ext in (".xlsx",".xls"): result["excel"].append(fp)
        elif ext in (".png",".jpg",".jpeg"): result["images"].append(fp)
        elif ext in (".md",".txt"):   result["notes"].append(fp)
    return result


# ══════════════════════════════════════════════════════════════
#  XÂY DỰNG TỪNG SLIDE
# ══════════════════════════════════════════════════════════════

def make_cover_slide(prs, data):
    """Slide 1 — Trang bìa."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank

    # Nền navy toàn trang
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, NAVY)

    # Dải vàng trang trí bên trái
    add_rect(slide, 0, 0, Inches(0.4), SLIDE_H, YELLOW)

    # Tiêu đề chính
    add_text_box(slide, "BÁO CÁO CÔNG VIỆC THÁNG",
                 Inches(0.8), Inches(1.5), Inches(11), Inches(1.2),
                 font_size=36, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

    # Tháng nổi bật
    thang = data.get("thang", "Tháng __/____")
    add_text_box(slide, thang.upper(),
                 Inches(0.8), Inches(2.7), Inches(11), Inches(1.2),
                 font_size=48, bold=True, color=YELLOW, align=PP_ALIGN.LEFT)

    # Thông tin phụ
    info_lines = [
        f"Phòng ban: {data.get('phong', '')}",
        f"Người lập: {data.get('nguoi_lap', '')}",
        f"Ngày: {data.get('ngay_lap', '')}",
    ]
    if data.get("nguoi_pd"):
        info_lines.append(f"Người phê duyệt: {data['nguoi_pd']}")

    add_text_box(slide, "\n".join(info_lines),
                 Inches(0.8), Inches(4.2), Inches(9), Inches(2.2),
                 font_size=16, color=LIGHT_BG, align=PP_ALIGN.LEFT)

    # Footer
    add_rect(slide, 0, Inches(7.1), SLIDE_W, Inches(0.4), YELLOW)


def make_kpi_slide(prs, data):
    """Slide 2 — Tổng quan KPI."""
    tbl_data = data.get("kpi_table", {})
    if not tbl_data or not tbl_data.get("rows"):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "📊  TỔNG QUAN KPI THÁNG")

    headers = tbl_data.get("headers", ["Chỉ số","Mục tiêu","Thực đạt","Ghi chú"])
    rows    = tbl_data["rows"]

    add_table_to_slide(slide, headers, rows,
                       Inches(0.5), Inches(1.4), Inches(12.3), Inches(5.5))


def make_campaign_slide(prs, data):
    """Slide 3 — Chiến dịch đã triển khai."""
    tbl_data = data.get("campaign_table", {})
    if not tbl_data or not tbl_data.get("rows"):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "📣  CHIẾN DỊCH ĐÃ TRIỂN KHAI")

    headers = tbl_data.get("headers", ["Tên chiến dịch","Kênh","Ngân sách","Kết quả","Đánh giá"])
    rows    = tbl_data["rows"]

    avail_h = Inches(5.4) if not data.get("campaign_note") else Inches(4.2)
    add_table_to_slide(slide, headers, rows,
                       Inches(0.5), Inches(1.4), Inches(12.3), avail_h)

    if data.get("campaign_note"):
        add_rect(slide, Inches(0.5), Inches(5.8), Inches(12.3), Inches(1.3), LIGHT_BG)
        add_text_box(slide, "💬  Ghi chú: " + data["campaign_note"],
                     Inches(0.7), Inches(5.9), Inches(11.9), Inches(1.0),
                     font_size=11, color=MID_GRAY, italic=True)


def make_channel_slide(prs, data):
    """Slide 4 — Hiệu suất theo kênh."""
    channels = {
        "🔍 SEO / Organic":        data.get("seo_lines", []),
        "📘 Facebook / Instagram": data.get("fb_lines", []),
        "🟡 Google Ads":           data.get("gg_lines", []),
        "📧 Email Marketing":      data.get("email_lines", []),
    }
    # Chỉ giữ kênh có dữ liệu
    channels = {k: v for k, v in channels.items() if v}
    if not channels:
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "📡  HIỆU SUẤT THEO KÊNH")

    n     = len(channels)
    col_w = Inches(12.3 / n) if n > 0 else Inches(3)
    left  = Inches(0.5)

    for i, (ch_name, lines) in enumerate(channels.items()):
        x = left + col_w * i
        # Header kênh
        add_rect(slide, x, Inches(1.4), col_w - Inches(0.1), Inches(0.5), NAVY)
        add_text_box(slide, ch_name,
                     x + Inches(0.05), Inches(1.45),
                     col_w - Inches(0.15), Inches(0.45),
                     font_size=11, bold=True, color=WHITE)
        # Nội dung
        add_rect(slide, x, Inches(1.9), col_w - Inches(0.1), Inches(5.1), LIGHT_BG)
        bullet_list(slide, [l for l in lines if l],
                    x + Inches(0.1), Inches(2.0),
                    col_w - Inches(0.25), Inches(4.8),
                    font_size=11, prefix="▸  ")


def make_content_slide(prs, data):
    """Slide 5 — Nội dung đã sản xuất."""
    tbl_data = data.get("content_table", {})
    if not tbl_data or not tbl_data.get("rows"):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "📝  NỘI DUNG ĐÃ SẢN XUẤT TRONG THÁNG")

    headers = tbl_data.get("headers", ["Loại nội dung","Số lượng","Nổi bật nhất"])
    rows    = tbl_data["rows"]
    add_table_to_slide(slide, headers, rows,
                       Inches(0.5), Inches(1.4), Inches(12.3), Inches(5.5))


def make_kpi_compare_slide(prs, data):
    """Slide 6 — So sánh KPI mục tiêu vs thực đạt."""
    tbl_data = data.get("kpi_table", {})
    if not tbl_data:
        return
    rows = tbl_data.get("rows", [])
    # Chỉ làm slide này nếu có cột Mục tiêu VÀ Thực đạt đều có giá trị
    has_both = any(len(r) >= 3 and r[1].strip() and r[2].strip() for r in rows)
    if not has_both:
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "🎯  SO SÁNH KPI MỤC TIÊU VS THỰC ĐẠT")

    headers = ["Chỉ số", "Mục tiêu", "Thực đạt", "Trạng thái", "Ghi chú"]
    display_rows = []
    for r in rows:
        if len(r) >= 3 and r[1].strip() and r[2].strip():
            mt  = r[1].strip()
            tt  = r[2].strip()
            note = r[3].strip() if len(r) > 3 else ""
            # Đơn giản: không parse số, giữ nguyên
            status = "⚠️ Xem xét"
            if "vượt" in note.lower() or "%" in note and any(c.isdigit() for c in note):
                status = "✅ Đạt / Vượt"
            if "chưa đạt" in note.lower() or "cần cải" in note.lower():
                status = "❌ Chưa đạt"
            display_rows.append([r[0], mt, tt, status, note])

    if display_rows:
        add_table_to_slide(slide, headers, display_rows,
                           Inches(0.5), Inches(1.4), Inches(12.3), Inches(5.5))


def make_market_insight_slide(prs, insights_text):
    """Slide 7 — Insights thị trường (từ Perplexity)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "🌐  INSIGHTS THỊ TRƯỜNG THÁNG — Dữ Liệu Từ Perplexity")

    # Chia insights thành các bullet
    lines = [l.strip() for l in insights_text.strip().splitlines() if l.strip()]
    bullet_list(slide, lines,
                Inches(0.7), Inches(1.5), Inches(11.9), Inches(5.7),
                font_size=13, color=DARK_GRAY)

    # Label nhỏ góc dưới phải
    add_text_box(slide, "Nguồn: Perplexity AI Research",
                 Inches(9), Inches(7.0), Inches(4), Inches(0.35),
                 font_size=9, color=MID_GRAY, italic=True, align=PP_ALIGN.RIGHT)


def make_strength_weakness_slide(prs, data):
    """Slide 8 — Điểm mạnh & điểm cần cải thiện."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "💡  ĐIỂM MẠNH & ĐIỂM CẦN CẢI THIỆN")

    # Cột trái: Điểm mạnh
    add_rect(slide, Inches(0.5), Inches(1.4), Inches(5.9), Inches(5.7), RGBColor(0xE8, 0xF5, 0xEE))
    add_rect(slide, Inches(0.5), Inches(1.4), Inches(5.9), Inches(0.55), GREEN_OK)
    add_text_box(slide, "✅  ĐIỂM MẠNH",
                 Inches(0.6), Inches(1.45), Inches(5.7), Inches(0.5),
                 font_size=14, bold=True, color=WHITE)
    dm = data.get("diem_manh") or ["AI đang phân tích dữ liệu..."]
    bullet_list(slide, dm,
                Inches(0.7), Inches(2.1), Inches(5.5), Inches(4.8),
                font_size=12, color=RGBColor(0x14, 0x5A, 0x32))

    # Cột phải: Điểm cần cải thiện
    add_rect(slide, Inches(6.9), Inches(1.4), Inches(5.9), Inches(5.7), RGBColor(0xFD, 0xED, 0xEC))
    add_rect(slide, Inches(6.9), Inches(1.4), Inches(5.9), Inches(0.55), RED_FAIL)
    add_text_box(slide, "⚠️  CẦN CẢI THIỆN",
                 Inches(7.0), Inches(1.45), Inches(5.7), Inches(0.5),
                 font_size=14, bold=True, color=WHITE)
    dy = data.get("diem_yeu") or ["AI đang tổng hợp từ số liệu..."]
    bullet_list(slide, dy,
                Inches(7.1), Inches(2.1), Inches(5.5), Inches(4.8),
                font_size=12, color=RGBColor(0x7B, 0x00, 0x00))


def make_lessons_slide(prs, data):
    """Slide 9 — Bài học & Khuyến nghị."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "📚  BÀI HỌC & KHUYẾN NGHỊ THÁNG TỚI")

    bai_hoc = data.get("bai_hoc") or []
    uu_tien = data.get("uu_tien") or data.get("can_ho_tro") or []

    if bai_hoc:
        add_text_box(slide, "Bài học rút ra:",
                     Inches(0.7), Inches(1.4), Inches(5.5), Inches(0.5),
                     font_size=14, bold=True, color=NAVY)
        bullet_list(slide, bai_hoc,
                    Inches(0.7), Inches(1.9), Inches(5.5), Inches(2.5),
                    font_size=12)

    if uu_tien:
        add_text_box(slide, "Khuyến nghị & ưu tiên tháng tới:",
                     Inches(6.8), Inches(1.4), Inches(6), Inches(0.5),
                     font_size=14, bold=True, color=NAVY)
        bullet_list(slide, uu_tien,
                    Inches(6.8), Inches(1.9), Inches(6), Inches(2.5),
                    font_size=12)

    # Nếu cả 2 đều trống → AI placeholder
    if not bai_hoc and not uu_tien:
        add_text_box(slide, "AI sẽ tổng hợp bài học và khuyến nghị sau khi phân tích toàn bộ dữ liệu.",
                     Inches(0.7), Inches(2.0), Inches(12), Inches(1.0),
                     font_size=14, color=MID_GRAY, italic=True)


def make_next_plan_slide(prs, data):
    """Slide 10 — Kế hoạch tháng tới."""
    tbl_data  = data.get("next_plan_table", {})
    uu_tien   = data.get("uu_tien") or []
    can_ho_tro = data.get("can_ho_tro") or []

    if not tbl_data and not uu_tien and not can_ho_tro:
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "🚀  KẾ HOẠCH THÁNG TỚI")

    y_offset = Inches(1.4)

    if uu_tien:
        add_text_box(slide, "Ưu tiên hàng đầu:",
                     Inches(0.7), y_offset, Inches(12), Inches(0.45),
                     font_size=13, bold=True, color=NAVY)
        y_offset += Inches(0.45)
        bullet_list(slide, uu_tien,
                    Inches(0.7), y_offset, Inches(12), Inches(0.9 * len(uu_tien)),
                    font_size=12)
        y_offset += Inches(0.38 * len(uu_tien) + 0.3)

    if tbl_data and tbl_data.get("rows"):
        add_text_box(slide, "Chiến dịch sắp triển khai:",
                     Inches(0.7), y_offset, Inches(12), Inches(0.45),
                     font_size=13, bold=True, color=NAVY)
        y_offset += Inches(0.45)
        headers = tbl_data.get("headers", ["Tên chiến dịch","Kênh","Mục tiêu","Timeline"])
        rows    = tbl_data["rows"]
        rem_h   = SLIDE_H - y_offset - Inches(0.3)
        add_table_to_slide(slide, headers, rows,
                           Inches(0.5), y_offset, Inches(12.3), rem_h)


def make_budget_appendix_slide(prs, data):
    """Slide 11 — Phụ lục ngân sách."""
    tbl_data = data.get("budget_table", {})
    if not tbl_data or not tbl_data.get("rows"):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    section_title(slide, "💰  PHỤ LỤC — NGÂN SÁCH THÁNG")

    headers = tbl_data.get("headers", ["Hạng mục","Kế hoạch","Thực chi","Chênh lệch"])
    rows    = tbl_data["rows"]
    add_table_to_slide(slide, headers, rows,
                       Inches(0.5), Inches(1.4), Inches(12.3), Inches(5.5))


# ══════════════════════════════════════════════════════════════
#  HÀM CHÍNH
# ══════════════════════════════════════════════════════════════

def generate_pptx(input_md, data_dir, output_path, insights_text=""):
    print(f"\n🚀  Bắt đầu tạo báo cáo...")

    # Đọc dữ liệu
    data   = parse_input_md(input_md)
    files  = scan_data_folder(data_dir)

    print(f"   ✅ Đọc xong: {input_md}")
    if files["csv"]:   print(f"   📄 CSV: {[os.path.basename(f) for f in files['csv']]}")
    if files["excel"]: print(f"   📊 Excel: {[os.path.basename(f) for f in files['excel']]}")
    if files["images"]:print(f"   🖼️  Ảnh: {[os.path.basename(f) for f in files['images']]}")

    # Khởi tạo presentation
    prs = Presentation()
    prs.slide_width  = SLIDE_W
    prs.slide_height = SLIDE_H

    # Xây dựng từng slide
    make_cover_slide(prs, data)
    make_kpi_slide(prs, data)
    make_campaign_slide(prs, data)
    make_channel_slide(prs, data)
    make_content_slide(prs, data)
    make_kpi_compare_slide(prs, data)

    # Slide insights thị trường (Perplexity)
    if insights_text.strip():
        make_market_insight_slide(prs, insights_text)
    else:
        make_market_insight_slide(prs,
            "⚠️  Chưa có dữ liệu từ Perplexity.\n\n"
            "Khi chạy qua AI skill, mục này sẽ được tự động điền bằng:\n"
            "• Xu hướng SEO tháng này tại Việt Nam\n"
            "• Biến động thuật toán Google\n"
            "• Benchmark ngành: CTR, CPC, CPL trung bình\n"
            "• Xu hướng mạng xã hội và content marketing"
        )

    make_strength_weakness_slide(prs, data)
    make_lessons_slide(prs, data)
    make_next_plan_slide(prs, data)
    make_budget_appendix_slide(prs, data)

    # Lưu file
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    prs.save(output_path)

    print(f"\n✅  Báo cáo đã xuất thành công!")
    print(f"   📁 File: {output_path}")
    print(f"   📊 Số slide: {len(prs.slides)}")
    return output_path


# ══════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Xuất báo cáo Marketing tháng ra .pptx")
    parser.add_argument("--input",    default="skills/monthly-report/templates/input-template.md",
                        help="Đường dẫn file markdown đã điền")
    parser.add_argument("--data",     default="skills/monthly-report/data/",
                        help="Thư mục chứa file dữ liệu (CSV, Excel, ảnh)")
    parser.add_argument("--output",   default=None,
                        help="Đường dẫn file output .pptx (mặc định: projects/bao-cao-MM-YYYY.pptx)")
    parser.add_argument("--insights", default="",
                        help="Nội dung insights thị trường từ Perplexity (chuỗi văn bản)")
    args = parser.parse_args()

    # Tạo tên output tự động từ tháng nếu không chỉ định
    if not args.output:
        now = datetime.now()
        args.output = f"projects/bao-cao-{now.strftime('%m-%Y')}.pptx"

    generate_pptx(
        input_md     = args.input,
        data_dir     = args.data,
        output_path  = args.output,
        insights_text= args.insights,
    )
