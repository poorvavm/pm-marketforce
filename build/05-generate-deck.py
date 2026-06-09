#!/usr/bin/env python3
"""
Marketforce Agentic Campaign Orchestrator — pptx generator.

Renders the 6-slide deck per 04-slides.md spec.
Consulting Navy palette, 16:9 widescreen, native pptx (no rasterized chrome).

Usage:
    pip install python-pptx
    python 05-generate-deck.py
    python 05-generate-deck.py --screenshot prototype/screenshots/hero.png
"""

import argparse
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from lxml import etree

# ─────────────────────────────────────────────────────────────────────────────
# Design tokens — Consulting Navy palette
# ─────────────────────────────────────────────────────────────────────────────

NAVY       = RGBColor(0x2D, 0x43, 0x66)  # primary — lighter navy
NAVY_DEEP  = RGBColor(0x1F, 0x30, 0x50)  # deeper accents / bars
NAVY_TINT  = RGBColor(0xEA, 0xEE, 0xF4)  # subtle table-cell highlight
GOLD       = RGBColor(0xC8, 0x95, 0x1C)  # warm accent — must-read elements only
CHARCOAL   = RGBColor(0x1F, 0x29, 0x37)  # body text
SLATE      = RGBColor(0x6B, 0x72, 0x80)  # secondary text, captions
BRICK      = RGBColor(0xB8, 0x54, 0x50)  # risk/warning
CREAM      = RGBColor(0xFA, 0xFA, 0xF7)  # slide background
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
HAIRLINE   = RGBColor(0xD8, 0xD8, 0xD2)  # subtle dividers

FONT = "Inter"  # falls back to Calibri / system sans

# 16:9 widescreen — 13.333 × 7.5 inches
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

TOTAL_SLIDES = 6

# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def set_slide_bg(slide, color: RGBColor):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill=None, line=None, line_width=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.shadow.inherit = False
    if fill is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        if line_width is not None:
            shape.line.width = line_width
    return shape


def add_rounded_rect(slide, left, top, width, height, fill=None, line=None, radius=0.025):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.shadow.inherit = False
    sp = shape.element
    avLst = sp.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}avLst')
    if avLst is not None:
        for child in list(avLst):
            avLst.remove(child)
        gd = etree.SubElement(avLst, '{http://schemas.openxmlformats.org/drawingml/2006/main}gd')
        gd.set('name', 'adj')
        gd.set('fmla', f'val {int(radius * 50000)}')
    if fill is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
    return shape


def add_text(slide, left, top, width, height, text,
             font_size=14, color=CHARCOAL, bold=False, italic=False,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=FONT,
             letter_spacing=None):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor

    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    return tf


def add_title(slide, title_text, subtitle_text=None, section_label=None):
    """Clean title: bold heading + italic subtitle + hairline divider.
    Optional section_label renders a small gold tag above the title so each
    slide immediately signals which assignment section it covers.
    """
    y_shift = Inches(0.20) if section_label else Inches(0)

    if section_label:
        add_text(
            slide, Inches(0.6), Inches(0.22), Inches(6.0), Inches(0.22),
            section_label, font_size=9, color=GOLD, bold=True,
        )

    add_text(
        slide, Inches(0.6), Inches(0.4) + y_shift, Inches(12.0), Inches(0.7),
        title_text, font_size=30, color=NAVY, bold=True,
    )

    if subtitle_text:
        add_text(
            slide, Inches(0.6), Inches(0.95) + y_shift, Inches(12.0), Inches(0.35),
            subtitle_text, font_size=14, color=SLATE, italic=True,
        )

    div_top = (Inches(1.4) if subtitle_text else Inches(1.15)) + y_shift
    add_rect(slide, Inches(0.6), div_top, Inches(12.1), Inches(0.012), fill=HAIRLINE)


def add_footer(slide, slide_num):
    # Hairline above footer
    add_rect(slide, Inches(0.6), Inches(7.10), Inches(12.1), Inches(0.012), fill=HAIRLINE)
    add_text(
        slide, Inches(0.6), Inches(7.18), Inches(12.0), Inches(0.22),
        f"Marketforce  ·  Agentic Campaign Orchestrator  ·  {slide_num} / {TOTAL_SLIDES}",
        font_size=9, color=SLATE,
    )


def add_notes(slide, notes_text):
    slide.notes_slide.notes_text_frame.text = notes_text.strip()


def blank_slide(prs):
    layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(layout)
    set_slide_bg(slide, CREAM)
    return slide


# ─────────────────────────────────────────────────────────────────────────────
# Slide 0 — Intro / Cover
# ─────────────────────────────────────────────────────────────────────────────

def slide_0_intro(prs):
    slide = blank_slide(prs)
    set_slide_bg(slide, NAVY)

    # Top gold accent bar
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.10), fill=GOLD)

    # Company / context label
    add_text(
        slide, Inches(0.8), Inches(0.30), Inches(11.5), Inches(0.30),
        "MARKETFORCE  ·  SENIOR PRODUCT MANAGER CASE STUDY",
        font_size=10, color=GOLD, bold=True,
    )

    # Main title
    add_text(
        slide, Inches(0.8), Inches(0.90), Inches(10.5), Inches(2.0),
        "Agentic Campaign\nOrchestrator",
        font_size=66, color=WHITE, bold=True,
    )

    # Tagline
    add_text(
        slide, Inches(0.8), Inches(3.15), Inches(10.5), Inches(0.55),
        "Your next campaign is one prompt away.",
        font_size=22, color=GOLD, italic=True,
    )

    # Horizontal gold divider
    add_rect(slide, Inches(0.8), Inches(3.95), Inches(11.6), Inches(0.025), fill=GOLD)

    # Presenter block
    add_text(
        slide, Inches(0.8), Inches(4.20), Inches(6.0), Inches(0.38),
        "Poorva Mittal", font_size=17, color=WHITE, bold=True,
    )
    add_text(
        slide, Inches(0.8), Inches(4.58), Inches(6.0), Inches(0.28),
        "Senior Product Manager  ·  Marketforce",
        font_size=12, color=SLATE,
    )
    add_text(
        slide, Inches(0.8), Inches(4.90), Inches(6.0), Inches(0.28),
        "June 2026",
        font_size=12, color=SLATE,
    )

    # Bottom gold accent bar
    add_rect(slide, Inches(0), SLIDE_H - Inches(0.10), SLIDE_W, Inches(0.10), fill=GOLD)

    add_notes(slide, NOTES_0)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 1 — From creation tool to optimization ecosystem
# ─────────────────────────────────────────────────────────────────────────────

def slide_1_shift(prs):
    slide = blank_slide(prs)
    add_title(slide, "From creation tool to optimization ecosystem",
              "Marketforce's next bet.",
              section_label="PRODUCT STRATEGY")

    content_top = Inches(1.7)
    col_gap     = Inches(0.18)
    col_w       = (Inches(12.1) - col_gap * 2) / 3
    col_h       = Inches(4.22)   # height to bottom bar
    cx          = [Inches(0.6) + i * (col_w + col_gap) for i in range(3)]

    # Color tokens for smooth progression: light → mid → dark
    C1_BG   = WHITE
    C2_BG   = RGBColor(0xF0, 0xF3, 0xF8)   # very light blue-gray
    C3_BG   = NAVY

    # ── Column 1: The Problem (WHITE) ─────────────────────────────────────────
    add_rounded_rect(slide, cx[0], content_top, col_w, col_h, fill=C1_BG)
    add_rect(slide, cx[0], content_top, col_w, Inches(0.05), fill=SLATE)
    add_text(slide, cx[0] + Inches(0.25), content_top + Inches(0.18),
             col_w - Inches(0.4), Inches(0.22),
             "THE PROBLEM", font_size=9, color=SLATE, bold=True)

    add_text(slide, cx[0] + Inches(0.20), content_top + Inches(0.48),
             col_w - Inches(0.3), Inches(1.15),
             "40–80", font_size=72, color=NAVY, bold=True)
    add_text(slide, cx[0] + Inches(0.25), content_top + Inches(1.62),
             col_w - Inches(0.4), Inches(0.32),
             "hours per campaign", font_size=16, color=CHARCOAL, bold=True)

    add_rect(slide, cx[0] + Inches(0.25), content_top + Inches(2.04),
             col_w - Inches(0.5), Inches(0.012), fill=HAIRLINE)

    for j, line in enumerate([
        "Manual audience segmentation",
        "Copy variants written by hand",
        "A/B logic set up per platform",
        "Budget shifts done manually",
    ]):
        add_text(slide, cx[0] + Inches(0.32), content_top + Inches(2.18) + j * Inches(0.44),
                 col_w - Inches(0.5), Inches(0.36),
                 "– " + line, font_size=10, color=SLATE)

    # ── Column 2: The Shift (soft blue-gray) ──────────────────────────────────
    add_rounded_rect(slide, cx[1], content_top, col_w, col_h, fill=C2_BG)
    add_rect(slide, cx[1], content_top, col_w, Inches(0.05), fill=GOLD)
    add_text(slide, cx[1] + Inches(0.25), content_top + Inches(0.18),
             col_w - Inches(0.4), Inches(0.22),
             "THE SHIFT", font_size=9, color=GOLD, bold=True)

    # BEFORE tile
    b_y = content_top + Inches(0.50)
    b_h = Inches(1.38)
    add_rounded_rect(slide, cx[1] + Inches(0.15), b_y,
                     col_w - Inches(0.30), b_h, fill=WHITE)
    add_rect(slide, cx[1] + Inches(0.15), b_y,
             Inches(0.05), b_h, fill=SLATE)
    add_text(slide, cx[1] + Inches(0.35), b_y + Inches(0.12),
             col_w - Inches(0.65), Inches(0.20),
             "BEFORE", font_size=8, color=SLATE, bold=True)
    add_text(slide, cx[1] + Inches(0.35), b_y + Inches(0.34),
             col_w - Inches(0.65), Inches(0.36),
             "Creation Tool", font_size=18, color=CHARCOAL, bold=True)
    add_text(slide, cx[1] + Inches(0.35), b_y + Inches(0.76),
             col_w - Inches(0.65), Inches(0.44),
             "Marketer owns every step manually",
             font_size=9, color=SLATE, italic=True)

    # Arrow
    add_text(slide, cx[1], b_y + b_h + Inches(0.05),
             col_w, Inches(0.26),
             "v", font_size=12, color=GOLD, bold=True, align=PP_ALIGN.CENTER)

    # AFTER tile
    a_y = b_y + b_h + Inches(0.32)
    a_h = Inches(1.72)
    add_rounded_rect(slide, cx[1] + Inches(0.15), a_y,
                     col_w - Inches(0.30), a_h, fill=NAVY)
    add_rect(slide, cx[1] + Inches(0.15), a_y,
             Inches(0.05), a_h, fill=GOLD)
    add_text(slide, cx[1] + Inches(0.35), a_y + Inches(0.12),
             col_w - Inches(0.65), Inches(0.20),
             "NOW", font_size=8, color=GOLD, bold=True)
    add_text(slide, cx[1] + Inches(0.35), a_y + Inches(0.34),
             col_w - Inches(0.65), Inches(0.52),
             "Autonomous Operating Layer",
             font_size=18, color=WHITE, bold=True)
    add_text(slide, cx[1] + Inches(0.35), a_y + Inches(0.90),
             col_w - Inches(0.65), Inches(0.28),
             "Human approves.  Agent executes.",
             font_size=10, color=RGBColor(0xCC, 0xD8, 0xE8), italic=True)
    add_text(slide, cx[1] + Inches(0.35), a_y + Inches(1.22),
             col_w - Inches(0.65), Inches(0.28),
             "Takes your objective and runs with it.",
             font_size=9, color=GOLD)

    # ── Column 3: The Bet (NAVY) ──────────────────────────────────────────────
    add_rounded_rect(slide, cx[2], content_top, col_w, col_h, fill=C3_BG)
    add_rect(slide, cx[2], content_top, col_w, Inches(0.05), fill=GOLD)

    add_text(slide, cx[2] + Inches(0.25), content_top + Inches(0.18),
             col_w - Inches(0.4), Inches(0.22),
             "THE BET", font_size=9, color=GOLD, bold=True)

    add_text(slide, cx[2] + Inches(0.25), content_top + Inches(0.52),
             col_w - Inches(0.4), Inches(1.30),
             "One objective in.\nFull campaign out.",
             font_size=26, color=WHITE, bold=True)

    # Three benefit cards
    bet_items = [
        ("Cross-channel reach",   "Email · Paid · SMS · Web personalization"),
        ("Real-time optimization","Live budget shifts as performance data arrives"),
        ("Brand safety built in", "Human approval gate at every stage"),
    ]
    for j, (label, desc) in enumerate(bet_items):
        iy = content_top + Inches(1.98) + j * Inches(0.72)
        add_rounded_rect(slide, cx[2] + Inches(0.20), iy,
                         col_w - Inches(0.40), Inches(0.62),
                         fill=RGBColor(0x3A, 0x4E, 0x6A))
        add_rect(slide, cx[2] + Inches(0.20), iy,
                 Inches(0.05), Inches(0.62), fill=GOLD)
        add_text(slide, cx[2] + Inches(0.40), iy + Inches(0.06),
                 col_w - Inches(0.65), Inches(0.22),
                 label, font_size=9, color=GOLD, bold=True)
        add_text(slide, cx[2] + Inches(0.40), iy + Inches(0.30),
                 col_w - Inches(0.65), Inches(0.26),
                 desc, font_size=9, color=RGBColor(0xCC, 0xD8, 0xE8))

    # Bottom Navy bar with Gold tagline
    bar_top = Inches(6.05)
    add_rect(slide, Inches(0.6), bar_top, Inches(12.1), Inches(0.85), fill=NAVY)
    add_text(
        slide, Inches(0.6), bar_top + Inches(0.18), Inches(12.1), Inches(0.5),
        "Your next campaign is one prompt away.",
        font_size=24, color=GOLD, bold=True, align=PP_ALIGN.CENTER,
    )

    add_footer(slide, 1)
    add_notes(slide, NOTES_1)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 2 — Agentic Campaign Orchestrator
# ─────────────────────────────────────────────────────────────────────────────

def slide_2_product(prs, screenshot_path=None):
    slide = blank_slide(prs)
    add_title(slide, "Agentic Campaign Orchestrator",
              "Your next campaign is one prompt away.",
              section_label="PRODUCT VISION & USER")

    # Vision bar
    vision_top = Inches(1.65)
    add_rounded_rect(slide, Inches(0.6), vision_top, Inches(12.1), Inches(0.72), fill=NAVY)
    add_text(
        slide, Inches(0.6), vision_top + Inches(0.17), Inches(12.1), Inches(0.40),
        "Move marketing from campaigns-as-projects to campaigns-as-objectives.",
        font_size=17, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
    )

    # 4-column persona layout
    gap = Inches(0.14)
    col_w = (Inches(12.1) - gap * 3) / 4
    start_x = Inches(0.6)

    # Section group labels above the cards
    label_y = Inches(2.50)
    add_text(slide, start_x, label_y, col_w * 2 + gap, Inches(0.22),
             "OPERATORS  —  run campaigns and shape brand voice",
             font_size=9, color=SLATE, bold=True)
    add_text(slide, start_x + (col_w + gap) * 2, label_y, col_w * 2 + gap, Inches(0.22),
             "APPROVERS  —  approval flow simplified to one decision",
             font_size=9, color=GOLD, bold=True)

    personas = [
        # (name, role_tag, detail, is_approver, mock_lines, action_label)
        ("Growth Marketer", "PRIMARY USER",   "designed around",
         False, ["Objective: 500 demos", "3 cohorts · 12 variants", "$20k allocated"],
         "Review → Approve → Launch"),
        ("Content Creator", "POWER USER",     "biggest per-hour savings",
         False, ["12 variants generated", "4 flagged for review", "3 approved as-is"],
         "Review variants"),
        ("Legal",           "APPROVER",       "brand & compliance sign-off",
         True,  ["4 copy items flagged", "1 compliance check", "Est. review: 5 min"],
         "Approve"),
        ("CMO",             "ECONOMIC BUYER", "authorizes autonomy, never operates",
         True,  ["$20k deployment req.", "Launch in 24 hrs", "Proj. return: +$24k"],
         "Authorize"),
    ]

    cards_top = Inches(2.78)
    card_h    = Inches(3.85)   # taller: fills space freed by removing bottom strip

    for i, (name, role, detail, is_approver, mock_lines, action_label) in enumerate(personas):
        x = start_x + i * (col_w + gap)
        stripe = GOLD if is_approver else NAVY
        bg     = NAVY_TINT if is_approver else WHITE

        # Card
        add_rounded_rect(slide, x, cards_top, col_w, card_h, fill=bg)
        add_rect(slide, x, cards_top, Inches(0.055), card_h, fill=stripe)

        # Text header inside card
        add_text(slide, x + Inches(0.14), cards_top + Inches(0.13),
                 col_w - Inches(0.20), Inches(0.36),
                 name, font_size=13, color=NAVY, bold=True)
        add_text(slide, x + Inches(0.14), cards_top + Inches(0.51),
                 col_w - Inches(0.20), Inches(0.20),
                 role, font_size=8, color=stripe, bold=True)
        add_text(slide, x + Inches(0.14), cards_top + Inches(0.73),
                 col_w - Inches(0.20), Inches(0.20),
                 detail, font_size=8, color=SLATE, italic=True)
        add_rect(slide, x + Inches(0.14), cards_top + Inches(0.97),
                 col_w - Inches(0.28), Inches(0.008), fill=HAIRLINE)

        # Mini workflow mockup
        mock_x  = x + Inches(0.12)
        mock_y  = cards_top + Inches(1.06)
        mock_w  = col_w - Inches(0.24)
        mock_h  = card_h - Inches(1.18)

        add_rounded_rect(slide, mock_x, mock_y, mock_w, mock_h, fill=WHITE, line=HAIRLINE)

        # Mockup header bar
        hdr_color   = GOLD if is_approver else NAVY
        hdr_txt_col = NAVY if is_approver else WHITE
        hdr_text    = ("APPROVAL REQUEST" if is_approver
                       else "CAMPAIGN BRIEF" if i == 0 else "VARIANT REVIEW")
        add_rect(slide, mock_x, mock_y, mock_w, Inches(0.30), fill=hdr_color)
        add_text(slide, mock_x + Inches(0.08), mock_y + Inches(0.06),
                 mock_w - Inches(0.12), Inches(0.20),
                 hdr_text, font_size=7, color=hdr_txt_col, bold=True)

        # Content lines
        line_y_offset = Inches(0.38)
        for j, line in enumerate(mock_lines):
            lc = BRICK if "flagged" in line.lower() else CHARCOAL
            add_text(slide, mock_x + Inches(0.10), mock_y + line_y_offset + j * Inches(0.27),
                     mock_w - Inches(0.15), Inches(0.23),
                     line, font_size=8, color=lc)

        # Action button(s)
        btn_y = mock_y + mock_h - Inches(0.50)
        if is_approver:
            half = (mock_w - Inches(0.22)) / 2
            # Approve
            add_rounded_rect(slide, mock_x + Inches(0.10), btn_y,
                             half, Inches(0.35), fill=GOLD)
            add_text(slide, mock_x + Inches(0.10), btn_y + Inches(0.08),
                     half, Inches(0.22),
                     f"✓ {action_label}", font_size=7, color=NAVY, bold=True,
                     align=PP_ALIGN.CENTER)
            # Reject
            rej_x = mock_x + Inches(0.10) + half + Inches(0.10)
            add_rounded_rect(slide, rej_x, btn_y, half, Inches(0.35),
                             fill=WHITE, line=BRICK)
            add_text(slide, rej_x, btn_y + Inches(0.08),
                     half, Inches(0.22),
                     "✗ Revise", font_size=7, color=BRICK, bold=True,
                     align=PP_ALIGN.CENTER)
        else:
            add_rect(slide, mock_x + Inches(0.10), btn_y,
                     mock_w - Inches(0.20), Inches(0.33), fill=NAVY)
            add_text(slide, mock_x + Inches(0.10), btn_y + Inches(0.07),
                     mock_w - Inches(0.20), Inches(0.22),
                     f"▶  {action_label}", font_size=7, color=WHITE, bold=True,
                     align=PP_ALIGN.CENTER)

    add_footer(slide, 2)
    add_notes(slide, NOTES_2)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 3 — Why incumbents can't match this
# ─────────────────────────────────────────────────────────────────────────────

def slide_3_wedge(prs):
    slide = blank_slide(prs)
    add_title(slide, "Why incumbents structurally can't match this",
              "The wedge: channel-neutral budget authority, grounded in your first-party data.",
              section_label="COMPETITIVE LANDSCAPE")

    # ── Column layout ─────────────────────────────────────────────────────────
    col_xs = [Inches(0.55), Inches(3.22), Inches(4.82), Inches(6.42),
              Inches(8.02), Inches(9.62)]
    col_ws = [Inches(2.67), Inches(1.60), Inches(1.60), Inches(1.60),
              Inches(1.60), Inches(3.48)]
    comp_hdrs = ["Insider One", "Meta\nAdvantage+", "Jasper /\nCopy.ai",
                 "Salesforce /\nAdobe", "Marketforce\nACO"]

    hdr_y = Inches(1.82); hdr_h = Inches(0.52)

    # Header row — capability label
    add_rect(slide, col_xs[0], hdr_y, col_ws[0], hdr_h, fill=NAVY_TINT)
    add_text(slide, col_xs[0] + Inches(0.10), hdr_y + Inches(0.14),
             col_ws[0] - Inches(0.15), Inches(0.26),
             "CAPABILITY", font_size=9, color=SLATE, bold=True)

    # Header row — competitor names
    for ci, name in enumerate(comp_hdrs):
        hx = col_xs[ci + 1]; hw = col_ws[ci + 1]
        htc = GOLD if ci == 4 else WHITE
        add_rect(slide, hx, hdr_y, hw, hdr_h, fill=NAVY)
        add_text(slide, hx + Inches(0.05), hdr_y + Inches(0.05),
                 hw - Inches(0.10), hdr_h - Inches(0.08),
                 name, font_size=9, color=htc, bold=True, align=PP_ALIGN.CENTER)

    # ── 6 capability rows ─────────────────────────────────────────────────────
    qualities = [
        "Cross-channel\nbudget control",
        "Business-objective\noptimization",
        "Real-time\nperformance adapt.",
        "Brand-grounded\ncopy generation",
        "First-party\ndata integration",
        "Marketer-native\ninterface",
    ]

    # Scores: [Insider One, Meta Adv+, Jasper/Copy.ai, SFMC/Adobe, Marketforce]
    # (symbol, short note)  ✓ = has it  ◐ = partial  ✗ = no
    comp_scores = [
        [("◐","journey routing"), ("✗","Meta-only"),   ("✗","no budget"),  ("◐","manual"),     ("✓","")],
        [("✗","channel KPI"),     ("✗","channel KPI"), ("✗","no measure"), ("✗","channel KPI"),("✓","")],
        [("◐","alerts only"),     ("✓","in-Meta only"),("✗","none"),       ("✗","batch jobs"), ("✓","")],
        [("◐","templates"),       ("✗","none"),         ("✓","best UX"),   ("◐","modules"),    ("✓","")],
        [("✓","CDP native"),      ("✗","limited"),      ("✗","none"),       ("✓","but siloed"), ("✓","")],
        [("◐","low-code"),        ("◐","Meta UI"),      ("✓","easiest"),    ("✗","complex"),    ("✓","")],
    ]

    row_h   = Inches(0.68)
    data_y0 = hdr_y + hdr_h + Inches(0.04)

    for ri, (quality, scores) in enumerate(zip(qualities, comp_scores)):
        ry      = data_y0 + ri * row_h
        row_bg  = NAVY_TINT if ri % 2 == 0 else WHITE

        # Capability label cell
        add_rect(slide, col_xs[0], ry, col_ws[0], row_h, fill=row_bg)
        add_text(slide, col_xs[0] + Inches(0.10), ry + Inches(0.10),
                 col_ws[0] - Inches(0.16), row_h - Inches(0.12),
                 quality, font_size=10, color=NAVY, bold=True)

        # Competitor score cells
        for ci, (symbol, note) in enumerate(scores):
            cx = col_xs[ci + 1]; cw = col_ws[ci + 1]
            is_mf = (ci == 4)

            if is_mf:
                cell_bg  = NAVY
                sym_color = GOLD
            else:
                cell_bg  = row_bg
                sym_color = (NAVY if symbol == "✓"
                             else SLATE if symbol == "◐"
                             else BRICK)

            add_rect(slide, cx, ry, cw, row_h, fill=cell_bg)
            add_text(slide, cx, ry + Inches(0.06), cw, Inches(0.30),
                     symbol, font_size=15, color=sym_color, bold=True,
                     align=PP_ALIGN.CENTER)
            if note and not is_mf:
                add_text(slide, cx + Inches(0.04), ry + Inches(0.38),
                         cw - Inches(0.08), Inches(0.24),
                         note, font_size=7, color=SLATE, italic=True,
                         align=PP_ALIGN.CENTER)

    # Vertical hairline dividers between columns
    table_top    = hdr_y
    table_bottom = data_y0 + len(qualities) * row_h
    for dx in col_xs[1:]:
        add_rect(slide, dx, table_top, Inches(0.008),
                 table_bottom - table_top, fill=HAIRLINE)

    # Bottom insight strip (GOLD)
    add_rect(slide, col_xs[0], table_bottom + Inches(0.10),
             Inches(12.55), Inches(0.40), fill=GOLD)
    add_text(slide, col_xs[0] + Inches(0.16),
             table_bottom + Inches(0.18), Inches(12.20), Inches(0.26),
             "Insider One is the closest comparable.  "
             "Only Marketforce closes the loop on the business objective — across every channel.",
             font_size=10, color=NAVY, bold=True)

    add_footer(slide, 3)
    add_notes(slide, NOTES_3)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 4 — The economic case
# ─────────────────────────────────────────────────────────────────────────────

def slide_4_economics(prs):
    slide = blank_slide(prs)
    add_title(slide, "The economic case",
              "Hypotheses — to validate in MVP, not promises.",
              section_label="BENEFITS & REVENUE")

    # ── Objective pill ────────────────────────────────────────────────────────
    pill_w = Inches(7.20)
    pill_x = (Inches(13.33) - pill_w) / 2
    add_rect(slide, pill_x, Inches(1.62), pill_w, Inches(0.36), fill=GOLD)
    add_text(slide, pill_x + Inches(0.16), Inches(1.67),
             pill_w - Inches(0.32), Inches(0.26),
             "OBJECTIVE  ·  500 enterprise demos  ·  $20k budget  ·  tech vertical",
             font_size=10, color=NAVY, bold=True, align=PP_ALIGN.CENTER)

    # ── Panel geometry ────────────────────────────────────────────────────────
    panel_y = Inches(2.10);  panel_h = Inches(3.62)
    lx = Inches(0.55);  lw = Inches(5.85)
    rx = Inches(7.10);  rw = Inches(6.00)

    # ── LEFT panel — all competitors (medium slate-navy, readable) ───────────
    add_rect(slide, lx, panel_y, lw, panel_h, fill=RGBColor(0x4C, 0x5C, 0x72))
    add_text(slide, lx + Inches(0.18), panel_y + Inches(0.13),
             lw - Inches(0.26), Inches(0.22),
             "ALTERNATIVES", font_size=9, color=RGBColor(0xC0, 0xCC, 0xD8), bold=True)

    # Three competitor sub-cards stacked inside left panel
    competitors = [
        ("MANUAL CAMPAIGN OPS",
         "Industry average  ·  80 hrs setup  ·  no automation",
         "$28k", "280 demos", "$100/demo", BRICK),
        ("META ADVANTAGE+",
         "Best in-channel automation  ·  10–15% CPA lift",
         "$24k", "330 demos", "$73/demo",  SLATE),
        ("INSIDER ONE",
         "Best cross-channel orchestration  ·  CDP-native",
         "$25k", "350 demos", "$71/demo",  SLATE),
    ]

    sub_w   = lw - Inches(0.28)
    sub_x   = lx + Inches(0.14)
    sub_h   = Inches(0.96)
    sub_gap = Inches(0.10)
    sub_y0  = panel_y + Inches(0.42)

    for i, (name, desc, cost, demos, cpd, stripe_col) in enumerate(competitors):
        sy = sub_y0 + i * (sub_h + sub_gap)

        # sub-card background — WHITE for full readability
        add_rect(slide, sub_x, sy, sub_w, sub_h, fill=WHITE)
        # left accent stripe
        add_rect(slide, sub_x, sy, Inches(0.045), sub_h, fill=stripe_col)

        # name
        add_text(slide, sub_x + Inches(0.12), sy + Inches(0.10),
                 sub_w - Inches(0.18), Inches(0.24),
                 name, font_size=10, color=NAVY, bold=True)
        # description
        add_text(slide, sub_x + Inches(0.12), sy + Inches(0.35),
                 sub_w - Inches(0.18), Inches(0.20),
                 desc, font_size=8, color=SLATE, italic=True)

        # stat row: three values spaced evenly
        stat_labels = [(cost, "total cost"), (demos, "delivered"), (cpd, "per demo")]
        sw3 = (sub_w - Inches(0.24) - Inches(0.20)) / 3
        for j, (val, lbl) in enumerate(stat_labels):
            stat_x = sub_x + Inches(0.12) + j * (sw3 + Inches(0.10))
            val_color = BRICK if stripe_col == BRICK else SLATE
            add_text(slide, stat_x, sy + Inches(0.60),
                     sw3, Inches(0.22),
                     val, font_size=13, color=val_color, bold=True)
            add_text(slide, stat_x, sy + Inches(0.78),
                     sw3, Inches(0.16),
                     lbl, font_size=7, color=SLATE)

    # ── VS divider ────────────────────────────────────────────────────────────
    div_cx = (lx + lw + rx) / 2
    add_rect(slide, div_cx - Inches(0.012),
             panel_y + Inches(0.20), Inches(0.024),
             panel_h - Inches(0.40), fill=GOLD)
    add_text(slide, div_cx - Inches(0.28),
             panel_y + panel_h / 2 - Inches(0.20),
             Inches(0.56), Inches(0.40),
             "VS", font_size=12, color=GOLD, bold=True, align=PP_ALIGN.CENTER)

    # ── RIGHT panel — Marketforce ACO (NAVY) ──────────────────────────────────
    add_rect(slide, rx, panel_y, rw, panel_h, fill=NAVY)
    add_rect(slide, rx, panel_y, Inches(0.055), panel_h, fill=GOLD)

    add_text(slide, rx + Inches(0.18), panel_y + Inches(0.13),
             rw - Inches(0.26), Inches(0.24),
             "MARKETFORCE ACO", font_size=10, color=GOLD, bold=True)
    add_text(slide, rx + Inches(0.18), panel_y + Inches(0.39),
             rw - Inches(0.26), Inches(0.20),
             "Autonomous orchestration  ·  2 hr human review",
             font_size=9, color=SLATE, italic=True)

    # Big number
    add_text(slide, rx + Inches(0.18), panel_y + Inches(0.66),
             rw - Inches(0.26), Inches(0.82),
             "$20.3k", font_size=54, color=WHITE, bold=True)
    add_text(slide, rx + Inches(0.18), panel_y + Inches(1.46),
             rw - Inches(0.26), Inches(0.20),
             "total cost  ($20k spend + $300 labor)",
             font_size=9, color=SLATE)

    # 3 stat tiles
    tw = (rw - Inches(0.44) - Inches(0.20)) / 3
    for si, (num, lbl) in enumerate([("480+", "demos"), ("2 hrs", "review"), ("$40", "per demo")]):
        tx = rx + Inches(0.22) + si * (tw + Inches(0.10))
        ty = panel_y + Inches(1.78)
        add_rect(slide, tx, ty, tw, Inches(0.88), fill=RGBColor(0x1A, 0x30, 0x50))
        add_text(slide, tx, ty + Inches(0.08), tw, Inches(0.44),
                 num, font_size=22, color=GOLD, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, tx, ty + Inches(0.54), tw, Inches(0.22),
                 lbl, font_size=8, color=WHITE, align=PP_ALIGN.CENTER)

    # 3 improvement badges
    badge_y = panel_y + Inches(2.80)
    bw = (rw - Inches(0.44) - Inches(0.20)) / 3
    for bi, (pct, lbl) in enumerate([("2.5×", "more demos"),
                                      ("60%",  "lower cost/demo"),
                                      ("97%",  "less labor")]):
        bx = rx + Inches(0.22) + bi * (bw + Inches(0.10))
        add_rect(slide, bx, badge_y, bw, Inches(0.58), fill=GOLD)
        add_text(slide, bx, badge_y + Inches(0.05), bw, Inches(0.28),
                 pct, font_size=16, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, bx, badge_y + Inches(0.33), bw, Inches(0.20),
                 lbl, font_size=8, color=NAVY, bold=True, align=PP_ALIGN.CENTER)

    # ── Source footnote ────────────────────────────────────────────────────────
    add_text(slide, lx, panel_y + panel_h + Inches(0.10), Inches(12.55), Inches(0.22),
             "Sources: Meta Advantage+ 10–15% CPA lift (Meta Business, 2023)  "
             "·  B2B CPL $50–$150 (WordStream 2024)  "
             "·  Campaign labor $75–$100/hr (Salesforce State of Marketing 2024)",
             font_size=8, color=SLATE, italic=True, align=PP_ALIGN.CENTER)

    add_footer(slide, 4)
    add_notes(slide, NOTES_4)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 5 — The 12-month trust progression
# ─────────────────────────────────────────────────────────────────────────────

def slide_5_roadmap(prs):
    slide = blank_slide(prs)
    add_title(slide, "The 12-month trust progression",
              "Each stage de-risks the next.",
              section_label="ROADMAP & EXECUTION")

    timeline_top = Inches(1.75)
    timeline_left = Inches(0.6)
    timeline_w = Inches(12.1)
    card_gap = Inches(0.18)
    card_w = (timeline_w - card_gap * 3) / 4
    card_h = Inches(3.1)

    stages = [
        ("M0", "Months 1–3", "Objective → Brief",
         "Agent proposes brief; human runs the campaign. Full marketer control.",
         "LLM + RAG over historical campaigns"),
        ("M1", "Months 4–6", "Email — assisted",
         "Agent deploys email; surfaces reallocation proposals — marketer reviews and confirms before any change executes.",
         "A/B infra + automated eval harness"),
        ("M2", "Months 7–9", "Cross-channel reallocation",
         "Agent shifts budget live; marketer reviews reallocation summary before each cycle.",
         "Live performance APIs · ad-account compliance"),
        ("M3", "Months 10–12", "Brand-grounded gen at scale",
         "Brand fine-tuning reduces review queue by 80% — marketers spend minutes, not hours, on each approval cycle.",
         "LLM fine-tuning pipeline · brand-safety eval"),
    ]

    for i, (stage, months, capability, detail, tech) in enumerate(stages):
        x = timeline_left + i * (card_w + card_gap)
        add_rounded_rect(slide, x, timeline_top, card_w, card_h, fill=WHITE)
        # Navy header band
        add_rect(slide, x, timeline_top, card_w, Inches(0.72), fill=NAVY)
        # Stage label
        add_text(slide, x, timeline_top + Inches(0.08), card_w, Inches(0.4),
                 stage, font_size=22, color=GOLD, bold=True, align=PP_ALIGN.CENTER)
        # Month range
        add_text(slide, x, timeline_top + Inches(0.44), card_w, Inches(0.25),
                 months, font_size=10, color=WHITE, align=PP_ALIGN.CENTER)
        # Capability
        add_text(slide, x + Inches(0.18), timeline_top + Inches(0.9),
                 card_w - Inches(0.36), Inches(0.6),
                 capability, font_size=13, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
        # Hairline
        add_rect(slide, x + Inches(0.3), timeline_top + Inches(1.55),
                 card_w - Inches(0.6), Inches(0.012), fill=HAIRLINE)
        # Detail
        add_text(slide, x + Inches(0.18), timeline_top + Inches(1.65),
                 card_w - Inches(0.36), Inches(0.9),
                 detail, font_size=11, color=CHARCOAL, align=PP_ALIGN.CENTER)
        # Tech caption
        add_text(slide, x + Inches(0.18), timeline_top + Inches(2.55),
                 card_w - Inches(0.36), Inches(0.5),
                 tech, font_size=9, color=SLATE, italic=True, align=PP_ALIGN.CENTER)

    # Risk register
    risk_top = Inches(5.15)
    add_text(slide, Inches(0.6), risk_top, Inches(6.0), Inches(0.3),
             "TOP RISKS · MITIGATIONS",
             font_size=10, color=GOLD, bold=True)

    risks = [
        ("Brand safety / hallucination", "Human reviews flagged items every stage — automated eval shrinks the queue, not the gate."),
        ("Ad-account compliance", "Legal + platform reviews before M2 launch"),
        ("GDPR / CCPA", "Data residency + segment-level consent in M0"),
    ]
    risk_card_top = Inches(5.5)
    risk_card_h = Inches(0.9)
    risk_card_w = (timeline_w - card_gap * 2) / 3
    for i, (risk, mit) in enumerate(risks):
        x = timeline_left + i * (risk_card_w + card_gap)
        add_rounded_rect(slide, x, risk_card_top, risk_card_w, risk_card_h, fill=WHITE,
                         line=BRICK)
        # Brick left-edge accent
        add_rect(slide, x, risk_card_top, Inches(0.06), risk_card_h, fill=BRICK)
        add_text(slide, x + Inches(0.2), risk_card_top + Inches(0.12),
                 risk_card_w - Inches(0.3), Inches(0.35),
                 risk, font_size=11, color=BRICK, bold=True)
        add_text(slide, x + Inches(0.2), risk_card_top + Inches(0.43),
                 risk_card_w - Inches(0.3), Inches(0.45),
                 mit, font_size=10, color=CHARCOAL)

    add_text(slide, Inches(0.6), Inches(6.55), Inches(12.1), Inches(0.3),
             "Eng + DS = agent & eval   ·   Design = explain-and-override UX   ·   PMM = trust-curve narrative",
             font_size=10, color=SLATE, italic=True, align=PP_ALIGN.CENTER)

    add_footer(slide, 5)
    add_notes(slide, NOTES_5)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 6 — Adoption + the trust curve
# ─────────────────────────────────────────────────────────────────────────────

def slide_6_adoption(prs):
    slide = blank_slide(prs)
    add_title(slide, "How every team wins",
              "Time savings and key metrics by role — 12-month view.",
              section_label="ADOPTION KPIs")

    # Three equal persona columns
    card_top  = Inches(1.52)
    card_h    = Inches(5.62)
    gap       = Inches(0.14)
    col_w     = (Inches(12.20) - gap * 2) / 3
    card_left = Inches(0.55)

    personas = [
        {
            "name":    "Growth Marketer",
            "role":    "CAMPAIGN LEAD",
            "accent":  NAVY,
            "before":  "80 hrs",
            "after":   "2 hrs",
            "saving":  "97% less campaign setup time",
            "trend":   [("M0","80h"), ("M1","40h"), ("M2","15h"), ("M3","2h")],
            "metrics": [
                ("Brief-to-launch",    "Days  →  Hours"),
                ("Campaigns in flight","3  →  15+"),
                ("Time to optimize",   "Weekly  →  Real-time"),
            ],
        },
        {
            "name":    "Content Creator",
            "role":    "BRAND VOICE OWNER",
            "accent":  RGBColor(0x3A, 0x5C, 0x8A),   # mid-navy
            "before":  "20 hrs",
            "after":   "3 hrs",
            "saving":  "85% less time writing copy variants",
            "trend":   [("M0","20h"), ("M1","14h"), ("M2","8h"), ("M3","3h")],
            "metrics": [
                ("Variants per campaign", "5  →  50+"),
                ("Copy revision rounds",  "4–5  →  1–2"),
                ("Brand-violation rate",  "Tracked from M1"),
            ],
        },
        {
            "name":    "CMO & Legal",
            "role":    "BUDGET AUTHORIZER",
            "accent":  RGBColor(0x1E, 0x3A, 0x5C),   # deep navy
            "before":  "3 days",
            "after":   "30 min",
            "saving":  "First-pass approval rate: 40%  →  85%",
            "trend":   [("M0","3d"), ("M1","1d"), ("M2","4h"), ("M3","30m")],
            "metrics": [
                ("Campaign approval time",  "3 days  →  30 min"),
                ("Compliance escalation",   "Manual  →  Automated"),
                ("Accounts autonomous @90d","Target: 55%+"),
            ],
        },
    ]

    for i, p in enumerate(personas):
        x = card_left + i * (col_w + gap)
        accent = p["accent"]

        # Card background
        add_rounded_rect(slide, x, card_top, col_w, card_h, fill=WHITE)

        # Header band
        add_rect(slide, x, card_top, col_w, Inches(0.68), fill=accent)
        add_text(slide, x, card_top + Inches(0.10), col_w, Inches(0.32),
                 p["name"], font_size=15, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_text(slide, x, card_top + Inches(0.43), col_w, Inches(0.20),
                 p["role"], font_size=8, color=RGBColor(0xCC, 0xD8, 0xE8), bold=True,
                 align=PP_ALIGN.CENTER)

        # Before / After section
        ba_y = card_top + Inches(0.78)
        half = col_w / 2

        add_text(slide, x + Inches(0.15), ba_y, half - Inches(0.15), Inches(0.18),
                 "BEFORE", font_size=7, color=SLATE, bold=True)
        add_text(slide, x + Inches(0.15), ba_y + Inches(0.18), half - Inches(0.15), Inches(0.46),
                 p["before"], font_size=24, color=SLATE, bold=True)

        add_text(slide, x + half, ba_y, half - Inches(0.10), Inches(0.18),
                 "WITH ACO", font_size=7, color=accent, bold=True)
        add_text(slide, x + half, ba_y + Inches(0.18), half - Inches(0.10), Inches(0.46),
                 p["after"], font_size=24, color=accent, bold=True)

        # Savings pill
        pill_y = ba_y + Inches(0.72)
        add_rounded_rect(slide, x + Inches(0.15), pill_y,
                         col_w - Inches(0.30), Inches(0.28), fill=NAVY_TINT)
        add_text(slide, x + Inches(0.15), pill_y + Inches(0.04),
                 col_w - Inches(0.30), Inches(0.22),
                 p["saving"], font_size=8, color=NAVY, bold=True, align=PP_ALIGN.CENTER)

        # M0 → M3 time trend
        trend_y = pill_y + Inches(0.38)
        add_text(slide, x + Inches(0.15), trend_y, col_w - Inches(0.30), Inches(0.18),
                 "TIME SAVED OVER 12 MONTHS", font_size=7, color=GOLD, bold=True)
        trend_y += Inches(0.20)
        step_w = (col_w - Inches(0.30)) / 4
        for si, (stage, val) in enumerate(p["trend"]):
            sx = x + Inches(0.15) + si * step_w
            step_color = accent if stage == "M3" else NAVY_TINT
            step_text_color = WHITE if stage == "M3" else NAVY
            add_rounded_rect(slide, sx + Inches(0.02), trend_y,
                             step_w - Inches(0.04), Inches(0.46), fill=step_color)
            add_text(slide, sx + Inches(0.02), trend_y + Inches(0.03),
                     step_w - Inches(0.04), Inches(0.18),
                     stage, font_size=7, color=step_text_color, bold=True, align=PP_ALIGN.CENTER)
            add_text(slide, sx + Inches(0.02), trend_y + Inches(0.22),
                     step_w - Inches(0.04), Inches(0.20),
                     val, font_size=10, color=step_text_color, bold=True, align=PP_ALIGN.CENTER)

        # Divider + metrics label
        div_y = trend_y + Inches(0.56)
        add_rect(slide, x + Inches(0.15), div_y,
                 col_w - Inches(0.30), Inches(0.015), fill=HAIRLINE)
        add_text(slide, x + Inches(0.15), div_y + Inches(0.06),
                 col_w - Inches(0.30), Inches(0.20),
                 "KEY METRICS", font_size=8, color=GOLD, bold=True)

        # Metric tiles
        for j, (label, value) in enumerate(p["metrics"]):
            my = div_y + Inches(0.30) + j * Inches(0.84)
            add_rounded_rect(slide, x + Inches(0.15), my,
                             col_w - Inches(0.30), Inches(0.74), fill=NAVY_TINT)
            add_text(slide, x + Inches(0.22), my + Inches(0.07),
                     col_w - Inches(0.44), Inches(0.25),
                     label, font_size=9, color=NAVY, bold=True)
            add_text(slide, x + Inches(0.22), my + Inches(0.36),
                     col_w - Inches(0.44), Inches(0.26),
                     value, font_size=12, color=accent, bold=True)

    add_footer(slide, 6)
    add_notes(slide, NOTES_6)


# ─────────────────────────────────────────────────────────────────────────────
# Slide 7 — Wrap-up + Live Demo CTA
# ─────────────────────────────────────────────────────────────────────────────

def slide_7_closing(prs):
    slide = blank_slide(prs)
    set_slide_bg(slide, NAVY)

    # Top gold accent bar
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.10), fill=GOLD)

    # Left column — what we covered
    col_left = Inches(0.8)
    col_w = Inches(5.5)

    add_text(
        slide, col_left, Inches(0.28), col_w, Inches(0.25),
        "WHAT WE COVERED", font_size=9, color=GOLD, bold=True,
    )

    coverage = [
        ("01", "Product Strategy",      "creation tool → optimization ecosystem"),
        ("02", "Competitive Landscape",  "3 structural moats incumbents can't replicate"),
        ("03", "Benefits & Revenue",     "4 grounded hypotheses — ROAS, churn, ARR"),
        ("04", "Vision & Roadmap",       "4-stage trust progression to autonomous ops"),
        ("05", "Execution Strategy",     "risks owned, cross-functional, stage-gated"),
        ("06", "Adoption KPIs",          "% campaigns autonomous — the headline metric"),
    ]

    for i, (num, section, detail) in enumerate(coverage):
        y = Inches(0.65) + i * Inches(0.93)
        add_text(slide, col_left, y, Inches(0.4), Inches(0.30),
                 num, font_size=10, color=GOLD, bold=True)
        add_text(slide, col_left + Inches(0.50), y,
                 col_w - Inches(0.55), Inches(0.32),
                 section, font_size=12, color=WHITE, bold=True)
        add_text(slide, col_left + Inches(0.50), y + Inches(0.32),
                 col_w - Inches(0.55), Inches(0.42),
                 detail, font_size=10, color=SLATE)

    # Vertical gold divider
    add_rect(slide, Inches(6.7), Inches(0.18), Inches(0.025), Inches(6.15), fill=GOLD)

    # Right column — live demo CTA
    demo_left = Inches(7.1)
    demo_w = Inches(5.6)

    add_text(slide, demo_left, Inches(0.28), demo_w, Inches(0.25),
             "LIVE DEMO", font_size=9, color=GOLD, bold=True)

    add_text(slide, demo_left, Inches(0.65), demo_w, Inches(0.70),
             "See it run.", font_size=38, color=WHITE, bold=True)

    # Objective pill
    add_rounded_rect(slide, demo_left, Inches(1.55), demo_w, Inches(1.35), fill=CREAM)
    add_rect(slide, demo_left, Inches(1.55), Inches(0.06), Inches(1.35), fill=GOLD)
    add_text(slide, demo_left + Inches(0.22), Inches(1.65),
             demo_w - Inches(0.35), Inches(0.25),
             "OBJECTIVE", font_size=8, color=GOLD, bold=True)
    add_text(slide, demo_left + Inches(0.22), Inches(1.93),
             demo_w - Inches(0.35), Inches(0.75),
             "Generate 500 enterprise demo requests from\ntech vertical · $20k budget",
             font_size=12, color=NAVY, italic=True)

    # 5-step flow strip
    flow_top = Inches(3.15)
    flow_steps = ["Scan history", "Build cohorts", "Gen variants", "Channel split", "Allocate $"]
    fstep_w = (demo_w - Inches(0.15)) / 5
    for i, label in enumerate(flow_steps):
        sx = demo_left + i * (fstep_w + Inches(0.03))
        add_rounded_rect(slide, sx, flow_top, fstep_w, Inches(0.38), fill=WHITE)
        add_text(slide, sx, flow_top + Inches(0.07), fstep_w, Inches(0.28),
                 f"{i+1}. {label}", font_size=8, color=NAVY, bold=True,
                 align=PP_ALIGN.CENTER)

    add_text(slide, demo_left, Inches(3.70), demo_w, Inches(0.30),
             "→  python3 prototype/generate_brief.py",
             font_size=10, color=SLATE, italic=True)

    # Bottom gold tagline bar (full width)
    add_rect(slide, Inches(0), Inches(6.45), SLIDE_W, Inches(1.05), fill=GOLD)
    add_text(slide, Inches(0), Inches(6.60), SLIDE_W, Inches(0.55),
             "Your next campaign is one prompt away.",
             font_size=28, color=NAVY, bold=True, align=PP_ALIGN.CENTER)

    add_notes(slide, NOTES_7)


# ─────────────────────────────────────────────────────────────────────────────
# Speaker notes (full prose from 04-slides.md)
# ─────────────────────────────────────────────────────────────────────────────

NOTES_0 = """\
[Cover slide — no verbal content needed. Pause 5–10 seconds to let the title land, then begin.]

Six sections: Product Strategy, Competitive Landscape, Benefits and Revenue, Vision and Roadmap,
Execution Strategy, and Adoption KPIs. Each slide carries a gold section label in the top-left
so the audience always knows which section they're in."""

NOTES_1 = """\
Marketers at our enterprise customers spend forty to eighty hours on every multi-channel campaign — building cohorts, writing variant copy, configuring A/B tests, then babysitting budget shifts across platforms. That's the problem we're solving.

Marketforce has spent a decade as a best-in-class creation tool — the place marketers go to build campaigns. The strategic shift in front of us is to become the autonomous operating layer — the place where marketers state objectives and the platform runs them. The Agentic Campaign Orchestrator is the embodiment of that shift, not a feature on top of it.

The bet: an agent that takes objectives, not tickets. The reason this is possible now and wasn't two years ago is the convergence of agentic LLMs with the maturity of real-time channel performance APIs — Meta, Google, the email platforms, SMS gateways. That stack is finally good enough to close the loop.

Tagline I'll come back to: your next campaign is one prompt away."""

NOTES_2 = """\
The vision in one line: move marketing from campaigns-as-projects to campaigns-as-objectives.

Four users — two operators, two approvers. That split is the key design choice on this slide.

Growth Marketer is the primary user — every product tradeoff resolves in their favor. They see the full brief, the cohort logic, the variant library, the channel split, the budget allocation. Content Creator is the power user — they log the most platform hours and finally get closed-loop feedback on which copy actually moved budget, not just which copy got clicks.

Legal and CMO are approvers. Here's the point: today, getting Legal sign-off on copy and CMO budget authorization is a two-day back-and-forth. The Orchestrator collapses that to one decision each. Legal sees exactly the flagged items — four lines, one button. CMO sees the budget ask, the projected return, and one authorize button. They are not asked to understand the campaign. They are asked to make one decision.

The approval flow is the trust unlock. You can give Growth Marketers full autonomy on campaigns under, say, $5k. Above that — Legal reviews copy, CMO authorizes the spend. That's how you sell this to a CMO who's nervous about handing budget to an agent.

[Demo beat: run generate_brief.py and walk through the output including the APPROVAL ROUTING section at the end]

The demo shows both sides: the operator's full brief AND the approver's one-decision view."""

NOTES_3 = """\
I'll start with the wedge, then walk the comparison. Marketforce's defensible position: the only autonomous agent with channel-neutral budget authority, grounded in your first-party data and brand. Three pillars — each structurally hard for an incumbent to copy.

Channel-neutral budget control. Meta Advantage+ does brilliant in-channel optimization — within Meta. It will literally never move your spend off Meta, because Meta's revenue depends on you not doing that. Business-model lock-in, not a feature gap. Same constraint on every walled-garden ad platform.

First-party grounded generation. Standalone copy generators — Jasper, Copy.ai, Writer — have no audience data, no performance data, no brand context. Generic copy. Legacy clouds — Adobe, Salesforce Marketing Cloud — have all that data, but in disconnected modules with hand-offs between products. Neither closes the loop. Marketforce holds the data and the agent in one place.

Closed-loop on business objective. Every competitor optimizes a channel KPI — CTR, CPL, open rate. They can't optimize "500 enterprise demos at $40 CPD" because the objective spans channels and budgets they don't control. We can.

Insider One is the closest comparable — cross-channel, AI-driven. Our differentiator versus them: autonomous budget authority and the agent-owned closed loop. They orchestrate; we operate."""

NOTES_4 = """\
Four hypotheses. Two on operating leverage, two on revenue.

Throughput, twenty to forty times. The math: today's 40–80 hour campaign setup compresses to under 2 hours of human review. Same campaign volume with one marketer instead of four. Most defensible number — it's a math problem, not a forecast.

ROAS lift, fifteen to twenty-five percent. Two drivers. Ten to fifteen percent from real-time cross-channel reallocation — the floor grounded in Meta Advantage+'s published in-channel auto-optimization studies; cross-channel should be additive. Plus five to ten percent from variant volume enabling better creative discovery.

Enterprise churn, minus five to ten points annual for adopting accounts. First-party data and brand fine-tunes create real switching costs — once the agent is tuned to your brand and learning from your performance, leaving means losing that.

ARR expansion, seven to twelve percent in Year 1. Pricing assumes Orchestrator ships as a premium SKU at roughly 30–50% of base ACV, attached by about a quarter of enterprise accounts in the first year. Business case earning its own line item — not bundled-in dilution.

These are hypotheses. The MVP validates them. I'm willing to put numbers on the slide because the ROAS floor has external precedent."""

NOTES_5 = """\
Twelve-month roadmap. Four stages. Principle: each stage earns the right to the next. Trust is not declared, it's accumulated.

M0 (months 1–3): Objective-to-Brief. Agent produces the structured campaign brief — the thing on slide two — but the human runs the campaign. Zero production risk. What it proves: the agent's reasoning is actually good. Tech: LLM with retrieval over the customer's historical campaign data.

M1 (months 4–6): Email — agent-assisted. Agent deploys email and proposes within-channel reallocations — marketer reviews the weekly performance summary and approves before any reallocation fires. Email is the load-bearing choice. Why email: Marketforce owns the delivery infrastructure, brand-safety blast radius is contained, learning loop is fast. What it proves: agent recommendations actually beat human baseline.

M2 (months 7–9): Cross-channel reallocation. Add paid social and SMS. Agent proposes budget shifts across channels; marketer reviews a reallocation summary before each cycle approves. Human is always in the loop — the agent makes the review faster and the decision clearer, not optional. What it proves: the channel-neutral wedge works in practice.

M3 (months 10–12): Brand-grounded generation at scale. Fine-tune on customer brand voice and asset library. Brand fine-tuning dramatically reduces false positives in variant review — the human approval gate stays, but reviewers spend minutes instead of hours. What it proves: the first-party-data pillar, and that review time can be cut without cutting oversight.

Three top risks: brand safety, ad-account compliance, data privacy. Each mitigation maps to a stage gate. Brand safety: human reviews flagged items at every stage — automated eval shrinks the queue but never replaces the approval gate. Ad-account compliance: legal-and-partner review per channel before M2 launch. GDPR/CCPA: architected into M0, not retrofitted.

Cross-functional: Engineering and Data Science co-own the agent and the eval harness. Design owns the explain-and-override UX — the surface where users see reasoning and reverse decisions. Product Marketing owns the trust-curve narrative externally, because that adoption curve is the leading indicator of the entire bet."""

NOTES_6 = """\
Adoption KPIs. Metrics map to personas, and there's one headline KPI above all.

Growth Marketer is the primary adoption funnel: activation, weekly active orchestrations, retention. Standard product-led growth instrumentation.

Content Creator metrics are guardrails, not co-equal KPIs. Creator NPS and brand-violation rate need to stay flat or improve — if either degrades, the agent is losing the secondary user's trust, and we'd see that early.

CMO-facing metrics include ROAS lift versus control and budget-shift latency. But the headline KPI — above the fold — is percent of campaigns running autonomously over time. This is the trust curve. It is the leading indicator that the entire autonomous bet is working. If this curve climbs, we win. If it stalls at 20% — customers stay in co-pilot mode and never trust the agent with full autonomy — we have product debt to pay down.

Four levers to lower the trust barrier. Tunable safety rails — spend caps, approval gates, autonomy-tier toggles, per-campaign. Explain-and-override — agent shows reasoning for every budget shift and creative decision; users can reverse anything. Co-pilot mode for the first 90 days per customer, autonomy unlocking tier-by-tier as the customer earns trust. Quarterly agent performance review report, written for the CMO, summarizing what the agent did, what it caught, what it saved.

Closing line: your next campaign is one prompt away. The real case study is whether marketers actually let us."""


NOTES_7 = """\
[Closing beat — navigate to live demo]

That's the six-section case. Let me show you what all of this looks like in practice.

[Switch to terminal and run:]
python3 prototype/generate_brief.py "Generate 500 enterprise demo requests from tech vertical, $20k budget"

The brief the agent generates in ~30 seconds is the Objective-to-Brief artifact from Stage M0 of
the roadmap — reasoning made visible and reversible.

That's the bet: your next campaign is one prompt away.

[Open for Q&A]"""


# ─────────────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screenshot", default="slide-data/Slide2-screenshot-marketforce.png",
                        help="Path to Lovable prototype screenshot for Slide 2")
    parser.add_argument("--out", default="Marketforce-ACO-Deck.pptx",
                        help="Output pptx filename")
    args = parser.parse_args()

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    slide_0_intro(prs)
    slide_1_shift(prs)
    slide_2_product(prs, screenshot_path=args.screenshot)
    slide_3_wedge(prs)
    slide_4_economics(prs)
    slide_5_roadmap(prs)
    slide_6_adoption(prs)
    slide_7_closing(prs)

    out_path = Path(args.out)
    prs.save(out_path)
    print(f"Wrote {out_path.resolve()}  ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
