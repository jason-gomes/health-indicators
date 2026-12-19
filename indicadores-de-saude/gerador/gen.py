#!/usr/bin/env python3
"""Gera o site de estudo bilíngue (pt-BR / en) em /home/claude/estudo/public."""
import html, math, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from mathify import convert_pages
from conteudo import carregar

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
DRAFT = os.environ.get("RASCUNHO", "1") != "0"   # RASCUNHO=0 python3 gen.py  -> versão final, sem a faixa amarela nem os avisos de pendência

# ---------------------------------------------------------------- conteúdo (tudo vem do arquivo conteudo.txt)
PARTES, GLOBAIS = carregar()
PARTE = {p["id"]: p for p in PARTES}
EPI = [t for b in PARTE["epi"]["blocos"] for t in b["topicos"]]
BIO = [t for b in PARTE["bio"]["blocos"] for t in b["topicos"]]
EST = [t for b in PARTE["est"]["blocos"] for t in b["topicos"]]
EPI_BLOCKS = [(b["pt"], b["en"], [t["id"] for t in b["topicos"]]) for b in PARTE["epi"]["blocos"]]
BIO_BLOCKS = [(b["pt"], b["en"], [t["id"] for t in b["topicos"]]) for b in PARTE["bio"]["blocos"]]
EST_BLOCKS = [(b["pt"], b["en"], [t["id"] for t in b["topicos"]]) for b in PARTE["est"]["blocos"]]
REFS_EPI, REFS_BIO, REFS_EST = PARTE["epi"]["refs"], PARTE["bio"]["refs"], PARTE["est"]["refs"]

n = 0
for t in EPI + BIO + EST:
    n += 1
    t["n"] = n


# ---------------------------------------------------------------- figuras (SVG estático, acessível)
def fmt(x, lang, d=1):
    s = f"{x:.{d}f}"
    return s.replace(".", ",") if lang == "pt" else s

def fig_normal(lang):
    L = {
        "pt": dict(t="Curva normal e a regra 68-95-99,7",
                   d="Curva normal em forma de sino. Cerca de 68% dos valores ficam a menos de 1 desvio padrão da média, 95% a menos de 2 e 99,7% a menos de 3.",
                   b=["68% dos valores", "95% dos valores", "99,7% dos valores"],
                   ax="Distância da média, em desvios padrão (z)",
                   cap="A área sob a curva representa todos os valores. As faixas mais escuras são as mais próximas da média."),
        "en": dict(t="Normal curve and the 68-95-99.7 rule",
                   d="Bell-shaped normal curve. About 68% of values lie within 1 standard deviation of the mean, 95% within 2 and 99.7% within 3.",
                   b=["68% of values", "95% of values", "99.7% of values"],
                   ax="Distance from the mean, in standard deviations (z)",
                   cap="The area under the curve represents all values. Darker bands are closer to the mean."),
    }[lang]
    W, H = 480, 280
    x0, sx = 240.0, 62.0           # centro e pixels por unidade de z
    base, hmax = 226.0, 130.0
    pdf = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    X = lambda z: x0 + z * sx
    Y = lambda z: base - hmax * pdf(z) / pdf(0)
    def area(a, b):
        steps = 60
        pts = [(a + (b - a) * i / steps) for i in range(steps + 1)]
        top = " ".join(f"{X(z):.1f},{Y(z):.1f}" for z in pts)
        return f"M{X(a):.1f},{base} L{top} L{X(b):.1f},{base} Z"
    cols = ["#CFDDEF", "#8FB0DB", "#3A6FB7"]
    ids = f"n{lang}"
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="{ids}t {ids}d" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{ids}t">{L["t"]}</title><desc id="{ids}d">{L["d"]}</desc>']
    # faixas de 3 a 1 (a mais larga primeiro)
    s.append(f'<path class="a-fade" style="--d:.5s" d="{area(-3, 3)}" fill="{cols[0]}"/>')
    s.append(f'<path class="a-fade" style="--d:.8s" d="{area(-2, 2)}" fill="{cols[1]}"/>')
    s.append(f'<path class="a-fade" style="--d:1.1s" d="{area(-1, 1)}" fill="{cols[2]}"/>')
    # curva
    pts = " ".join(f"{X(-3.6 + 7.2 * i / 120):.1f},{Y(-3.6 + 7.2 * i / 120):.1f}" for i in range(121))
    s.append(f'<polyline class="a-draw" pathLength="1" points="{pts}" fill="none" stroke="#132A33" stroke-width="2"/>')
    s.append(f'<line x1="{X(-3.7):.1f}" x2="{X(3.7):.1f}" y1="{base}" y2="{base}" stroke="#132A33" stroke-width="1"/>')
    s.append(f'<line x1="{x0}" x2="{x0}" y1="{base}" y2="{Y(0)-0:.1f}" stroke="#132A33" stroke-width="1" stroke-dasharray="3 3"/>')
    # colchetes com rótulo
    for k, (z, y) in enumerate(((1, 30), (2, 54), (3, 78))):
        a, b = X(-z), X(z)
        s.append(f'<g class="a-fade" style="--d:{1.2 + 0.25 * k:.2f}s"><path d="M{a:.1f},{y+6} V{y} H{b:.1f} V{y+6}" fill="none" stroke="#4B5E66" stroke-width="1.5"/>')
        s.append(f'<text x="{x0}" y="{y-6}" text-anchor="middle">{L["b"][k]}</text></g>')
    # eixo
    for z in range(-3, 4):
        s.append(f'<line x1="{X(z):.1f}" x2="{X(z):.1f}" y1="{base}" y2="{base+5}" stroke="#132A33"/>')
        lab = ("0" if z == 0 else (("−" if z < 0 else "+") + str(abs(z))))
        s.append(f'<text x="{X(z):.1f}" y="{base+22}" text-anchor="middle">{lab}</text>')
    s.append(f'<text class="muted" x="{x0}" y="{base+46}" text-anchor="middle">{L["ax"]}</text>')
    s.append('</svg>')
    return "".join(s), L["cap"]

def fig_ic(lang):
    L = {
        "pt": dict(t="Intervalos de confiança de 95% para três tamanhos de amostra",
                   d="Três intervalos horizontais em torno da média 126 mmHg. Com 9 pessoas, o intervalo vai de 116,8 a 135,2 e inclui o valor de referência 120. Com 36 pessoas, vai de 121,9 a 130,1. Com 144 pessoas, vai de 124,0 a 128,0. Os dois últimos não incluem 120.",
                   ref="referência: 120", ax="Pressão sistólica média (mmHg)", n="n = ",
                   cap="Mesma média (126) e mesmo desvio padrão (12). Quanto maior a amostra, mais estreito o intervalo. Só com n = 36 e n = 144 o intervalo deixa de incluir 120."),
        "en": dict(t="95% confidence intervals for three sample sizes",
                   d="Three horizontal intervals around the mean of 126 mmHg. With 9 people, the interval goes from 116.8 to 135.2 and includes the reference value 120. With 36 people, it goes from 121.9 to 130.1. With 144 people, from 124.0 to 128.0. The last two do not include 120.",
                   ref="reference: 120", ax="Mean systolic pressure (mmHg)", n="n = ",
                   cap="Same mean (126) and same standard deviation (12). The larger the sample, the narrower the interval. Only with n = 36 and n = 144 does the interval stop including 120."),
    }[lang]
    W, H = 480, 270
    xl, xr = 100.0, 456.0
    lo, hi = 112.0, 140.0
    X = lambda v: xl + (v - lo) * (xr - xl) / (hi - lo)
    rows = [(9, 116.78, 135.22, 86), (36, 121.94, 130.06, 140), (144, 124.02, 127.98, 194)]
    ids = f"i{lang}"
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="{ids}t {ids}d" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{ids}t">{L["t"]}</title><desc id="{ids}d">{L["d"]}</desc>']
    # grade vertical leve
    for v in range(112, 141, 4):
        s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="44" y2="214" stroke="#E1E8E6" stroke-width="1"/>')
    # referência
    s.append(f'<line x1="{X(120):.1f}" x2="{X(120):.1f}" y1="44" y2="214" stroke="#132A33" stroke-width="1.5" stroke-dasharray="5 4"/>')
    s.append(f'<text x="{X(120):.1f}" y="30" text-anchor="middle" class="strong">{L["ref"]}</text>')
    for k, (n_, a, b, y) in enumerate(rows):
        d = 0.3 + 0.45 * k
        s.append(f'<text x="{xl-12}" y="{y+5}" text-anchor="end" class="strong">{L["n"]}{n_}</text>')
        s.append(f'<g class="a-center" style="--d:{d:.2f}s"><line x1="{X(a):.1f}" x2="{X(b):.1f}" y1="{y}" y2="{y}" stroke="#3A6FB7" stroke-width="3"/>')
        for v in (a, b):
            s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{y-8}" y2="{y+8}" stroke="#3A6FB7" stroke-width="3"/>')
        s.append('</g>')
        s.append(f'<g class="a-fade" style="--d:{d+0.5:.2f}s"><circle cx="{X(126):.1f}" cy="{y}" r="5" fill="#3A6FB7"/>')
        s.append(f'<text x="{X(126):.1f}" y="{y-14}" text-anchor="middle">{fmt(a, lang)} – {fmt(b, lang)}</text></g>')
    # eixo
    s.append(f'<line x1="{xl}" x2="{xr}" y1="214" y2="214" stroke="#132A33"/>')
    for v in range(112, 141, 4):
        s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="214" y2="219" stroke="#132A33"/>')
        s.append(f'<text x="{X(v):.1f}" y="236" text-anchor="middle">{v}</text>')
    s.append(f'<text class="muted" x="{(xl+xr)/2}" y="260" text-anchor="middle">{L["ax"]}</text>')
    s.append('</svg>')
    return "".join(s), L["cap"]


# ---------------------------------------------------------------- figuras novas
def _num(x, lang, d=1):
    return fmt(x, lang, d)

def bars(ids, lang, title, desc, groups, vmax, unit, cap, W=480, d=1):
    """Barras horizontais animadas. groups = [(rótulo do grupo, [(rótulo da série, valor, cor, texto opcional)])]."""
    xl, xr = 150.0, 430.0
    X = lambda v: xl + v / vmax * (xr - xl)
    s = []
    y = 14.0
    k = 0
    for gl, rows in groups:
        s.append(f'<text class="strong" x="0" y="{y+8:.0f}">{gl}</text>')
        y += 22
        y0 = y
        for row in rows:
            sl, v, col = row[:3]
            lab = row[3] if len(row) > 3 else f"{_num(v, lang, d)}{unit}"
            s.append(f'<text x="{xl-8}" y="{y+16:.0f}" text-anchor="end">{sl}</text>')
            s.append(f'<rect class="a-grow" style="--d:{0.15*k+0.1:.2f}s" x="{xl}" y="{y:.0f}" width="{X(v)-xl:.1f}" height="22" rx="2" fill="{col}"/>')
            s.append(f'<text class="strong a-fade" style="--d:{0.15*k+0.7:.2f}s" x="{X(v)+6:.1f}" y="{y+16:.0f}">{lab}</text>')
            y += 28; k += 1
        s.append(f'<line x1="{xl}" x2="{xl}" y1="{y0-3:.0f}" y2="{y-3:.0f}" stroke="#132A33"/>')
        y += 12
    H = int(y) - 2
    head = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="{ids}t {ids}d" xmlns="http://www.w3.org/2000/svg">',
            f'<title id="{ids}t">{title}</title><desc id="{ids}d">{desc}</desc>']
    return "".join(head + s + ['</svg>']), cap

def fig_padr(lang):
    A, B = "#3A6FB7", "#CF5A12"
    L = {"pt": dict(t="Taxa bruta e taxa padronizada de mortalidade nas cidades A e B",
                    d="Taxa bruta por 1.000 habitantes: cidade A 13,4 e cidade B 5,87. Taxa padronizada por idade: cidade A 6,5 e cidade B 7,3. A ordem se inverte depois da padronização.",
                    g=("Taxa bruta", "Taxa padronizada por idade"), s=("Cidade A", "Cidade B"),
                    cap="Óbitos por 1.000 habitantes. A cidade A parece pior pela taxa bruta, só porque tem mais idosos. Depois de padronizar, a cidade B é a pior."),
         "en": dict(t="Crude and standardised mortality rate in cities A and B",
                    d="Crude rate per 1,000 inhabitants: city A 13.4 and city B 5.87. Age-standardised rate: city A 6.5 and city B 7.3. The order reverses after standardisation.",
                    g=("Crude rate", "Age-standardised rate"), s=("City A", "City B"),
                    cap="Deaths per 1,000 inhabitants. City A looks worse by the crude rate only because it has more older people. After standardising, city B is the worse one.")}[lang]
    groups = [(L["g"][0], [(L["s"][0], 13.4, A, fmt(13.4, lang)), (L["s"][1], 5.87, B, fmt(5.87, lang, 2))]), (L["g"][1], [(L["s"][0], 6.5, A, fmt(6.5, lang)), (L["s"][1], 7.3, B, fmt(7.3, lang))])]
    return bars(f"p{lang}", lang, L["t"], L["d"], groups, 15.0, "", L["cap"], d=2 if False else 1)

def fig_risk(lang):
    L = {"pt": dict(t="Risco de adoecer em 10 anos: fumantes e não fumantes",
                    d="Risco de 15% nos fumantes e de 5% nos não fumantes. O risco relativo é 3,0.",
                    g="Risco em 10 anos", s=("Fumantes", "Não fumantes"),
                    cap="Exemplo fictício de coorte. 15% ÷ 5% = 3,0: o risco dos fumantes é o triplo."),
         "en": dict(t="Risk of falling ill in 10 years: smokers and non-smokers",
                    d="Risk of 15% in smokers and 5% in non-smokers. The relative risk is 3.0.",
                    g="Risk in 10 years", s=("Smokers", "Non-smokers"),
                    cap="Fictional cohort example. 15% ÷ 5% = 3.0: the smokers' risk is triple.")}[lang]
    return bars(f"r{lang}", lang, L["t"], L["d"], [(L["g"], [(L["s"][0], 15, "#3A6FB7"), (L["s"][1], 5, "#CF5A12")])], 18.0, "%", L["cap"], d=0)

def fig_dx(lang):
    L = {"pt": dict(t="Mesmo teste, duas prevalências",
                    d="Duas grades de 1.000 pessoas. Com prevalência de 10%, o teste tem 90 verdadeiros positivos e 90 falsos positivos: valor preditivo positivo de 50%. Com prevalência de 1%, tem 9 verdadeiros positivos e 99 falsos positivos: valor preditivo positivo de 8,3%.",
                    leg=("Doente, teste positivo (VP)", "Doente, teste negativo (FN)", "Não doente, teste positivo (FP)", "Não doente, teste negativo (VN)"),
                    h=("Prevalência de 10%", "Prevalência de 1%"), r=("VPP = 90 ÷ 180 = 50%", "VPP = 9 ÷ 108 = 8,3%"),
                    cap="Cada quadrado é uma pessoa (1.000 por grade). Sensibilidade e especificidade de 90% nos dois casos. Os positivos são o laranja escuro e o azul."),
         "en": dict(t="Same test, two prevalences",
                    d="Two grids of 1,000 people. With 10% prevalence, the test has 90 true positives and 90 false positives: positive predictive value 50%. With 1% prevalence, it has 9 true positives and 99 false positives: positive predictive value 8.3%.",
                    leg=("Diseased, test positive (TP)", "Diseased, test negative (FN)", "Not diseased, test positive (FP)", "Not diseased, test negative (TN)"),
                    h=("10% prevalence", "1% prevalence"), r=("PPV = 90 ÷ 180 = 50%", "PPV = 9 ÷ 108 = 8.3%"),
                    cap="Each square is one person (1,000 per grid). Sensitivity and specificity are 90% in both. The positives are the dark orange and the blue.")}[lang]
    W, cols, sq, gap = 480, 50, 8.0, 1.5
    step = sq + gap
    colors = ["#CF5A12", "#F0B995", "#3A6FB7", "#D5DEDB"]
    panels = [(90, 10, 90, 810), (9, 1, 99, 891)]   # VP, FN, FP, VN
    H = 78 + 2 * (20 * step + 62)
    ids = f"x{lang}"
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="{ids}t {ids}d" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{ids}t">{L["t"]}</title><desc id="{ids}d">{L["d"]}</desc>']
    # legenda (2 colunas)
    for i, lab in enumerate(L["leg"]):
        x, y = (0 if i % 2 == 0 else 250), 8 + (i // 2) * 18
        s.append(f'<rect x="{x}" y="{y}" width="11" height="11" fill="{colors[i]}"/>')
        s.append(f'<text x="{x+17}" y="{y+10}">{lab}</text>')
    top = 58.0
    for pi, (vp, fn, fp, vn) in enumerate(panels):
        s.append(f'<text class="strong" x="0" y="{top+12:.0f}">{L["h"][pi]}</text>')
        gy = top + 20
        order = [vp, fp, fn, vn]     # positivos juntos, depois negativos
        idx = [0, 2, 1, 3]
        pos = 0
        for cnt, ci in zip(order, idx):
            segs, q = [], pos
            while q < pos + cnt:
                r, c = divmod(q, cols)
                run = min(cols - c, pos + cnt - q)
                y = gy + r * step + sq / 2
                segs.append(f"M{c*step:.1f},{y:.1f}H{(c+run)*step-gap:.1f}")
                q += run
            s.append(f'<path class="a-fade" style="--d:{0.35*pi+0.1*ci:.2f}s" d="{"".join(segs)}" fill="none" stroke="{colors[ci]}" stroke-width="{sq}" stroke-dasharray="{sq} {gap}"/>')
            pos += cnt
        s.append(f'<text class="strong a-fade" style="--d:{0.35*pi+0.9:.2f}s" x="0" y="{gy + 20*step + 16:.0f}">{L["r"][pi]}</text>')
        top = gy + 20 * step + 34
    s.append('</svg>')
    return "".join(s), L["cap"]

FIGMAP = {"normal": fig_normal, "ic": fig_ic, "padr": fig_padr, "risk": fig_risk, "dx": fig_dx}

def figure(kind, lang):
    f = FIGMAP[kind]
    svg, cap = f(lang)
    # a política de segurança do site proíbe estilos embutidos: os atrasos viram classes d0..d20
    svg = re.sub(r'class="([^"]*)" style="--d:([\d.]+)s"', lambda m: f'class="{m.group(1)} d{round(float(m.group(2)) * 10)}"', svg)
    assert "style=" not in svg
    return f'<figure class="fig">{svg}<figcaption>{cap}</figcaption></figure>'

FIGS = {lang: {"{{FIG_%s}}" % k.upper(): figure(k, lang) for k in FIGMAP} for lang in ("pt", "en")}

# ---------------------------------------------------------------- utilitários de página
def both(pt, en, tag="span"):
    return f'<{tag} data-l="pt">{pt}</{tag}><{tag} data-l="en">{en}</{tag}>'

SITE = dict(
    title_pt="Indicadores de Saúde: epidemiologia, bioestatística e estudos em saúde | Jason Gomes",
    title_en="Health Indicators: epidemiology, biostatistics and health studies | Jason Gomes",
    desc_pt="Material de estudo de epidemiologia, bioestatística e desenhos de estudo para futuros médicos: ideia central, exemplos resolvidos e exercícios com resposta comentada.",
    desc_en="Study material in epidemiology, biostatistics and study designs for future physicians: core ideas, worked examples and exercises with commented answers.",
)

def page(fname, title_pt, title_en, desc_pt, desc_en, body, current):
    nav = [("index.html", "Início", "Home"), ("epidemiologia.html", "Epidemiologia", "Epidemiology"),
           ("bioestatistica.html", "Bioestatística", "Biostatistics"),
           ("estudos.html", "Estudos em saúde", "Health studies"), ("sobre.html", "Sobre", "About")]
    cur = ' aria-current="page"'
    nav_html = "".join(
        f'<a data-page="{h}" href="{h}"{cur if h == current else ""}>{both(a, b)}</a>' for h, a, b in nav)
    banner = ""
    if DRAFT:
        banner = ('<aside class="draft" aria-label="Rascunho / Draft"><div class="wrap">'
                  + both("Versão de rascunho, em revisão pelo autor. Os exemplos numéricos são fictícios, salvo quando indicado.",
                         "Draft version, under review by the author. Numerical examples are fictional unless stated otherwise.", "p")
                  + '</div></aside>')
    return f'''<!doctype html>
<html lang="pt-BR" class="no-js" data-title-pt="{html.escape(title_pt)}" data-title-en="{html.escape(title_en)}" data-desc-pt="{html.escape(desc_pt)}" data-desc-en="{html.escape(desc_en)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title_pt)}</title>
<meta name="description" content="{html.escape(desc_pt)}">
<meta name="color-scheme" content="light">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/literata-opsz.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script src="assets/site.js"></script>
</head>
<body>
<a class="skip" href="#conteudo">{both("Ir para o conteúdo", "Skip to content")}</a>
{banner}
<header class="top"><div class="wrap top__in">
<a class="brand" data-page="index.html" href="index.html"><img src="favicon.svg" alt="" width="28" height="28"><span>{both("Indicadores de Saúde", "Health Indicators")}</span></a>
<nav class="nav" aria-label="{'Principal'}">{nav_html}</nav>
<div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-set-lang="pt" aria-pressed="true" lang="pt-BR">Português</button><button type="button" data-set-lang="en" aria-pressed="false" lang="en">English</button></div>
</div></header>
<main id="conteudo" tabindex="-1">
{body}
</main>
<footer class="foot"><div class="wrap">
{both("Site de estudo de Indicadores de Saúde, por Jason Gomes, PhD em Ciências. Material educacional; não substitui orientação clínica.",
      "Study site for Health Indicators, by Jason Gomes, PhD in Sciences. Educational material; it does not replace clinical guidance.", "p")}
{both('Conteúdo organizado com apoio de inteligência artificial, sob responsabilidade do autor. <a href="sobre.html#ia" data-page="sobre.html" data-hash="#ia">Leia a declaração de uso de IA</a>.',
      'Content organised with the support of artificial intelligence, under the author\'s responsibility. <a href="sobre.html#ia" data-page="sobre.html" data-hash="#ia">Read the AI use statement</a>.', "p")}
{both("Os exemplos numéricos são fictícios, salvo quando indicado.", "Numerical examples are fictional unless stated otherwise.", "p")}
{both('Conteúdo de Jason Gomes, licenciado sob <a rel="license" href="https://creativecommons.org/licenses/by/4.0/deed.pt-br">Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)</a>. Você pode copiar, adaptar e usar, inclusive em outras disciplinas, desde que cite o autor e indique se fez alterações.',
      'Content by Jason Gomes, licensed under <a rel="license" href="https://creativecommons.org/licenses/by/4.0/deed.en">Creative Commons Attribution 4.0 International (CC BY 4.0)</a>. You may copy, adapt and reuse it, including in other courses, as long as you credit the author and indicate any changes.', "p")}
</div></footer>
</body>
</html>
'''

import re
NB = re.compile(r"\b([pztn]) = ")
def fill(s, lang):
    for k, v in FIGS[lang].items():
        s = s.replace(k, v)
    s = s.replace("<thead><tr><th></th>", "<thead><tr><td></td>")
    return NB.sub(lambda m: m.group(1) + "&nbsp;=&nbsp;", s)

def topic_html(t, part):
    tid = t["id"]
    ttl_pt, ttl_en = t["title"]
    sug_pt = sug_en = ""
    return f'''<section class="topic" id="{tid}" aria-labelledby="{tid}-h">
<h2 id="{tid}-h"><span class="n">{both(f"Tópico {t['n']}", f"Topic {t['n']}")}</span>{both(ttl_pt, ttl_en)}</h2>
<div data-l="pt" lang="pt-BR">{fill(t["pt"], "pt")}</div>
<div data-l="en" lang="en">{fill(t["en"], "en")}</div>
</section>'''

def _grouped(topics, blocks, make_li, cls):
    byid = {t["id"]: t for t in topics}
    out = []
    for bpt, ben, ids in blocks:
        lis = "".join(make_li(byid[i]) for i in ids)
        out.append(f'<li class="grp"><span class="grp__t">{both(bpt, ben)}</span><ol class="{cls}">{lis}</ol></li>')
    return "".join(out)

def side_html(topics, fname, blocks):
    li = lambda t: f'<li><a data-page="{fname}" data-hash="#{t["id"]}" href="{fname}#{t["id"]}"><span>{t["n"]}</span><span>{both(*t["title"])}</span></a></li>'
    return f'<details class="side"><summary>{both("Tópicos desta parte", "Topics in this part")}</summary><ul class="grps">{_grouped(topics, blocks, li, "in")}</ul></details>'

# ---------------------------------------------------------------- páginas
def part_page(fname, key, topics, title, intro, refs, blocks):
    t_pt, t_en = title
    i_pt, i_en = intro
    sections = "".join(topic_html(t, key) for t in topics)
    refs_html = "".join(f"<li>{r}</li>" for r in refs)
    body = f'''<div class="wrap page">
<div class="page__head"><h1>{both(t_pt, t_en)}</h1><p>{both(i_pt, i_en)}</p></div>
{side_html(topics, fname, blocks)}
<div class="main" data-m="{key}">
{sections}
<section class="topic" id="aprofundar" aria-labelledby="aprofundar-h">
<h2 id="aprofundar-h">{both("Para aprofundar", "Going further")}</h2>
<p>{both("Livros e fontes que acompanham esta parte da disciplina.", "Books and sources that accompany this part of the course.")}</p>
<ul class="refs">{refs_html}</ul>
</section>
</div>
</div>'''
    return page(fname, f"{t_pt} | Indicadores de Saúde | Jason Gomes", f"{t_en} | Health Indicators | Jason Gomes",
                i_pt, i_en, body, fname)

def index_page():
    intro_pt = GLOBAIS["inicio_pt"]
    intro_en = GLOBAIS["inicio_en"]
    prose_pt = "".join(f"<p>{p}</p>" for p in intro_pt)
    prose_en = "".join(f"<p>{p}</p>" for p in intro_en)
    def toc(topics, fname, key, title_pt, title_en, blocks):
        li = lambda t: f'<li><a data-page="{fname}" data-hash="#{t["id"]}" href="{fname}#{t["id"]}"><span>{t["n"]}</span><span>{both(*t["title"])}</span></a></li>'
        byid = {t["id"]: t for t in topics}
        dets = []
        for k, (bpt, ben, ids) in enumerate(blocks):
            lis = "".join(li(byid[i]) for i in ids)
            dets.append(f'<details class="blk"{" open" if k == 0 else ""}><summary>{both(bpt, ben)} <span class="cnt">{len(ids)}</span></summary><ol>{lis}</ol></details>')
        return f'<div data-m="{key}"><h3><a data-page="{fname}" href="{fname}">{both(title_pt, title_en)}</a></h3>{"".join(dets)}</div>'
    body = f'''<div class="wrap">
<section class="hero" aria-labelledby="titulo">
<h1 id="titulo">{both("Indicadores de Saúde", "Health Indicators")}</h1>
<p class="hero__by">{both("Epidemiologia, bioestatística e estudos em saúde para futuros médicos, por <strong>Jason Gomes</strong>, PhD em Ciências.", "Epidemiology, biostatistics and health studies for future physicians, by <strong>Jason Gomes</strong>, PhD in Sciences.")}</p>
</section>
<section class="intro" aria-label="{'Introdução'}">
<div class="intro__text">
<div data-l="pt" lang="pt-BR">{prose_pt}</div>
<div data-l="en" lang="en">{prose_en}</div>
</div>
<ul class="parts">
<li data-m="epi"><span><strong>{both("Epidemiologia", "Epidemiology")}</strong>{both("As perguntas e os desenhos de estudo.", "The questions and the study designs.")}</span></li>
<li data-m="bio"><span><strong>{both("Bioestatística", "Biostatistics")}</strong>{both("As ferramentas para responder com rigor.", "The tools to answer rigorously.")}</span></li>
<li data-m="soc"><span><strong>{both("Determinantes sociais", "Social determinants")}</strong>{both("O que está por trás do número.", "What lies behind the number.")}</span></li>
</ul>
</section>
<section class="section" aria-labelledby="partes">
<h2 id="partes">{both("As três partes", "The three parts")}</h2>
<p class="section__lede">{both("Cada tópico traz a ideia central, um exemplo resolvido e um exercício com resposta comentada.", "Each topic brings the core idea, a worked example and an exercise with a commented answer.")}</p>
<div class="toc2">
{toc(EPI, "epidemiologia.html", "epi", "Parte 1: Epidemiologia", "Part 1: Epidemiology", EPI_BLOCKS)}
{toc(BIO, "bioestatistica.html", "bio", "Parte 2: Bioestatística", "Part 2: Biostatistics", BIO_BLOCKS)}
{toc(EST, "estudos.html", "est", "Parte 3: Estudos em saúde", "Part 3: Health studies", EST_BLOCKS)}
</div>
</section>
</div>'''
    return page("index.html", SITE["title_pt"], SITE["title_en"], SITE["desc_pt"], SITE["desc_en"], body, "index.html")

def about_page():
    pend = ""
    if DRAFT:
        pend = ('<div class="note">' + both(
            "<strong>Pendências (visíveis só no rascunho):</strong> forma de contato (e-mail institucional). Antes de publicar, revise o conteúdo: a declaração de IA afirma que o autor validou os textos.",
            "<strong>Pending items (visible only in the draft):</strong> contact details (institutional e-mail). Before publishing, review the content: the AI statement says the author validated the texts.", "p") + '</div>')
    pt = GLOBAIS["sobre_pt"]
    en = GLOBAIS["sobre_en"]
    ia = ('<section class="ia" id="ia" aria-labelledby="ia-h"><h2 id="ia-h">' + both("Declaração sobre o uso de inteligência artificial", "Statement on the use of artificial intelligence") + '</h2>'
          + "".join(both(p, e, "p") for p, e in zip(GLOBAIS["ia_pt"], GLOBAIS["ia_en"])) + '</section>')
    body = f'''<div class="wrap about">
<h1>{both("Sobre", "About")}</h1>
<div data-l="pt" lang="pt-BR">{pt}</div>
<div data-l="en" lang="en">{en}</div>
<section id="links" aria-labelledby="links-h"><h2 id="links-h">{both("Perfis", "Profiles")}</h2>
<ul><li><a href="https://busca-cv-lattes.cnpq.br/curriculo/1288762186101461" rel="noopener">{both("Currículo Lattes (CNPq)", "Lattes CV (CNPq, Brazil)")}</a></li>
<li><a href="https://br.linkedin.com/in/jason-gomes-b5186870" rel="noopener">LinkedIn</a></li></ul></section>
{ia}
{pend}
</div>'''
    return page("sobre.html", "Sobre | Indicadores de Saúde | Jason Gomes", "About | Health Indicators | Jason Gomes",
                "Quem escreve o site: formação, trajetória e como contribuir.", "Who writes the site: background, experience and how to contribute.",
                body, "sobre.html")

def main():
    os.makedirs(OUT, exist_ok=True)
    files = {"index.html": index_page()}
    for p in PARTES:
        topics = {"epi": EPI, "bio": BIO, "est": EST}[p["id"]]
        blocks = {"epi": EPI_BLOCKS, "bio": BIO_BLOCKS, "est": EST_BLOCKS}[p["id"]]
        files[p["arquivo"]] = part_page(p["arquivo"], p["id"], topics, (p["titulo-pt"], p["titulo-en"]),
                                        (p["resumo-pt"], p["resumo-en"]), p["refs"], blocks)
    files["sobre.html"] = about_page()
    files = convert_pages(files)
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
    print("ok", {k: len(v) for k, v in files.items()}, "tópicos:", len(EPI), len(BIO), len(EST))

if __name__ == "__main__":
    main()
