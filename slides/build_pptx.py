#!/usr/bin/env python3
"""Gera apresentação Arena Cash (6 slides) — paleta Coral."""

from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Coral design tokens
CORAL = RGBColor(0xE8, 0x5D, 0x5D)
CORAL_DARK = RGBColor(0xD4, 0x4A, 0x4A)
CREAM = RGBColor(0xF5, 0xF0, 0xE8)
BLACK = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x6B, 0x6B, 0x6B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

FONT_DISPLAY = "Arial Black"
FONT_BODY = "Calibri"

SW = Inches(13.333)
SH = Inches(7.5)
MARGIN = Inches(0.55)


def add_rect(slide, left, top, width, height, fill_rgb, line_rgb=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    if line_rgb is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line_rgb
        shape.line.width = Pt(1)
    return shape


def set_text(
    shape,
    text,
    *,
    size=14,
    bold=False,
    color=BLACK,
    align=PP_ALIGN.LEFT,
    font=FONT_BODY,
    anchor=MSO_ANCHOR.TOP,
):
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = font
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return tf


def add_label_block(slide, left, top, width, height, label, value, label_color=GRAY, value_color=BLACK):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.clear()
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Pt(0)
    p0 = tf.paragraphs[0]
    p0.text = label
    p0.font.name = FONT_BODY
    p0.font.size = Pt(9)
    p0.font.bold = True
    p0.font.color.rgb = label_color
    p1 = tf.add_paragraph()
    p1.text = value
    p1.font.name = FONT_DISPLAY
    p1.font.size = Pt(28)
    p1.font.color.rgb = value_color
    p1.space_before = Pt(4)


def slide_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SW, Inches(2.4), CORAL)
    add_rect(slide, 0, Inches(2.4), SW, SH - Inches(2.4), CREAM)

    brand = slide.shapes.add_textbox(MARGIN, Inches(0.45), Inches(4), Inches(0.4))
    set_text(brand, "ARENA CASH", size=11, bold=True, color=BLACK, font=FONT_BODY)

    title = slide.shapes.add_textbox(MARGIN, Inches(2.85), Inches(10), Inches(2.2))
    tf = title.text_frame
    tf.clear()
    for i, line in enumerate(["ANÁLISE DE", "ONBOARDING", "Q1 → Q2 2026"]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.name = FONT_DISPLAY
        p.font.size = Pt(54)
        p.font.color.rgb = BLACK
        p.line_spacing = 0.9

    add_rect(slide, MARGIN, Inches(5.35), Inches(11.5), Pt(3), BLACK)

    add_label_block(
        slide, MARGIN, Inches(5.75), Inches(3.5), Inches(1.2),
        "SQUAD", "ONBOARDING", GRAY, BLACK,
    )
    add_label_block(
        slide, Inches(9.2), Inches(5.75), Inches(3.5), Inches(1.2),
        "REVIEW IVY / PAULO", "MAR 2026", GRAY, BLACK,
    )


def slide_diagnosis(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SW, SH, CREAM)

    lbl = slide.shapes.add_textbox(MARGIN, Inches(0.65), Inches(5), Inches(0.35))
    set_text(lbl, "01 / DIAGNÓSTICO", size=11, bold=True, color=CORAL, font=FONT_BODY)

    stmt = slide.shapes.add_textbox(MARGIN, Inches(1.15), Inches(11.8), Inches(2.4))
    set_text(
        stmt,
        "A QUEBRA ESTÁ NO MEIO DO FUNIL — NÃO NA AQUISIÇÃO",
        size=40,
        color=BLACK,
        font=FONT_DISPLAY,
    )

    body = slide.shapes.add_textbox(MARGIN, Inches(3.85), Inches(9.5), Inches(2.2))
    set_text(
        body,
        "Signups superaram a meta no Q1 (+30%), mas 76 em cada 100 cadastros Free não fazem "
        "a primeira aplicação em 30 dias. Estamos enchendo o topo do funil e perdendo usuários "
        "antes da ativação.",
        size=16,
        color=GRAY,
    )

    add_rect(slide, MARGIN, Inches(6.55), Inches(1.1), Pt(5), CORAL)


def slide_signals(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, Inches(5.2), SH, CORAL)
    add_rect(slide, Inches(5.2), 0, SW - Inches(5.2), SH, BLACK)

    num = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(4), Inches(1.8))
    set_text(num, "02", size=120, color=RGBColor(0x33, 0x33, 0x33), font=FONT_DISPLAY)

    col_title = slide.shapes.add_textbox(Inches(0.5), Inches(4.8), Inches(4.2), Inches(1.8))
    set_text(col_title, "SINAIS\nDO FUNIL", size=36, color=BLACK, font=FONT_DISPLAY)

    items = [
        ("ATIVAÇÃO FREE", "Caiu de 35% (dez/25) para 22% (mar/26) — queda estrutural de 13 p.p."),
        ("FREE VS. PRO", "Gap de 25 p.p. em março: Free 22% vs. Pro 47%. O gargalo é pós-signup do Free."),
        ("SINAIS CORRELATOS", "NPS 50→38 · Tickets +175% · Churn semanal 4,2%→7,0%. Padrão de abandono pós-cadastro."),
    ]
    y = Inches(1.1)
    for label, desc in items:
        box = slide.shapes.add_textbox(Inches(5.65), y, Inches(7.1), Inches(1.55))
        tf = box.text_frame
        tf.clear()
        tf.margin_left = Pt(0)
        p0 = tf.paragraphs[0]
        p0.text = label
        p0.font.name = FONT_BODY
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = CORAL
        p1 = tf.add_paragraph()
        p1.text = desc
        p1.font.name = FONT_BODY
        p1.font.size = Pt(15)
        p1.font.color.rgb = CREAM
        p1.space_before = Pt(6)
        y += Inches(1.75)


def slide_chart(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SW, SH, CREAM)

    lbl = slide.shapes.add_textbox(MARGIN, Inches(0.55), Inches(4), Inches(0.3))
    set_text(lbl, "03 / MÉTRICA CRÍTICA", size=11, bold=True, color=CORAL, font=FONT_BODY)

    title = slide.shapes.add_textbox(MARGIN, Inches(0.95), Inches(7), Inches(0.9))
    set_text(title, "ATIVAÇÃO FREE", size=44, color=BLACK, font=FONT_DISPLAY)

    stat = slide.shapes.add_textbox(Inches(9.5), Inches(0.75), Inches(3.2), Inches(1.2))
    tf = stat.text_frame
    tf.clear()
    p0 = tf.paragraphs[0]
    p0.text = "−13 p.p."
    p0.font.name = FONT_DISPLAY
    p0.font.size = Pt(52)
    p0.font.color.rgb = CORAL
    p0.alignment = PP_ALIGN.RIGHT
    p1 = tf.add_paragraph()
    p1.text = "vs. baseline"
    p1.font.size = Pt(10)
    p1.font.color.rgb = GRAY
    p1.alignment = PP_ALIGN.RIGHT

    chart_data = CategoryChartData()
    chart_data.categories = ["Dez/25", "Jan/26", "Fev/26", "Mar/26"]
    chart_data.add_series("Ativação Free (%)", (35, 32, 27, 22))
    chart_data.add_series("Meta Q2 (%)", (40, 40, 40, 40))

    chart_shape = slide.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED,
        MARGIN,
        Inches(2.05),
        Inches(7.4),
        Inches(4.85),
        chart_data,
    )
    chart = chart_shape.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.TOP
    chart.legend.include_in_layout = False
    plot = chart.plots[0]
    series_colors = [CORAL, BLACK]
    for idx, series in enumerate(plot.series):
        series.format.fill.solid()
        series.format.fill.fore_color.rgb = series_colors[idx]

    stats = [
        ("22%", "Real mar/26 (W10–W13)"),
        ("40%", "Meta Q2 (memo Ivy)"),
        ("78%", "Signups Free sem ativar"),
    ]
    y = Inches(2.2)
    for val, lab in stats:
        add_rect(slide, Inches(8.35), y, Inches(4.45), Inches(1.35), WHITE)
        inner = slide.shapes.add_textbox(Inches(8.55), y + Inches(0.15), Inches(4.1), Inches(1.05))
        tf = inner.text_frame
        tf.clear()
        p0 = tf.paragraphs[0]
        p0.text = val
        p0.font.name = FONT_DISPLAY
        p0.font.size = Pt(32)
        p0.font.color.rgb = BLACK
        p1 = tf.add_paragraph()
        p1.text = lab
        p1.font.size = Pt(11)
        p1.font.color.rgb = GRAY
        p1.space_before = Pt(4)
        # coral left accent
        add_rect(slide, Inches(8.35), y, Pt(5), Inches(1.35), CORAL)
        y += Inches(1.55)


def slide_opportunity(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SW, Inches(5.35), CORAL_DARK)
    add_rect(slide, 0, Inches(5.35), SW, Inches(2.15), CREAM)

    hero = slide.shapes.add_textbox(Inches(0), Inches(1.2), SW, Inches(2.5))
    set_text(hero, "+69", size=140, color=BLACK, font=FONT_DISPLAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    bar_title = slide.shapes.add_textbox(MARGIN, Inches(5.55), Inches(7.5), Inches(0.8))
    set_text(bar_title, "PRIMEIRAS APLICAÇÕES / SEMANA", size=32, color=BLACK, font=FONT_DISPLAY)

    meta = slide.shapes.add_textbox(Inches(7.8), Inches(5.55), Inches(4.9), Inches(1.5))
    tf = meta.text_frame
    tf.clear()
    for i, line in enumerate([
        "Por cada p.p. de ativação recuperado",
        "~6,9 mil signups Free/semana em março",
    ]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = GRAY
        p.alignment = PP_ALIGN.RIGHT


def slide_action(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, 0, 0, SW, SH, CREAM)

    title = slide.shapes.add_textbox(MARGIN, Inches(0.55), Inches(10), Inches(0.85))
    set_text(title, "PLANO DE AÇÃO", size=44, color=BLACK, font=FONT_DISPLAY)

    sub = slide.shapes.add_textbox(MARGIN, Inches(1.35), Inches(11), Inches(0.4))
    set_text(
        sub,
        "Primeira aplicação em 7 dias · meta intermediária 30% até abril",
        size=12,
        color=GRAY,
    )

    cards = [
        ("A", "DIAGNOSTICAR",
         "Cruzar cohorts W06 vs. W10–W13 e mapear drop-off entre cadastro e escolha do primeiro produto.",
         "S1–2"),
        ("B", "REDESENHAR",
         "PRD enxuta + protótipo: fluxo guiado até primeira aplicação mínima (ex.: R$50 renda fixa).",
         "S2–4"),
        ("C", "PROTEGER",
         "Não escalar aquisição até ativação ≥30% por 4 semanas. Pausar canais com ativação <20%.",
         "30%"),
    ]
    col_w = Inches(3.85)
    gap = Inches(0.35)
    x0 = MARGIN
    top = Inches(2.05)
    card_h = Inches(4.85)

    for i, (icon, card_title, card_text, card_stat) in enumerate(cards):
        x = x0 + i * (col_w + gap)
        add_rect(slide, x, top, col_w, card_h, WHITE)
        add_rect(slide, x, top, col_w, Pt(6), CORAL)

        add_rect(slide, x + Inches(0.25), top + Inches(0.35), Inches(0.55), Inches(0.55), CORAL)
        icon_box = slide.shapes.add_textbox(
            x + Inches(0.25), top + Inches(0.35), Inches(0.55), Inches(0.55),
        )
        set_text(icon_box, icon, size=22, bold=True, color=WHITE, font=FONT_DISPLAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

        tbox = slide.shapes.add_textbox(x + Inches(0.25), top + Inches(1.05), col_w - Inches(0.5), Inches(3.2))
        tf = tbox.text_frame
        tf.clear()
        p0 = tf.paragraphs[0]
        p0.text = card_title
        p0.font.name = FONT_DISPLAY
        p0.font.size = Pt(22)
        p0.font.color.rgb = BLACK
        p1 = tf.add_paragraph()
        p1.text = card_text
        p1.font.name = FONT_BODY
        p1.font.size = Pt(13)
        p1.font.color.rgb = GRAY
        p1.space_before = Pt(10)
        p2 = tf.add_paragraph()
        p2.text = card_stat
        p2.font.name = FONT_DISPLAY
        p2.font.size = Pt(36)
        p2.font.color.rgb = CORAL
        p2.space_before = Pt(18)


def main():
    prs = Presentation()
    prs.slide_width = SW
    prs.slide_height = SH
    prs.core_properties.title = "Onboarding Arena Cash — Q1→Q2 2026"
    prs.core_properties.author = "Squad Onboarding & Ativação"

    slide_cover(prs)
    slide_diagnosis(prs)
    slide_signals(prs)
    slide_chart(prs)
    slide_opportunity(prs)
    slide_action(prs)

    out = Path(__file__).resolve().parent / "apresentacao-onboarding-arenacash.pptx"
    prs.save(out)
    print(f"Saved: {out}")


if __name__ == "__main__":
    main()
