#!/usr/bin/env python3
"""Gerador Vetorial do Guia 'AI FDE em 20 Páginas' (Edição PT-BR • HeavyScan).

Renderiza as 20 páginas traduzidas em alta precisão vetorial (612 x 816 pts,
proporção original 3:4), incluindo os 20 fluxogramas técnicos e a identidade
visual HeavyScan.
"""

import argparse
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

from src.diagrams import BG_PAGE, DARK, MUTED, ORANGE, WHITE, draw_heavyscan_logo, draw_page_diagram
from src.pages_data import PAGES

PAGE_W = 612.0
PAGE_H = 816.0
MARGIN_X = 36.0
CONTENT_W = PAGE_W - 2 * MARGIN_X

FONT_PATHS = [
    (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ),
    (
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ),
]


def register_fonts() -> None:
    for reg_path, bold_path in FONT_PATHS:
        if os.path.exists(reg_path) and os.path.exists(bold_path):
            pdfmetrics.registerFont(TTFont("Sans", reg_path))
            pdfmetrics.registerFont(TTFont("SansBold", bold_path))
            pdfmetrics.registerFontFamily("SansFamily", normal="Sans", bold="SansBold")
            return
    raise FileNotFoundError(
        "Fontes TrueType UTF-8 não encontradas (esperado DejaVuSans ou LiberationSans)."
    )


def format_inline_code(text: str) -> str:
    """Escapa XML e destaca termos entre crases caso existam."""
    escaped = escape(text)
    if "`" not in escaped:
        return escaped
    parts = escaped.split("`")
    out = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            out.append(f'<font name="SansBold" color="#1F2937">{part}</font>')
        else:
            out.append(part)
    return "".join(out)


def render_header(c: canvas.Canvas, page: dict) -> float:
    """Renderiza o cabeçalho com badge laranja AI FDE, título e marca HeavyScan."""
    top_y = PAGE_H - 28.0

    # Marca HeavyScan discreta e elegante no canto superior direito
    logo_w = 27.0
    logo_x = PAGE_W - MARGIN_X - logo_w
    logo_y = top_y - 19.0
    draw_heavyscan_logo(c, logo_x, logo_y, logo_w)
    c.setFillColor(HexColor("#0B1220"))
    c.setFont("SansBold", 7.4)
    c.drawRightString(logo_x - 5.0, logo_y + 10.0, "HEAVYSCAN")
    c.setFillColor(MUTED)
    c.setFont("Sans", 6.5)
    c.drawRightString(logo_x - 5.0, logo_y + 2.2, "EDIÇÃO PT-BR")

    # Badge laranja "AI FDE"
    badge_text = "AI FDE"
    c.setFont("SansBold", 15.5)
    bw = pdfmetrics.stringWidth(badge_text, "SansBold", 15.5) + 14.0
    bh = 23.0
    bx = MARGIN_X
    by = top_y - bh + 2.0
    c.setFillColor(ORANGE)
    c.roundRect(bx, by, bw, bh, 4.5, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.drawString(bx + 7.0, by + 5.8, badge_text)

    # Título principal ao lado do badge (auto-ajuste de fonte se for longo)
    title_str = page["title"]
    avail_title_w = (logo_x - 62.0) - (bx + bw + 8.0)
    title_fs = 16.5
    while title_fs > 11.5 and pdfmetrics.stringWidth(title_str, "Sans", title_fs) > avail_title_w:
        title_fs -= 0.5
    c.setFillColor(DARK)
    c.setFont("Sans", title_fs)
    c.drawString(bx + bw + 8.0, by + 5.8, title_str)

    # Subtítulo da Parte
    part_y = by - 14.0
    c.setFillColor(HexColor("#6B7280"))
    c.setFont("SansBold", 8.2)
    c.drawString(MARGIN_X, part_y, page["part"].upper())

    # Linha divisória sutil
    div_y = part_y - 6.5
    c.setStrokeColor(HexColor("#E5E7EB"))
    c.setLineWidth(0.8)
    c.line(MARGIN_X, div_y, PAGE_W - MARGIN_X, div_y)

    return div_y - 8.0


def measure_sections(sections: list, font_size: float, leading: float, sec_gap: float, head_fs: float) -> float:
    bullet_style = ParagraphStyle(
        "BulletMeasure",
        fontName="Sans",
        fontSize=font_size,
        leading=leading,
        textColor=DARK,
    )
    bullet_w = CONTENT_W - 12.0
    total_h = 0.0
    for idx, sec in enumerate(sections):
        total_h += head_fs + 3.5
        for b in sec["bullets"]:
            p = Paragraph(format_inline_code(b), bullet_style)
            _, h = p.wrap(bullet_w, 500)
            total_h += h + 1.8
        if idx < len(sections) - 1:
            total_h += sec_gap
    return total_h


def render_sections(c: canvas.Canvas, sections: list, y_start: float, y_min: float) -> float:
    """Renderiza as 5 seções calibrando automaticamente tipografia para caber com folga."""
    avail_h = y_start - y_min
    presets = [
        (9.3, 12.6, 10.5, 11.8),
        (9.0, 12.2, 9.0, 11.5),
        (8.7, 11.7, 7.8, 11.2),
        (8.4, 11.2, 6.5, 10.8),
        (8.0, 10.5, 5.2, 10.4),
        (7.6, 9.9, 4.0, 9.9),
    ]
    chosen = presets[-1]
    for preset in presets:
        if measure_sections(sections, *preset) <= avail_h:
            chosen = preset
            break

    font_size, leading, sec_gap, head_fs = chosen
    bullet_style = ParagraphStyle(
        "BulletRender",
        fontName="Sans",
        fontSize=font_size,
        leading=leading,
        textColor=HexColor("#1F2937"),
    )
    bullet_w = CONTENT_W - 12.0
    y = y_start

    for idx, sec in enumerate(sections):
        c.setFillColor(DARK)
        c.setFont("SansBold", head_fs)
        c.drawString(MARGIN_X, y - head_fs + 1.5, sec["heading"])
        y -= head_fs + 3.5

        for b in sec["bullets"]:
            p = Paragraph(format_inline_code(b), bullet_style)
            _, h = p.wrap(bullet_w, 500)
            # Marcador redondo
            c.setFillColor(DARK)
            c.setFont("SansBold", font_size)
            c.drawString(MARGIN_X + 1.0, y - font_size + 0.8, "•")
            p.drawOn(c, MARGIN_X + 11.5, y - h + 1.5)
            y -= h + 1.8

        if idx < len(sections) - 1:
            y -= sec_gap

    return y


def render_footer_and_next(c: canvas.Canvas, page: dict) -> float:
    """Renderiza o rodapé oficial com a logo HeavyScan e a linha PRÓXIMO acima dele.

    Retorna o limite inferior disponível para a área do diagrama.
    """
    footer_y = 18.0
    logo_w = 31.0
    logo_h = draw_heavyscan_logo(c, MARGIN_X, footer_y, logo_w)

    # Texto institucional ao lado da logo HeavyScan
    tx = MARGIN_X + logo_w + 8.0
    c.setFillColor(DARK)
    c.setFont("SansBold", 8.4)
    c.drawString(tx, footer_y + 11.0, "HeavyScan  •  AI FDE em 20 páginas")
    c.setFillColor(MUTED)
    c.setFont("Sans", 7.4)
    c.drawString(tx, footer_y + 2.0, "Tradução Técnica PT-BR  |  github.com/heavyscan")

    # Paginação à direita
    c.setFillColor(MUTED)
    c.setFont("SansBold", 8.6)
    c.drawRightString(PAGE_W - MARGIN_X, footer_y + 6.5, f"{page['num']:02d} / 20")

    # Linha divisória acima do rodapé
    sep_y = footer_y + logo_h + 6.5
    c.setStrokeColor(HexColor("#E5E7EB"))
    c.setLineWidth(0.8)
    c.line(MARGIN_X, sep_y, PAGE_W - MARGIN_X, sep_y)

    # Bloco PRÓXIMO XX:
    next_style = ParagraphStyle(
        "NextTeaser",
        fontName="Sans",
        fontSize=8.3,
        leading=10.8,
        textColor=DARK,
    )
    nl = escape(page["next_label"])
    nt = format_inline_code(page["next_text"])
    p_next = Paragraph(f'<font name="SansBold">{nl}</font> {nt}', next_style)
    _, nh = p_next.wrap(CONTENT_W, 80)
    next_y = sep_y + 6.0
    p_next.drawOn(c, MARGIN_X, next_y)

    diag_bottom = next_y + nh + 7.0
    # Linha sutil separando o diagrama do texto/rodapé
    return diag_bottom


def build_pdf(output_path: str) -> None:
    register_fonts()
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    c = canvas.Canvas(output_path, pagesize=(PAGE_W, PAGE_H))
    c.setTitle("AI FDE em 20 Páginas — Edição PT-BR (HeavyScan)")
    c.setAuthor("HeavyScan (@heavyscan)")
    c.setSubject("Guia Técnico Forward-Deployed Engineer de IA em 20 Páginas (PT-BR)")
    c.setCreator("HeavyScan Vector PDF Generator (ReportLab)")

    if len(PAGES) != 20:
        raise ValueError(f"Esperadas exatamente 20 páginas em PAGES, encontrado: {len(PAGES)}")

    for page in PAGES:
        # Fundo off-white editorial
        c.setFillColor(BG_PAGE)
        c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

        y_after_header = render_header(c, page)
        diag_bottom = render_footer_and_next(c, page)

        # Reserva banda dedicada de ~138 pts para o diagrama técnico
        diag_height = 138.0
        diag_top = diag_bottom + diag_height

        # Linha divisória leve antes do diagrama
        y_sections_min = diag_top + 6.0
        render_sections(c, page["sections"], y_after_header, y_sections_min)

        c.setStrokeColor(HexColor("#E5E7EB"))
        c.setLineWidth(0.7)
        c.line(MARGIN_X, diag_top + 2.0, PAGE_W - MARGIN_X, diag_top + 2.0)

        draw_page_diagram(c, page["num"], page["diagram"], diag_top, diag_bottom, PAGE_W)
        c.showPage()

    c.save()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gera o PDF vetorial traduzido 'AI FDE em 20 Páginas' com a logo HeavyScan."
    )
    parser.add_argument(
        "-o",
        "--output",
        default="AI-FDE-em-20-Paginas-PTBR.pdf",
        help="Caminho do arquivo PDF de saída (padrão: AI-FDE-em-20-Paginas-PTBR.pdf)",
    )
    args = parser.parse_args()
    build_pdf(args.output)
    size_kb = os.path.getsize(args.output) / 1024.0
    print(f"[OK] PDF gerado com sucesso: {args.output} ({len(PAGES)} páginas, {size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
