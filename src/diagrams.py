"""HeavyScan AI FDE PDF Vector Graphics & Diagrams Module.

Draws the HeavyScan dot-matrix vector logo and all 20 technical flowcharts
using pure ReportLab vector primitives.
"""

from reportlab.lib.colors import Color, HexColor
from reportlab.pdfbase import pdfmetrics

ORANGE = HexColor("#EE5E1A")
DARK = HexColor("#141414")
MUTED = HexColor("#6B7280")
WHITE = HexColor("#FFFFFF")
BG_PAGE = HexColor("#FAFAFA")
BOX_BORDER = HexColor("#1E1E1E")
CONTAINER_BG = HexColor("#F3F4F6")
CONTAINER_BORDER = HexColor("#9CA3AF")

HS_BG = HexColor("#0B1220")
HS_STROKE = HexColor("#1E293B")
HS_GREEN = (0x39 / 255.0, 0xD3 / 255.0, 0x53 / 255.0)
HS_CYAN = (0x38 / 255.0, 0xBD / 255.0, 0xF8 / 255.0)

# Exact dot-matrix coordinates from heavyscan-logo.svg (viewBox 0 0 180 120, translate(-752, -96))
_HS_CELLS_RAW = [
    # Letter H
    (770, 112), (822, 112),
    (770, 125), (822, 125),
    (770, 138), (822, 138),
    (770, 151), (822, 151),
    (770, 164), (822, 164),
    (770, 177), (822, 177),
    (770, 190), (822, 190),
    (783, 151), (796, 151), (809, 151),
    # Letter S
    (861, 112), (874, 112), (887, 112), (900, 112),
    (848, 125),
    (848, 138),
    (861, 151), (874, 151), (887, 151),
    (900, 164),
    (900, 177),
    (848, 190), (861, 190), (874, 190), (887, 190),
]


def _interp_hs_color(t: float) -> Color:
    t = max(0.0, min(1.0, t))
    r = HS_GREEN[0] + (HS_CYAN[0] - HS_GREEN[0]) * t
    g = HS_GREEN[1] + (HS_CYAN[1] - HS_GREEN[1]) * t
    b = HS_GREEN[2] + (HS_CYAN[2] - HS_GREEN[2]) * t
    return Color(r, g, b)


def draw_heavyscan_logo(c, x: float, y: float, width: float) -> float:
    """Draw the official HeavyScan HS vector badge at (x, y) bottom-left.

    Aspect ratio is 180:120 (3:2). Returns the height drawn.
    """
    scale = width / 180.0
    height = 120.0 * scale

    c.saveState()
    c.translate(x, y)

    # Outer dark navy badge (SVG: x=3, y=3, w=174, h=114, rx=22)
    c.setFillColor(HS_BG)
    c.setStrokeColor(HS_STROKE)
    c.setLineWidth(3.0 * scale)
    c.roundRect(
        3.0 * scale,
        3.0 * scale,
        174.0 * scale,
        114.0 * scale,
        22.0 * scale,
        stroke=1,
        fill=1,
    )

    # Inner glowing border (SVG: x=7, y=7, w=166, h=106, rx=18)
    c.setStrokeColor(Color(HS_CYAN[0], HS_CYAN[1], HS_CYAN[2], alpha=0.40))
    c.setLineWidth(1.5 * scale)
    c.roundRect(
        7.0 * scale,
        7.0 * scale,
        166.0 * scale,
        106.0 * scale,
        18.0 * scale,
        stroke=1,
        fill=0,
    )

    # Dot-matrix H and S (SVG top-down y converted to ReportLab bottom-up y)
    for rx_raw, ry_raw in _HS_CELLS_RAW:
        svg_x = rx_raw - 752.0
        svg_y = ry_raw - 96.0
        rl_x = svg_x * scale
        rl_y = (120.0 - svg_y - 11.0) * scale

        # Linear gradient factor from top-left to bottom-right
        tx = (rx_raw - 770.0) / 130.0
        ty = (ry_raw - 112.0) / 78.0
        t = 0.55 * tx + 0.45 * ty

        # Subtle glow halo
        glow_col = _interp_hs_color(t)
        c.setFillColor(Color(glow_col.red, glow_col.green, glow_col.blue, alpha=0.18))
        pad = 1.4 * scale
        c.roundRect(
            rl_x - pad,
            rl_y - pad,
            11.0 * scale + 2 * pad,
            11.0 * scale + 2 * pad,
            3.0 * scale,
            stroke=0,
            fill=1,
        )

        # Crisp pixel cell
        c.setFillColor(glow_col)
        c.roundRect(
            rl_x,
            rl_y,
            11.0 * scale,
            11.0 * scale,
            2.2 * scale,
            stroke=0,
            fill=1,
        )

    c.restoreState()
    return height


def draw_box(
    c,
    cx: float,
    cy: float,
    w: float,
    h: float,
    text: str,
    orange: bool = False,
    font_reg: str = "Sans",
    font_bold: str = "SansBold",
    font_size: float = 8.4,
    subtext: str = None,
    dashed: bool = False,
):
    """Draw a centered rounded box at (cx, cy) with single or multi-line text."""
    x = cx - w / 2.0
    y = cy - h / 2.0
    c.saveState()
    if orange:
        c.setFillColor(ORANGE)
        c.setStrokeColor(ORANGE)
        c.setLineWidth(1.2)
    else:
        c.setFillColor(WHITE)
        c.setStrokeColor(BOX_BORDER)
        c.setLineWidth(1.15)
        if dashed:
            c.setDash(3, 2)

    c.roundRect(x, y, w, h, 5.5, stroke=1, fill=1)
    c.setDash()

    lines = text.split("\n")
    font = font_bold if orange else font_reg
    text_col = WHITE if orange else DARK

    if subtext:
        c.setFillColor(text_col)
        c.setFont(font_bold, font_size)
        c.drawCentredString(cx, cy + 3.2, lines[0])
        c.setFont(font_reg, font_size - 1.1)
        if not orange:
            c.setFillColor(MUTED)
        c.drawCentredString(cx, cy - 7.8, subtext)
    elif len(lines) == 1:
        c.setFillColor(text_col)
        c.setFont(font, font_size)
        c.drawCentredString(cx, cy - font_size * 0.34, lines[0])
    else:
        c.setFillColor(text_col)
        c.setFont(font, font_size)
        line_h = font_size + 2.2
        total_h = (len(lines) - 1) * line_h
        start_y = cy + total_h / 2.0 - font_size * 0.34
        for idx, ln in enumerate(lines):
            c.drawCentredString(cx, start_y - idx * line_h, ln)

    c.restoreState()


def draw_container(
    c,
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    font_bold: str = "SansBold",
    font_size: float = 7.8,
):
    """Draw a subtle outer grouping container with a top-left title."""
    c.saveState()
    c.setFillColor(CONTAINER_BG)
    c.setStrokeColor(CONTAINER_BORDER)
    c.setLineWidth(1.0)
    c.setDash(4, 2.5)
    c.roundRect(x, y, w, h, 7.0, stroke=1, fill=1)
    c.setDash()
    c.setFillColor(MUTED)
    c.setFont(font_bold, font_size)
    c.drawString(x + 8, y + h - 11.5, label)
    c.restoreState()


def draw_diamond(
    c,
    cx: float,
    cy: float,
    w: float,
    h: float,
    text: str,
    font_reg: str = "Sans",
    font_size: float = 7.5,
):
    """Draw a decision diamond centered at (cx, cy)."""
    c.saveState()
    p = c.beginPath()
    p.moveTo(cx, cy + h / 2.0)
    p.lineTo(cx + w / 2.0, cy)
    p.lineTo(cx, cy - h / 2.0)
    p.lineTo(cx - w / 2.0, cy)
    p.close()
    c.setFillColor(WHITE)
    c.setStrokeColor(BOX_BORDER)
    c.setLineWidth(1.15)
    c.drawPath(p, stroke=1, fill=1)

    c.setFillColor(DARK)
    c.setFont(font_reg, font_size)
    lines = text.split("\n")
    line_h = font_size + 1.6
    start_y = cy + ((len(lines) - 1) * line_h) / 2.0 - font_size * 0.32
    for i, ln in enumerate(lines):
        c.drawCentredString(cx, start_y - i * line_h, ln)
    c.restoreState()


def _arrowhead(c, x1: float, y1: float, x2: float, y2: float, size: float = 4.6, color=BOX_BORDER):
    import math

    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = ang + math.pi - 0.48
    a2 = ang - math.pi + 0.48
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2 + size * math.cos(a1), y2 + size * math.sin(a1))
    p.lineTo(x2 + size * math.cos(a2), y2 + size * math.sin(a2))
    p.close()
    c.setFillColor(color)
    c.drawPath(p, stroke=0, fill=1)


def draw_arrow(
    c,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    label: str = None,
    label_dy: float = 4.5,
    label_dx: float = 0.0,
    bidir: bool = False,
    dashed: bool = False,
    font_reg: str = "Sans",
    font_size: float = 7.2,
    color=BOX_BORDER,
):
    """Draw a straight arrow from (x1, y1) to (x2, y2) with optional label."""
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1.15)
    if dashed:
        c.setDash(3, 2)
    c.line(x1, y1, x2, y2)
    c.setDash()
    _arrowhead(c, x1, y1, x2, y2, color=color)
    if bidir:
        _arrowhead(c, x2, y2, x1, y1, color=color)
    if label:
        c.setFillColor(DARK)
        c.setFont(font_reg, font_size)
        mx = (x1 + x2) / 2.0 + label_dx
        my = (y1 + y2) / 2.0 + label_dy
        c.drawCentredString(mx, my, label)
    c.restoreState()


def draw_polyline_arrow(
    c,
    pts: list,
    label: str = None,
    label_pos: tuple = None,
    dashed: bool = False,
    font_reg: str = "Sans",
    font_size: float = 7.2,
    color=BOX_BORDER,
):
    """Draw an orthogonal multi-segment arrow through pts=[(x,y), ...]."""
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1.1)
    if dashed:
        c.setDash(3, 2)
    p = c.beginPath()
    p.moveTo(pts[0][0], pts[0][1])
    for px, py in pts[1:]:
        p.lineTo(px, py)
    c.drawPath(p, stroke=1, fill=0)
    c.setDash()
    _arrowhead(c, pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], color=color)
    if label and label_pos:
        c.setFillColor(DARK)
        c.setFont(font_reg, font_size)
        c.drawCentredString(label_pos[0], label_pos[1], label)
    c.restoreState()


def draw_page_diagram(c, page_num: int, diag: dict, y_top: float, y_bottom: float, page_w: float = 612.0):
    """Render the page-specific vector flowchart inside [y_bottom, y_top]."""
    c.saveState()
    cx_mid = page_w / 2.0

    # Diagram title at top
    title = diag.get("title", "")
    caption = diag.get("caption")
    c.setFillColor(DARK)
    c.setFont("SansBold", 11.2)
    c.drawCentredString(cx_mid, y_top - 12, title)

    # Usable canvas band for flowchart boxes
    band_top = y_top - 22
    band_bot = y_bottom + (16 if caption else 4)
    cy = (band_top + band_bot) / 2.0

    if page_num == 1:
        # Engineer -> Architect -> [FDE] -> Customer evidence --Refine--> Engineer
        xs = [98, 224, 344, 488]
        labels = ["Engenheiro", "Arquiteto", "FDE", "Evidência do\ncliente"]
        widths = [92, 92, 82, 114]
        cy_main = cy + 10
        for i in range(4):
            draw_box(c, xs[i], cy_main, widths[i], 30, labels[i], orange=(i == 2))
        for i in range(3):
            x1 = xs[i] + widths[i] / 2.0 + 2
            x2 = xs[i + 1] - widths[i + 1] / 2.0 - 2
            draw_arrow(c, x1, cy_main, x2, cy_main)
        draw_polyline_arrow(
            c,
            [
                (xs[3], cy_main - 15),
                (xs[3], cy_main - 36),
                (xs[0], cy_main - 36),
                (xs[0], cy_main - 16),
            ],
            label="Refinar",
            label_pos=((xs[0] + xs[3]) / 2.0, cy_main - 33),
        )

    elif page_num == 2:
        # Product and models --Capabilities--> [FDE]; Customer workflow --Needs--> [FDE] --Delivery--> Operational outcome --Feedback--> Customer workflow
        cy_top = cy + 20
        cy_bot = cy - 18
        draw_box(c, 115, cy_top, 122, 28, "Produto e modelos")
        draw_box(c, 115, cy_bot, 122, 28, "Fluxo do cliente")
        draw_box(c, 306, cy + 2, 86, 32, "FDE", orange=True)
        draw_box(c, 486, cy + 2, 124, 32, "Resultado\noperacional")
        draw_polyline_arrow(
            c,
            [(176, cy_top), (235, cy_top), (262, cy + 8)],
            label="Capacidades",
            label_pos=(216, cy_top + 4),
        )
        draw_polyline_arrow(
            c,
            [(176, cy_bot), (235, cy_bot), (262, cy - 4)],
            label="Necessidades",
            label_pos=(216, cy_bot + 4),
        )
        draw_arrow(c, 350, cy + 2, 423, cy + 2, label="Entrega", label_dy=5)
        draw_polyline_arrow(
            c,
            [(486, cy - 14), (486, cy_bot - 22), (115, cy_bot - 22), (115, cy_bot - 15)],
            label="Feedback",
            label_pos=(300, cy_bot - 19),
        )

    elif page_num == 3:
        # Model -> [Validate request] --Allowed--> Read page -> Tool result -> back to Model; Stop below
        cy_main = cy + 16
        cy_stop = cy - 26
        draw_box(c, 86, cy_main, 78, 28, "Modelo")
        draw_box(c, 224, cy_main, 114, 28, "Validar requisição", orange=True)
        draw_box(c, 382, cy_main, 92, 28, "Ler página")
        draw_box(c, 514, cy_main, 96, 28, "Resultado da\nferramenta")
        draw_box(c, 155, cy_stop, 84, 25, "Parar")

        draw_arrow(c, 126, cy_main, 166, cy_main)
        draw_arrow(c, 282, cy_main, 335, cy_main, label="Permitido", label_dy=5)
        draw_arrow(c, 429, cy_main, 465, cy_main)
        # Loop back over top
        draw_polyline_arrow(
            c,
            [(514, cy_main + 14), (514, cy_main + 30), (86, cy_main + 30), (86, cy_main + 15)],
        )
        # Model --Concluído--> Stop
        draw_polyline_arrow(
            c,
            [(86, cy_main - 14), (86, cy_stop), (112, cy_stop)],
            label="Concluído",
            label_pos=(86, cy_stop - 10),
        )
        # Validate --Negado ou limite--> Stop
        draw_polyline_arrow(
            c,
            [(224, cy_main - 14), (224, cy_stop), (198, cy_stop)],
            label="Negado ou limite",
            label_pos=(258, cy_stop - 10),
        )

    elif page_num == 4:
        # Instructions + Claim evidence -> [Context budget] -> Model call -> Response and usage
        cy_top = cy + 18
        cy_bot = cy - 18
        draw_box(c, 106, cy_top, 112, 26, "Instruções")
        draw_box(c, 106, cy_bot, 112, 26, "Evidências do sinistro")
        draw_box(c, 262, cy, 114, 32, "Orçamento de\ncontexto", orange=True)
        draw_box(c, 396, cy, 94, 30, "Chamada ao\nmodelo")
        draw_box(c, 518, cy, 96, 30, "Resposta e\nconsumo")
        draw_polyline_arrow(c, [(163, cy_top), (186, cy_top), (204, cy + 6)])
        draw_polyline_arrow(c, [(163, cy_bot), (186, cy_bot), (204, cy - 6)])
        draw_arrow(c, 320, cy, 348, cy)
        draw_arrow(c, 444, cy, 469, cy)

    elif page_num == 5:
        # Requirements -> Shortlist -> Claims evaluation -> [Deployment choice]; feedback Reject or revise
        cy_main = cy + 10
        xs = [92, 218, 358, 504]
        ws = [94, 96, 118, 112]
        lbs = ["Requisitos", "Lista curta", "Avaliação em\nsinistros", "Escolha para\nimplantação"]
        for i in range(4):
            draw_box(c, xs[i], cy_main, ws[i], 30, lbs[i], orange=(i == 3))
        for i in range(3):
            draw_arrow(c, xs[i] + ws[i] / 2.0 + 2, cy_main, xs[i + 1] - ws[i + 1] / 2.0 - 2, cy_main)
        draw_polyline_arrow(
            c,
            [(xs[2], cy_main - 15), (xs[2], cy_main - 35), (xs[1], cy_main - 35), (xs[1], cy_main - 16)],
            label="Rejeitar ou revisar",
            label_pos=((xs[1] + xs[2]) / 2.0, cy_main - 32),
        )

    elif page_num == 6:
        # Claim -> [Harness] --Complete--> Validated recommendation; Model above, Allowed tools below
        draw_box(c, 114, cy, 100, 28, "Sinistro")
        draw_box(c, 294, cy, 106, 30, "Harness", orange=True)
        draw_box(c, 492, cy, 128, 30, "Recomendação\nvalidada")
        draw_box(c, 294, cy + 44, 106, 24, "Modelo")
        draw_box(c, 294, cy - 44, 124, 24, "Ferramentas permitidas")

        draw_arrow(c, 165, cy, 240, cy)
        draw_arrow(c, 348, cy, 427, cy, label="Concluído", label_dy=5)
        draw_arrow(c, 284, cy + 16, 284, cy + 31, label="Contexto", label_dx=-26, label_dy=-3)
        draw_arrow(c, 304, cy + 31, 304, cy + 16, label="Proposta", label_dx=26, label_dy=-3)
        draw_arrow(c, 284, cy - 16, 284, cy - 31, label="Executar", label_dx=-26, label_dy=-3)
        draw_arrow(c, 304, cy - 31, 304, cy - 16, label="Resultado", label_dx=28, label_dy=-3)

    elif page_num == 7:
        # Plan -> [Scoped changes] -> Automated checks --Pass--> Human review --Approve--> Merge
        cy_main = cy + 12
        xs = [66, 168, 294, 434, 548]
        ws = [56, 94, 98, 86, 56]
        lbs = ["Plano", "Mudanças com\nescopo", "Verificações\nautomáticas", "Revisão\nhumana", "Merge"]
        for i in range(5):
            draw_box(c, xs[i], cy_main, ws[i], 30, lbs[i], orange=(i == 1), font_size=8.0)
        draw_arrow(c, xs[0] + ws[0] / 2 + 2, cy_main, xs[1] - ws[1] / 2 - 2, cy_main)
        draw_arrow(c, xs[1] + ws[1] / 2 + 2, cy_main, xs[2] - ws[2] / 2 - 2, cy_main)
        draw_arrow(c, xs[2] + ws[2] / 2 + 2, cy_main, xs[3] - ws[3] / 2 - 2, cy_main, label="Passou", label_dy=5, font_size=6.8)
        draw_arrow(c, xs[3] + ws[3] / 2 + 2, cy_main, xs[4] - ws[4] / 2 - 2, cy_main, label="Aprovar", label_dy=5, font_size=6.8)

        draw_polyline_arrow(
            c,
            [(xs[2], cy_main - 15), (xs[2], cy_main - 30), (xs[1] + 10, cy_main - 30), (xs[1] + 10, cy_main - 16)],
            label="Falhou",
            label_pos=((xs[1] + xs[2]) / 2 + 6, cy_main - 27),
        )
        draw_polyline_arrow(
            c,
            [(xs[3], cy_main - 15), (xs[3], cy_main - 44), (xs[1] - 12, cy_main - 44), (xs[1] - 12, cy_main - 16)],
            label="Revisar",
            label_pos=((xs[1] + xs[3]) / 2 + 16, cy_main - 41),
        )

    elif page_num == 8:
        # Claims app <--Request/Response--> [Model server] --Uses--> GPU memory (Weights + KV cache + runtime)
        draw_box(c, 110, cy, 108, 32, "App de sinistros")
        draw_box(c, 294, cy, 114, 32, "Servidor de\nmodelos", orange=True)
        draw_box(
            c,
            484,
            cy,
            148,
            38,
            "Memória da GPU",
            subtext="Pesos + KV cache + runtime",
        )
        draw_arrow(c, 165, cy + 5, 236, cy + 5, label="Requisição", label_dy=4.5)
        draw_arrow(c, 236, cy - 5, 165, cy - 5, label="Resposta", label_dy=-9.5)
        draw_arrow(c, 352, cy, 409, cy, label="Usa", label_dy=5)

    elif page_num == 9:
        # Claim queue -> [Harness] <--Context / Proposals--> Model; vertical [Harness] <--Validated calls / Results--> Backend tools
        cy_top = cy + 14
        draw_box(c, 114, cy_top, 108, 28, "Fila de sinistros")
        draw_box(c, 298, cy_top, 108, 30, "Harness", orange=True)
        draw_box(c, 492, cy_top, 104, 28, "Modelo")
        draw_box(c, 298, cy_top - 48, 134, 26, "Ferramentas de backend")

        draw_arrow(c, 169, cy_top, 243, cy_top)
        draw_arrow(c, 353, cy_top + 5, 439, cy_top + 5, label="Contexto", label_dy=4.5)
        draw_arrow(c, 439, cy_top - 5, 353, cy_top - 5, label="Propostas", label_dy=-9.5)
        draw_arrow(c, 288, cy_top - 16, 288, cy_top - 34, label="Chamadas validadas", label_dx=-52, label_dy=-3)
        draw_arrow(c, 308, cy_top - 34, 308, cy_top - 16, label="Resultados", label_dx=34, label_dy=-3)

    elif page_num == 10:
        # Reference labels --Rows--> [3 x 3 matrix]; Agent decisions --Columns--> [3 x 3 matrix] -> Metrics
        cy_top = cy + 18
        cy_bot = cy - 18
        draw_box(c, 126, cy_top, 126, 26, "Rótulos de referência")
        draw_box(c, 126, cy_bot, 126, 26, "Decisões do agente")
        draw_box(c, 318, cy, 112, 34, "Matriz 3 × 3", orange=True)
        draw_box(c, 488, cy, 104, 30, "Métricas")

        draw_polyline_arrow(
            c,
            [(190, cy_top), (234, cy_top), (261, cy + 7)],
            label="Linhas",
            label_pos=(222, cy_top + 4),
        )
        draw_polyline_arrow(
            c,
            [(190, cy_bot), (234, cy_bot), (261, cy - 7)],
            label="Colunas",
            label_pos=(222, cy_bot + 4),
        )
        draw_arrow(c, 375, cy, 435, cy)

    elif page_num == 11:
        # Dataset -> Agent variant -> [Traced outputs] -> Evaluators -> Comparison; Dataset --References--> Evaluators
        cy_main = cy + 10
        xs = [84, 194, 314, 428, 530]
        ws = [78, 96, 102, 86, 82]
        lbs = ["Dataset", "Variante do\nagente", "Saídas\nrastreadas", "Avaliadores", "Comparação"]
        for i in range(5):
            draw_box(c, xs[i], cy_main, ws[i], 30, lbs[i], orange=(i == 2))
        for i in range(4):
            draw_arrow(c, xs[i] + ws[i] / 2 + 2, cy_main, xs[i + 1] - ws[i + 1] / 2 - 2, cy_main)
        draw_polyline_arrow(
            c,
            [(xs[0], cy_main - 15), (xs[0], cy_main - 36), (xs[3], cy_main - 36), (xs[3], cy_main - 16)],
            label="Referências",
            label_pos=((xs[0] + xs[3]) / 2.0, cy_main - 33),
        )

    elif page_num == 12:
        # Outer container AI host [Agent + MCP client] <--Tool request / Evidence--> [MCP server] <--Search / Results--> Policy index
        draw_container(c, 48, cy - 26, 152, 56, "Host de IA")
        draw_box(c, 124, cy - 3, 126, 28, "Agente + cliente MCP")
        draw_box(c, 326, cy - 3, 108, 30, "Servidor MCP", orange=True)
        draw_box(c, 506, cy - 3, 108, 30, "Índice de apólices")

        draw_arrow(c, 188, cy + 2, 271, cy + 2, label="Requisição", label_dy=4.5)
        draw_arrow(c, 271, cy - 8, 188, cy - 8, label="Evidência", label_dy=-9.5)
        draw_arrow(c, 381, cy + 2, 451, cy + 2, label="Busca", label_dy=4.5)
        draw_arrow(c, 451, cy - 8, 381, cy - 8, label="Resultados", label_dy=-9.5)

    elif page_num == 13:
        # Agent host (MCP client) <--Find/Evidence--> Qdrant MCP server <--Search/Matches--> [Qdrant collection: Vectors + text + metadata]
        draw_box(c, 114, cy, 122, 34, "Host do agente", subtext="Cliente MCP")
        draw_box(c, 302, cy, 114, 34, "Servidor MCP\nQdrant")
        draw_box(
            c,
            490,
            cy,
            136,
            36,
            "Coleção Qdrant",
            orange=True,
            subtext="Vetores + texto + metadados",
        )
        draw_arrow(c, 176, cy + 5, 244, cy + 5, label="Buscar", label_dy=4.5)
        draw_arrow(c, 244, cy - 5, 176, cy - 5, label="Evidência", label_dy=-9.5)
        draw_arrow(c, 360, cy + 5, 421, cy + 5, label="Consulta", label_dy=4.5)
        draw_arrow(c, 421, cy - 5, 360, cy - 5, label="Similares", label_dy=-9.5)

    elif page_num == 14:
        # LangGraph workflow container + diamond + Human sign-off + Idempotent payment + Supabase Postgres below
        cy_wf = cy + 15
        draw_container(c, 38, cy_wf - 26, 536, 62, "Fluxo LangGraph")
        draw_box(c, 96, cy_wf - 2, 92, 26, "Sinistro aprovado", font_size=7.9)
        draw_diamond(c, 222, cy_wf - 2, 88, 34, "Exige\naprovação?")
        draw_box(c, 352, cy_wf - 2, 94, 26, "Aprovação humana", orange=True, font_size=7.9)
        draw_box(c, 508, cy_wf - 2, 102, 26, "Pagamento\nidempotente", font_size=7.9)

        draw_arrow(c, 143, cy_wf - 2, 177, cy_wf - 2)
        draw_arrow(c, 267, cy_wf - 2, 304, cy_wf - 2, label="Sim", label_dy=4.5, font_size=6.8)
        draw_arrow(c, 400, cy_wf - 2, 456, cy_wf - 2, label="Registrada", label_dy=4.5, font_size=6.8)
        # No branch over top inside container
        draw_polyline_arrow(
            c,
            [(222, cy_wf + 15), (222, cy_wf + 24), (508, cy_wf + 24), (508, cy_wf + 12)],
            label="Não",
            label_pos=(365, cy_wf + 26),
            font_size=6.8,
        )
        # Supabase Postgres below
        cy_db = cy - 35
        draw_box(c, 352, cy_db, 128, 22, "Supabase Postgres")
        draw_arrow(c, 340, cy_wf - 26, 340, cy_db + 12, dashed=True, label="Checkpoint", label_dx=-30, label_dy=-3, font_size=6.8)
        draw_arrow(c, 364, cy_db + 12, 364, cy_wf - 26, dashed=True, label="Retomar", label_dx=28, label_dy=-3, font_size=6.8)

    elif page_num == 15:
        # Evaluation + judge --evidence--> Improver --proposal--> [Human approval] --approved only--> New evaluations --held-out--> Keep / roll back
        xs = [72, 184, 304, 434, 544]
        ws = [72, 68, 86, 76, 64]
        lbs = ["Avaliação +\njuiz", "Aprimorador", "Aprovação\nhumana", "Novas\navaliações", "Manter /\nreverter"]
        elbs = ["evidência", "proposta", "aprovadas", "retidos"]
        for i in range(5):
            draw_box(c, xs[i], cy, ws[i], 30, lbs[i], orange=(i == 2), font_size=7.8)
        for i in range(4):
            draw_arrow(
                c,
                xs[i] + ws[i] / 2 + 2,
                cy,
                xs[i + 1] - ws[i + 1] / 2 - 2,
                cy,
                label=elbs[i],
                label_dy=5.5,
                font_size=6.5,
            )

    elif page_num == 16:
        # Five-phase ADLC: Row 1 Discovery -> R&D -> [Development]; Row 2 Implementation -> Maintenance + brace
        cy_r1 = cy + 20
        cy_r2 = cy - 16
        draw_box(c, 136, cy_r1, 106, 26, "Descoberta")
        draw_box(c, 298, cy_r1, 106, 26, "P&D")
        draw_box(c, 464, cy_r1, 114, 26, "Desenvolvimento", orange=True)
        draw_arrow(c, 190, cy_r1, 244, cy_r1)
        draw_arrow(c, 352, cy_r1, 406, cy_r1)

        draw_box(c, 218, cy_r2, 116, 26, "Implementação")
        draw_box(c, 396, cy_r2, 116, 26, "Manutenção")
        draw_polyline_arrow(
            c,
            [(464, cy_r1 - 13), (464, cy_r1 - 22), (144, cy_r1 - 22), (144, cy_r2), (159, cy_r2)],
        )
        draw_arrow(c, 277, cy_r2, 337, cy_r2)

        # Subtle bracket line under all phases
        by = cy_r2 - 18
        c.setStrokeColor(MUTED)
        c.setLineWidth(1.0)
        c.line(100, by + 4, 100, by)
        c.line(100, by, 512, by)
        c.line(512, by, 512, by + 4)

    elif page_num == 17:
        # Untrusted claim -> Input checks --accepted--> Agent --proposed call--> [Authorization + limits] --authorized--> Allowed action (+ X below)
        cy_main = cy + 12
        xs = [74, 174, 274, 396, 536]
        ws = [74, 76, 62, 92, 74]
        lbs = ["Sinistro não\nconfiável", "Checagem de\nentrada", "Agente", "Autorização +\nlimites", "Ação\npermitida"]
        for i in range(5):
            draw_box(c, xs[i], cy_main, ws[i], 30, lbs[i], orange=(i == 3), font_size=7.8)
        draw_arrow(c, xs[0] + ws[0] / 2 + 2, cy_main, xs[1] - ws[1] / 2 - 2, cy_main)
        draw_arrow(c, xs[1] + ws[1] / 2 + 2, cy_main, xs[2] - ws[2] / 2 - 2, cy_main, label="aceito", label_dy=5.5, font_size=6.6)
        draw_arrow(c, xs[2] + ws[2] / 2 + 2, cy_main, xs[3] - ws[3] / 2 - 2, cy_main, label="proposta", label_dy=5.5, font_size=6.6)
        draw_arrow(c, xs[3] + ws[3] / 2 + 2, cy_main, xs[4] - ws[4] / 2 - 2, cy_main, label="autorizado", label_dy=5.5, font_size=6.6)
        # Blocked downward arrow to orange X
        draw_arrow(c, xs[3], cy_main - 15, xs[3], cy_main - 31, label="bloqueado", label_dx=26, label_dy=-3, color=ORANGE, font_size=6.6)
        c.setFillColor(ORANGE)
        c.setFont("SansBold", 11)
        c.drawCentredString(xs[3], cy_main - 43, "✕")

    elif page_num == 18:
        # Agent -> [Gateway + Policy] -> App API -> Database; [Gateway + Policy] -> Context layer; Agent -> Memory · IAM
        cy_top = cy + 20
        cy_bot = cy - 18
        draw_box(c, 98, cy_top, 88, 28, "Agente")
        draw_box(c, 260, cy_top, 110, 28, "Gateway + Policy", orange=True)
        draw_box(c, 400, cy_top, 80, 28, "API do App")
        draw_box(c, 534, cy_top, 76, 28, "Banco de\ndados")
        draw_box(c, 98, cy_bot, 110, 26, "Memória · IAM")
        draw_box(c, 418, cy_bot, 122, 26, "Camada de contexto")

        draw_arrow(c, 143, cy_top, 204, cy_top, label="ferramentas", label_dy=5.5, font_size=6.6)
        draw_arrow(c, 316, cy_top, 359, cy_top)
        draw_arrow(c, 441, cy_top, 495, cy_top, label="registros", label_dy=5.5, font_size=6.6)
        draw_polyline_arrow(
            c,
            [(260, cy_top - 14), (260, cy_bot), (356, cy_bot)],
            label="somente leitura",
            label_pos=(308, cy_bot + 4),
            font_size=6.6,
        )
        draw_arrow(c, 98, cy_top - 14, 98, cy_bot + 14, label="chamada AWS", label_dx=34, label_dy=-3, font_size=6.6)

    elif page_num == 19:
        # Dashboard + app --invoke--> [Runtime · LangGraph]; branches to OpenRouter, Gateway + Policy -> App/context tools, and Supabase checkpoints below
        cy_top = cy + 28
        cy_mid = cy + 6
        cy_bot = cy - 34
        draw_box(c, 100, cy_mid, 106, 28, "Dashboard + app")
        draw_box(c, 272, cy_mid, 118, 28, "Runtime · LangGraph", orange=True)
        draw_box(c, 446, cy_top, 102, 23, "OpenRouter")
        draw_box(c, 434, cy_mid - 6, 98, 23, "Gateway + Policy")
        draw_box(c, 542, cy_mid - 6, 76, 26, "Ferramentas\napp/contexto", font_size=7.1)
        draw_box(c, 272, cy_bot, 134, 22, "Checkpoints Supabase")

        draw_arrow(c, 154, cy_mid, 212, cy_mid, label="invocar", label_dy=5.5, font_size=6.6)
        draw_polyline_arrow(
            c,
            [(332, cy_mid + 8), (364, cy_top), (394, cy_top)],
            label="modelos",
            label_pos=(362, cy_top + 4),
            font_size=6.6,
        )
        draw_arrow(c, 332, cy_mid - 6, 384, cy_mid - 6, label="tools", label_dy=4.5, font_size=6.6)
        draw_arrow(c, 484, cy_mid - 6, 503, cy_mid - 6)
        draw_arrow(c, 272, cy_mid - 15, 272, cy_bot + 12, bidir=True, label="estado durável", label_dx=38, label_dy=-3, font_size=6.6)

    elif page_num == 20:
        # Handler request -> Copilot -> Permission checks --authorized only--> [Confirmation] -> Pay + audit / Cancel · no payment
        cy_top = cy + 16
        cy_bot = cy - 22
        draw_box(c, 96, cy_top, 100, 28, "Solicitação do\nanalista")
        draw_box(c, 214, cy_top, 82, 28, "Copilot")
        draw_box(c, 338, cy_top, 104, 28, "Checagem de\npermissões")
        draw_box(c, 488, cy_top, 104, 28, "Confirmação", orange=True)

        draw_box(c, 386, cy_bot, 114, 25, "Pagar + auditar")
        draw_box(c, 524, cy_bot, 108, 25, "Cancelar · sem pgto", font_size=7.6)

        draw_arrow(c, 147, cy_top, 172, cy_top)
        draw_arrow(c, 256, cy_top, 285, cy_top)
        draw_arrow(c, 391, cy_top, 435, cy_top, label="autorizado", label_dy=5, font_size=6.8)
        draw_polyline_arrow(
            c,
            [(466, cy_top - 14), (466, cy_bot), (444, cy_bot)],
            label="Aprovar e pagar",
            label_pos=(424, cy_top - 22),
            font_size=6.8,
        )
        draw_polyline_arrow(
            c,
            [(512, cy_top - 14), (524, cy_bot + 13)],
            label="Cancelar",
            label_pos=(540, cy_top - 22),
            font_size=6.8,
        )

    # Optional centered sub-caption below diagram
    if caption:
        c.setFillColor(MUTED)
        c.setFont("Sans", 8.4)
        c.drawCentredString(cx_mid, y_bottom + 3, caption)

    c.restoreState()
