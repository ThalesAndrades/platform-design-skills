#!/usr/bin/env python3
"""Gera os 5 slides do deck "CALENDÁRIO — SC Mais Inovação" como SVGs 1920x1080.

Conteúdo e identidade visual extraídos do arquivo Keynote original
(CALENDARIO_SC_Mais_Inovacao.key). Os SVGs importam direto no Figma
(arrastar para o canvas) preservando vetores e texto editável.
"""
import base64
import html
import textwrap
from pathlib import Path

HERE = Path(__file__).parent
W, H = 1920, 1080
FONT = "Inter, Helvetica, Arial, sans-serif"

GREEN_L = "#ACCE56"
GREEN_D = "#82993E"
RED = "#DA3833"
BLACK = "#141414"
CARD = "#F4F4F2"
GRAY = "#555555"
GRAY_MID = "#444444"
LABEL = "#6E6E6E"


def b64(path):
    """Codifica um asset de assets/ em base64 para embutir no SVG."""
    asset = HERE / "assets" / path
    if not asset.exists():
        raise FileNotFoundError(
            f"Asset '{path}' não encontrado em {HERE / 'assets'} — "
            "os logos extraídos do Keynote precisam estar nessa pasta.")
    return base64.b64encode(asset.read_bytes()).decode()


LOGO_SC = b64("logo-sc-mais-inovacao.png")      # 3780x810
LOGO_GOV = b64("logo-governo-sc.png")           # 442x114
LOGO_UNESC = b64("logo-unesc.png")              # 800x800


def esc(s):
    """Escapa texto para uso seguro em XML/SVG."""
    return html.escape(s, quote=True)


def text(x, y, s, size, weight=400, fill=BLACK, anchor="start", ls=None,
         italic=False):
    """Monta um elemento <text> SVG com a tipografia do deck."""
    extra = f' letter-spacing="{ls}"' if ls else ""
    if italic:
        extra += ' font-style="italic"'
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}"'
            f' font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
            f'{extra}>{esc(s)}</text>')


def wrapped(x, y, s, size, width_chars, lh, weight=400, fill=GRAY):
    """Quebra um bloco de texto em linhas e retorna (svg, y_final)."""
    out, line_y = [], y
    for raw in s.split("\n"):
        for ln in textwrap.wrap(raw.strip(), width_chars) or [""]:
            out.append(text(x, line_y, ln, size, weight, fill))
            line_y += lh
    return "\n".join(out), line_y


def image(href_b64, x, y, w, h):
    """Monta um elemento <image> com PNG embutido em base64."""
    return (f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
            f'href="data:image/png;base64,{href_b64}"/>')


def sidebar():
    """Abas verticais "CONEXÃO" na borda direita (verde no topo, vermelha embaixo)."""
    parts = [
        f'<polygon points="1858,140 1920,140 1920,512 1889,556 1858,512" fill="{GREEN_L}"/>',
        f'<polygon points="1858,624 1889,580 1920,624 1920,1080 1858,1080" fill="{RED}"/>',
        f'<text transform="translate(1896,326) rotate(90)" font-family="{FONT}"'
        f' font-size="21" font-weight="800" fill="#FFFFFF" text-anchor="middle"'
        f' letter-spacing="3">CONEXÃO</text>',
        f'<text transform="translate(1896,852) rotate(90)" font-family="{FONT}"'
        f' font-size="21" font-weight="800" fill="#FFFFFF" text-anchor="middle"'
        f' letter-spacing="3">CONEXÃO</text>',
    ]
    return "\n".join(parts)


def chrome(all_logos=False):
    """Fundo branco, logo SC Mais Inovação e abas laterais; logos extras na capa."""
    parts = [f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
             image(LOGO_SC, 79, 49, 336, 72),
             sidebar()]
    if all_logos:
        parts.append(image(LOGO_GOV, 1480, 56, 248, 64))
        parts.append(image(LOGO_UNESC, 1752, 46, 84, 84))
    return "\n".join(parts)


def svg(body, name):
    """Envolve o corpo no documento SVG 1920x1080 e grava em svg/."""
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"'
           f' viewBox="0 0 {W} {H}">\n{body}\n</svg>\n')
    out = HERE / "svg" / name
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        out.write_text(doc, encoding="utf-8")
    except OSError as exc:
        raise OSError(f"Falha ao gravar {out}: {exc}") from exc
    print("wrote", out)


def header(kicker, title, subtitle):
    """Cabeçalho padrão das slides de roteiro (kicker, título, subtítulo)."""
    return "\n".join([
        text(79, 207, kicker, 22, 800, RED, ls="1.5"),
        text(76, 285, title, 64, 900, BLACK),
        text(79, 337, subtitle, 25, 400, GRAY),
    ])


# ---------------------------------------------------------------- slide 1
def slide1():
    """Capa: CALENDÁRIO, com os cartões-resumo dos quatro roteiros."""
    cards = [
        ("ROTEIRO 1", "JUN – JUL 2026", GREEN_L,
         "Lançamento regional: apresentação conjunta dos três programas nas associações de municípios."),
        ("ROTEIRO 2", "JUL – SET 2026", GREEN_D,
         "Agendas dedicadas por público: setor público, academia, centros de inovação e setor produtivo."),
        ("ROTEIRO 3", "NOV 2026", RED,
         "Pactuação da Governança Regional e validação dos diagnósticos do ecossistema local."),
        ("ROTEIRO 4", "JAN – MAR 2027", BLACK,
         "Apresentação de resultados consolidados, conexões com a indústria e Ignition Startup."),
    ]
    parts = [
        chrome(all_logos=True),
        text(79, 238, "SC MAIS INOVAÇÃO CONEXÕES  •  AVANÇA SC  •  EDUCAÇÃO EMPREENDEDORA",
             23, 800, RED, ls="1.5"),
        text(74, 376, "CALENDÁRIO.", 112, 900, BLACK),
        text(79, 452, "Quatro roteiros de visitas às 21 microrregiões de Santa Catarina  •  junho de 2026 a março de 2027",
             27, 400, GRAY_MID),
    ]
    for i, (label, date, color, desc) in enumerate(cards):
        x = 79 + i * 438
        parts.append(f'<rect x="{x}" y="540" width="400" height="10" fill="{color}"/>')
        parts.append(f'<rect x="{x}" y="550" width="400" height="346" fill="{CARD}"/>')
        parts.append(text(x + 32, 602, label, 21, 800, LABEL, ls="1"))
        parts.append(text(x + 32, 652, date, 34, 800, BLACK))
        body, _ = wrapped(x + 32, 700, desc, 22, 30, 32)
        parts.append(body)
    parts.append(text(79, 966, "21 microrregiões  •  21 associações de municípios  •  4 passagens por região",
                      23, 400, GRAY, italic=True))
    svg("\n".join(parts), "slide-1-calendario.svg")


# ---------------------------------------------------------------- slide 2
def slide2():
    """Roteiro 1 (jun-jul/26): dia de lançamento e próximas datas."""
    launch = [
        ("08h30 – 10h00", "AMOSC  (Chapecó)"),
        ("13h30 – 15h00", "AMERIOS  (Maravilha)"),
        ("18h00 – 19h30", "AMEOSC  (São Miguel do Oeste)"),
    ]
    nxt = [
        ("09/06", "AMNOROESTE (S. Lourenço do Oeste) · AMAI (Xanxerê) · AMAUC (Concórdia)", "jun"),
        ("10/06", "AMMOC (Joaçaba) · AMPLASC (Campos Novos) · AMURC (Curitibanos)", "jun"),
        ("11/06", "AMURES (Lages) · AMREC (Criciúma)", "jun"),
        ("12/06", "AMESC (Araranguá) · AMUREL (Tubarão)", "jun"),
        ("30/06", "AMFRI (Itajaí) · AMVE (Blumenau) · AMAVI (Rio do Sul)", "jun"),
        ("01/07", "AMARP (Videira) · AMPLANORTE (Mafra)", "jul"),
        ("02/07", "AMVALI (Jaraguá do Sul) · AMUNESC (Joinville)", "jul"),
        ("03/07", "GRANFPOLIS (Florianópolis)", "jul"),
    ]
    parts = [
        chrome(),
        header("ROTEIRO 1  •  JUN – JUL 2026", "Primeiro Roteiro",
               "Apresentação conjunta: SC Mais Inovação Conexões + Avança SC + Educação Empreendedora"),
        text(79, 430, "DIA DE LANÇAMENTO", 21, 800, LABEL, ls="1"),
        text(79, 487, "08/06/26", 46, 900, BLACK),
    ]
    y = 520
    for time_s, place in launch:
        parts.append(f'<rect x="79" y="{y}" width="8" height="120" fill="{GREEN_L}"/>')
        parts.append(f'<rect x="87" y="{y}" width="632" height="120" fill="{CARD}"/>')
        parts.append(text(119, y + 52, time_s, 26, 800, BLACK))
        parts.append(text(119, y + 90, place, 23, 400, GRAY_MID))
        y += 144
    parts.append(text(790, 430, "PRÓXIMAS DATAS", 21, 800, LABEL, ls="1"))
    y = 458
    for date, places, month in nxt:
        bg, fg = (GREEN_L, BLACK) if month == "jun" else (RED, "#FFFFFF")
        parts.append(f'<rect x="790" y="{y}" width="104" height="40" rx="4" fill="{bg}"/>')
        parts.append(text(842, y + 27, date, 20, 800, fg, anchor="middle"))
        parts.append(text(916, y + 27, places, 22, 400, GRAY_MID))
        y += 58
    parts.append(text(79, 966, "Verde: junho/26    Vermelho: julho/26", 23, 400, GRAY, italic=True))
    svg("\n".join(parts), "slide-2-roteiro-1.svg")


# ------------------------------------------------- slides 3-5 helpers
def model_day(label_txt):
    """Linha de destaque DIA-MODELO/DIA DE LANÇAMENTO com marcador vermelho."""
    return "\n".join([
        f'<rect x="79" y="380" width="14" height="14" fill="{RED}"/>',
        text(107, 393, label_txt, 23, 800, BLACK),
    ])


def audience_cards(cards, accent, x0=79, y0=424, w=405, h=320, gap=30,
                   wrap_chars=40, body_size=17, lh=26):
    """Cartões por público (tag, subtítulo, agenda) com barra na cor do roteiro."""
    parts = []
    for i, (tag, sub, schedule) in enumerate(cards):
        x = x0 + i * (w + gap)
        parts.append(f'<rect x="{x}" y="{y0}" width="{w}" height="8" fill="{accent}"/>')
        parts.append(f'<rect x="{x}" y="{y0 + 8}" width="{w}" height="{h}" fill="{CARD}"/>')
        parts.append(text(x + 28, y0 + 52, tag, 20, 800, BLACK, ls="0.5"))
        parts.append(text(x + 28, y0 + 82, sub, 18, 400, LABEL))
        body, _ = wrapped(x + 28, y0 + 120, schedule, body_size, wrap_chars, lh,
                          fill=GRAY_MID)
        parts.append(body)
    return "\n".join(parts)


def dates_grid(items, accent, y0, cols, cell_w, label_y):
    """Grade DEMAIS DATAS: células data + local em colunas."""
    parts = [text(79, label_y, "DEMAIS DATAS", 21, 800, LABEL, ls="1")]
    gap = 18
    for i, (date, place) in enumerate(items):
        r, c = divmod(i, cols)
        x = 79 + c * (cell_w + gap)
        y = y0 + r * 58
        parts.append(f'<rect x="{x}" y="{y}" width="{cell_w}" height="44" fill="{CARD}"/>')
        parts.append(text(x + 16, y + 29, date, 16, 800, accent))
        parts.append(text(x + 72, y + 29, place, 15, 400, GRAY_MID))
    return "\n".join(parts)


# ---------------------------------------------------------------- slide 3
def slide3():
    """Roteiro 2 (jul-set/26): dia-modelo por público e demais datas."""
    cards = [
        ("SETOR PÚBLICO", "Associação de Municípios",
         "08h30   Credenciamento e café\n09h00   Workshop: Conexões que Ampliam, Transformam e Geram Valor\n10h00   Workshop: Marco Legal para os Municípios\n14h00   Workshop: Ferramentas Práticas para Inovar a Gestão Pública"),
        ("ACADEMIA", "Universidades",
         "14h00 – 16h00   Workshop: Da Academia à Indústria — Cocriando Soluções\nRelação academia-indústria para atender demandas reais da iniciativa privada"),
        ("CENTRO DE INOVAÇÃO", "Ecossistema de Inovação",
         "15h30   Credenciamento e café\n16h00   Workshop: Conexões que Ampliam, Transformam e Geram Valor\n16h30   Reunião de alinhamento: implantação do Fórum de Governança Regional"),
        ("SETOR PRODUTIVO", "Associações Empresariais",
         "14h00 – 16h00   Diálogo para identificar as maiores demandas junto às Associações Comerciais"),
    ]
    dates = [
        ("21/07", "AMESC (Araranguá)"), ("22/07", "AMUREL (Tubarão)"),
        ("23/07", "AMURES (Lages)"), ("03/08", "AMOSC (Chapecó)"),
        ("04/08", "AMERIOS (Maravilha)"), ("05/08", "AMEOSC (S. Miguel do Oeste)"),
        ("06/08", "AMNOROESTE (S. L. do Oeste)"), ("07/08", "AMAI (Xanxerê)"),
        ("17/08", "AMAUC (Concórdia)"), ("18/08", "AMMOC (Joaçaba)"),
        ("19/08", "AMPLASC (Campos Novos)"), ("20/08", "AMURC (Curitibanos)"),
        ("31/08", "AMARP (Videira)"), ("01/09", "AMPLANORTE (Mafra)"),
        ("02/09", "AMUNESC (Joinville)"), ("03/09", "AMVALI (Jaraguá do Sul)"),
        ("14/09", "AMAVI (Rio do Sul)"), ("15/09", "AMVE (Blumenau)"),
        ("16/09", "AMFRI (Itajaí)"), ("17/09", "GRANFPOLIS (Florianópolis)"),
    ]
    parts = [
        chrome(),
        header("ROTEIRO 2  •  JUL – SET 2026", "Segundo Roteiro",
               "Agendas dedicadas por público em cada microrregião"),
        model_day("DIA-MODELO  20/07/26 — AMREC (Criciúma) · replicado nas demais datas"),
        audience_cards(cards, GREEN_D),
        dates_grid(dates, GREEN_D, 822, 5, 326, 808),
    ]
    svg("\n".join(parts), "slide-3-roteiro-2.svg")


# ---------------------------------------------------------------- slide 4
def slide4():
    """Roteiro 3 (nov/26): pactuação da governança regional."""
    cards = [
        ("CENTRO DE INOVAÇÃO", "Centro de Inovação / Ecossistema de Inovação",
         "08h30   Credenciamento e café\n09h00   Reunião de Pactuação da Governança Regional — atribuições de cada participante e ações prioritárias\n09h30   Apresentação das Comunidades / Verticais — integração com núcleos setoriais existentes\n10h00   Validação da análise de Maturidade e Diagnóstico do Ecossistema de Inovação local\n10h30   Validação da análise de novos produtos, tendências e inovação social"),
        ("SETOR PRODUTIVO", "Associações Empresariais",
         "08h30   Credenciamento e café\n09h00 – 12h00   Workshop: Fomento — do Recurso à Transformação\nProgramação replicada no turno da tarde quando há duas associações no mesmo dia."),
    ]
    dates = [
        ("10/11", "AMUREL e AMURES"), ("11/11", "AMAVI e AMVE"),
        ("12/11", "AMFRI"), ("16/11", "AMUNESC e AMVALI"),
        ("17/11", "AMPLANORTE"), ("18/11", "AMARP"),
        ("19/11", "GRANFPOLIS"), ("23/11", "AMOSC e AMERIOS"),
        ("24/11", "AMEOSC e AMNOROESTE"), ("25/11", "AMAI e AMAUC"),
        ("26/11", "AMMOC e AMPLASC"), ("27/11", "AMURC"),
    ]
    parts = [
        chrome(),
        header("ROTEIRO 3  •  NOV 2026", "Terceiro Roteiro",
               "Pactuação da Governança Regional e validação dos diagnósticos do ecossistema"),
        model_day("DIA-MODELO  09/11/26 — AMESC (Araranguá) e AMREC (Criciúma)"),
        audience_cards(cards, RED, w=840, gap=31, h=380, wrap_chars=78,
                       body_size=19, lh=29),
        dates_grid(dates, RED, 900, 6, 270, 886),
    ]
    svg("\n".join(parts), "slide-4-roteiro-3.svg")


# ---------------------------------------------------------------- slide 5
def slide5():
    """Roteiro 4 (jan-mar/27): resultados consolidados e Ignition Startup."""
    cards = [
        ("CENTRO DE INOVAÇÃO", "Centro de Inovação / Ecossistema de Inovação",
         "09h30   Credenciamento e café\n10h00 – 12h00   Workshop: Ferramentas Práticas para Inovar a Gestão Pública\n14h00 – 16h00   Workshop: Conexões que Ampliam, Transformam e Geram Valor — resultados consolidados do programa na microrregião\n16h00 – 18h00   Ignition Startup"),
        ("ACADEMIA", "Universidades",
         "14h00 – 17h00   Workshop: Da Academia à Indústria — Cocriando Soluções\nOrientação prática para construção de projetos colaborativos e modelos de transferência de tecnologia"),
    ]
    dates = [
        ("26/01", "AMERIOS (Maravilha)"), ("27/01", "AMEOSC (S. M. do Oeste)"),
        ("28/01", "AMNOROESTE (S. L. do Oeste)"), ("29/01", "AMAI (Xanxerê)"),
        ("01/02", "AMURES (Lages)"), ("02/02", "AMREC (Criciúma)"),
        ("03/02", "AMESC (Araranguá)"), ("04/02", "AMUREL (Tubarão)"),
        ("15/02", "AMAUC (Concórdia)"), ("16/02", "AMMOC (Joaçaba)"),
        ("17/02", "AMPLASC (Campos Novos)"), ("18/02", "AMURC (Curitibanos)"),
        ("19/02", "AMARP (Videira)"), ("01/03", "AMPLANORTE (Mafra)"),
        ("02/03", "AMUNESC (Joinville)"), ("03/03", "AMVALI (Jaraguá do Sul)"),
        ("04/03", "AMFRI (Itajaí)"),
    ]
    parts = [
        chrome(),
        header("ROTEIRO 4  •  JAN – MAR 2027", "Quarto Roteiro",
               "Apresentação de resultados consolidados, conexões com a indústria e Ignition Startup"),
        model_day("DIA-MODELO  25/01/27 — AMOSC (Chapecó)"),
        audience_cards(cards, BLACK, w=840, gap=31, h=330, wrap_chars=78,
                       body_size=19, lh=29),
        dates_grid(dates, BLACK, 856, 5, 326, 842),
    ]
    svg("\n".join(parts), "slide-5-roteiro-4.svg")


if __name__ == "__main__":
    (HERE / "svg").mkdir(exist_ok=True)
    slide1()
    slide2()
    slide3()
    slide4()
    slide5()
