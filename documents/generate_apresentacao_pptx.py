#!/usr/bin/env python3
"""Gera apresentacao-onboarding-arenacash.pptx a partir do conteúdo definido."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUT = Path(__file__).parent / "apresentacao-onboarding-arenacash.pptx"

RED = RGBColor(0xFF, 0x49, 0x4C)
BLACK = RGBColor(0x0A, 0x0A, 0x0A)
GRAY = RGBColor(0x66, 0x66, 0x66)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xF5, 0xF5, 0xF5)


def set_run(run, *, size=18, bold=False, color=BLACK, font_name="Arial"):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color


def add_textbox(slide, left, top, width, height, text, *, size=18, bold=False, color=BLACK, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    set_run(run, size=size, bold=bold, color=color)
    return box


def add_bullets(slide, left, top, width, height, items, *, size=16, color=BLACK):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = 0
        p.space_after = Pt(8)
        run = p.add_run()
        run.text = item
        set_run(run, size=size, color=color)
    return box


def add_accent_bar(slide):
    slide.shapes.add_shape(
        1, Inches(0), Inches(0), Inches(0.12), Inches(7.5)
    ).fill.solid()
    slide.shapes[-1].fill.fore_color.rgb = RED
    slide.shapes[-1].line.fill.background()


def add_message(slide, message):
    add_textbox(
        slide,
        Inches(0.7),
        Inches(1.05),
        Inches(8.6),
        Inches(0.55),
        message,
        size=13,
        color=RED,
        bold=True,
    )


def add_title(slide, title):
    add_textbox(
        slide,
        Inches(0.7),
        Inches(1.65),
        Inches(8.6),
        Inches(0.9),
        title,
        size=28,
        bold=True,
        color=BLACK,
    )


def build():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1 — Capa
    s1 = prs.slides.add_slide(blank)
    add_accent_bar(s1)
    add_textbox(
        s1,
        Inches(0.7),
        Inches(2.0),
        Inches(8.6),
        Inches(1.2),
        "Onboarding & Ativação — Arena Cash",
        size=34,
        bold=True,
        color=BLACK,
    )
    add_textbox(
        s1,
        Inches(0.7),
        Inches(3.2),
        Inches(8.6),
        Inches(0.5),
        "Análise Q1 → Q2 2026",
        size=20,
        color=GRAY,
    )
    add_textbox(
        s1,
        Inches(0.7),
        Inches(4.0),
        Inches(8.6),
        Inches(0.4),
        "PM · squad Onboarding & Ativação · Março/2026",
        size=14,
        color=GRAY,
    )
    add_textbox(
        s1,
        Inches(0.7),
        Inches(5.6),
        Inches(8.6),
        Inches(0.5),
        "O Q2 começa com um problema claro no meio do funil.",
        size=16,
        bold=True,
        color=RED,
    )

    # Slide 2 — Agenda
    s2 = prs.slides.add_slide(blank)
    add_accent_bar(s2)
    add_message(s2, "Hoje vamos do contexto à ação.")
    add_title(s2, "Agenda")
    add_bullets(
        s2,
        Inches(0.9),
        Inches(2.7),
        Inches(8.2),
        Inches(3.5),
        [
            "Contexto do Q1",
            "O que os dados mostram",
            "Próximos passos pro Q2",
            "Perguntas",
        ],
        size=20,
    )

    # Slide 3 — Contexto
    s3 = prs.slides.add_slide(blank)
    add_accent_bar(s3)
    add_message(s3, "Signups cresceram, mas a ativação não acompanhou.")
    add_title(s3, "Contexto")
    add_bullets(
        s3,
        Inches(0.9),
        Inches(2.7),
        Inches(8.2),
        Inches(3.8),
        [
            "Meta Q1: 60 mil signups → 78 mil (+30%)",
            "Aposta Q2 da Ivy: ativação volta para 40%",
            "Problema não é aquisição — é pós-signup",
            "Squad: Onboarding & Ativação (plano Free ≈ 92% dos cadastros)",
        ],
        size=18,
    )

    # Slide 4 — Resultado da análise
    s4 = prs.slides.add_slide(blank)
    add_accent_bar(s4)
    add_message(s4, "Ativação Free caiu de 35% para 22% — o funil está furado no meio.")
    add_title(s4, "Resultado da análise")
    add_bullets(
        s4,
        Inches(0.9),
        Inches(2.7),
        Inches(8.2),
        Inches(4.2),
        [
            "Ativação Free: 35,3% (out–dez) → 22% (mar) = −13 p.p.",
            "78% dos cadastros Free em março não fazem a 1ª aplicação em 30 dias",
            "Gap Free vs Pro: 22% vs 47% (25 p.p.)",
            "Sinais correlatos: NPS 50→38 · tickets +64% · churn 4,3%→7,0%",
            "Dois degraus: jan (32%) → fev/W06 (27%) → mar (22%)",
        ],
        size=16,
    )

    # Slide 5 — Próximos passos
    s5 = prs.slides.add_slide(blank)
    add_accent_bar(s5)
    add_message(s5, 'Focar em "1ª aplicação em 7 dias" antes de escalar aquisição.')
    add_title(s5, "Próximos passos")

    rows, cols = 2, 4
    table_shape = s5.shapes.add_table(rows, cols, Inches(0.7), Inches(2.55), Inches(8.6), Inches(0.85))
    table = table_shape.table
    headers = ["Meta", "Hoje", "Abr", "Q2"]
    values = ["Ativação Free (30d)", "22%", "30%", "40%"]
    for c, text in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = text
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLACK
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.runs[0] if p.runs else p.add_run()
        run.text = text
        set_run(run, size=12, bold=True, color=WHITE)
    for c, text in enumerate(values):
        cell = table.cell(1, c)
        cell.text = text
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.runs[0] if p.runs else p.add_run()
        run.text = text
        set_run(run, size=12, bold=(c > 0), color=BLACK if c == 0 else RED)

    add_bullets(
        s5,
        Inches(0.9),
        Inches(3.6),
        Inches(8.2),
        Inches(3.2),
        [
            "Semanas 1–2: mapear drop-off na semana 1 (cohorts W06 vs W10–W13)",
            "Semanas 2–4: PRD + protótipo — fluxo guiado até 1ª aplicação (ex.: R$50 renda fixa)",
            "Guardrails: churn ≤ 5% · tickets ≤ ~180/sem",
            "Pedidos: 1 sprint eng dedicado · pausar canais com ativação < 20%",
        ],
        size=14,
    )

    # Slide 6 — Agradecimento
    s6 = prs.slides.add_slide(blank)
    add_accent_bar(s6)
    add_textbox(
        s6,
        Inches(0.7),
        Inches(2.4),
        Inches(8.6),
        Inches(1.0),
        "Obrigado.",
        size=44,
        bold=True,
        color=BLACK,
        align=PP_ALIGN.CENTER,
    )
    add_textbox(
        s6,
        Inches(0.7),
        Inches(3.5),
        Inches(8.6),
        Inches(0.5),
        "Dados claros, hipótese testável, entrega rápida.",
        size=16,
        bold=True,
        color=RED,
        align=PP_ALIGN.CENTER,
    )
    add_textbox(
        s6,
        Inches(1.0),
        Inches(4.4),
        Inches(8.0),
        Inches(1.2),
        "Próximo passo: review semana 2 com Ivy/Paulo — hipótese, números e protótipo.\n\nContato: Slack · squad Onboarding & Ativação",
        size=15,
        color=GRAY,
        align=PP_ALIGN.CENTER,
    )

    prs.save(OUT)
    print(f"Gerado: {OUT}")


if __name__ == "__main__":
    build()
