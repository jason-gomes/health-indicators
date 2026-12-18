#!/usr/bin/env python3
"""Gera o site de estudo bilíngue (pt-BR / en) em /home/claude/estudo/public."""
import html, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_epi import EPI
from content_bio import BIO
from content_rev_epi import REV_EPI
from content_rev_bio import REV_BIO

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
DRAFT = os.environ.get("RASCUNHO", "1") != "0"   # RASCUNHO=0 python3 gen.py  -> versão final, sem a faixa amarela nem os avisos de pendência

# ---------------------------------------------------------------- conteúdo
for T, REV in ((EPI, REV_EPI), (BIO, REV_BIO)):
    for t in T:
        r = REV.get(t["id"])
        if r:
            t["title"], t["pt"], t["en"] = r["title"], r["pt"], r["en"]
            t["suggested"] = False

n = 0
for t in EPI + BIO:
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
    s.append(f'<path d="{area(-3, 3)}" fill="{cols[0]}"/>')
    s.append(f'<path d="{area(-2, 2)}" fill="{cols[1]}"/>')
    s.append(f'<path d="{area(-1, 1)}" fill="{cols[2]}"/>')
    # curva
    pts = " ".join(f"{X(-3.6 + 7.2 * i / 120):.1f},{Y(-3.6 + 7.2 * i / 120):.1f}" for i in range(121))
    s.append(f'<polyline points="{pts}" fill="none" stroke="#132A33" stroke-width="2"/>')
    s.append(f'<line x1="{X(-3.7):.1f}" x2="{X(3.7):.1f}" y1="{base}" y2="{base}" stroke="#132A33" stroke-width="1"/>')
    s.append(f'<line x1="{x0}" x2="{x0}" y1="{base}" y2="{Y(0)-0:.1f}" stroke="#132A33" stroke-width="1" stroke-dasharray="3 3"/>')
    # colchetes com rótulo
    for k, (z, y) in enumerate(((1, 30), (2, 54), (3, 78))):
        a, b = X(-z), X(z)
        s.append(f'<path d="M{a:.1f},{y+6} V{y} H{b:.1f} V{y+6}" fill="none" stroke="#4B5E66" stroke-width="1.5"/>')
        s.append(f'<text x="{x0}" y="{y-6}" text-anchor="middle">{L["b"][k]}</text>')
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
    for n_, a, b, y in rows:
        s.append(f'<text x="{xl-12}" y="{y+5}" text-anchor="end" class="strong">{L["n"]}{n_}</text>')
        s.append(f'<line x1="{X(a):.1f}" x2="{X(b):.1f}" y1="{y}" y2="{y}" stroke="#3A6FB7" stroke-width="3"/>')
        for v in (a, b):
            s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{y-8}" y2="{y+8}" stroke="#3A6FB7" stroke-width="3"/>')
        s.append(f'<circle cx="{X(126):.1f}" cy="{y}" r="5" fill="#3A6FB7"/>')
        s.append(f'<text x="{X(126):.1f}" y="{y-14}" text-anchor="middle">{fmt(a, lang)} – {fmt(b, lang)}</text>')
    # eixo
    s.append(f'<line x1="{xl}" x2="{xr}" y1="214" y2="214" stroke="#132A33"/>')
    for v in range(112, 141, 4):
        s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="214" y2="219" stroke="#132A33"/>')
        s.append(f'<text x="{X(v):.1f}" y="236" text-anchor="middle">{v}</text>')
    s.append(f'<text class="muted" x="{(xl+xr)/2}" y="260" text-anchor="middle">{L["ax"]}</text>')
    s.append('</svg>')
    return "".join(s), L["cap"]

def figure(kind, lang):
    f = fig_normal if kind == "normal" else fig_ic
    svg, cap = f(lang)
    return f'<figure class="fig">{svg}<figcaption>{cap}</figcaption></figure>'

FIGS = {lang: {"{{FIG_NORMAL}}": figure("normal", lang), "{{FIG_IC}}": figure("ic", lang)} for lang in ("pt", "en")}

# ---------------------------------------------------------------- utilitários de página
def both(pt, en, tag="span"):
    return f'<{tag} data-l="pt">{pt}</{tag}><{tag} data-l="en">{en}</{tag}>'

SITE = dict(
    title_pt="Indicadores de Saúde: Epidemiologia e Bioestatística | Jason Gomes",
    title_en="Health Indicators: Epidemiology and Biostatistics | Jason Gomes",
    desc_pt="Material de estudo de epidemiologia e bioestatística para futuros médicos: ideia central, exemplos resolvidos e exercícios com resposta comentada.",
    desc_en="Study material in epidemiology and biostatistics for future physicians: core ideas, worked examples and exercises with commented answers.",
)

def page(fname, title_pt, title_en, desc_pt, desc_en, body, current):
    nav = [("index.html", "Início", "Home"), ("epidemiologia.html", "Epidemiologia", "Epidemiology"),
           ("bioestatistica.html", "Bioestatística", "Biostatistics"), ("sobre.html", "Sobre", "About")]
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
{both("Site de estudo da disciplina Indicadores de Saúde: Epidemiologia e Bioestatística. Material educacional; não substitui orientação clínica.",
      "Study site for the course Health Indicators: Epidemiology and Biostatistics. Educational material; it does not replace clinical guidance.", "p")}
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

def side_html(topics, fname):
    items = "".join(
        f'<li><a data-page="{fname}" data-hash="#{t["id"]}" href="{fname}#{t["id"]}"><span>{t["n"]}</span><span>{both(*t["title"])}</span></a></li>'
        for t in topics)
    return f'<details class="side"><summary>{both("Tópicos desta parte", "Topics in this part")}</summary><ol>{items}</ol></details>'

# ---------------------------------------------------------------- páginas
def part_page(fname, key, topics, title, intro, refs):
    t_pt, t_en = title
    i_pt, i_en = intro
    sections = "".join(topic_html(t, key) for t in topics)
    refs_html = "".join(f"<li>{r}</li>" for r in refs)
    body = f'''<div class="wrap page">
<div class="page__head"><h1>{both(t_pt, t_en)}</h1><p>{both(i_pt, i_en)}</p></div>
{side_html(topics, fname)}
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

REFS_EPI = [
    "ALMEIDA FILHO, N.; BARRETO, M. L. <em>Epidemiologia &amp; Saúde: fundamentos, métodos e aplicações</em>. Rio de Janeiro: Guanabara Koogan, 2011.",
    "ROUQUAYROL, M. Z.; GURGEL, M. <em>Rouquayrol: epidemiologia &amp; saúde</em>. 8. ed. Rio de Janeiro: MedBook, 2018.",
    "GORDIS, L. <em>Epidemiologia</em>. 5. ed. Rio de Janeiro: Thieme Revinter, 2017.",
    "PEREIRA, M. G. <em>Epidemiologia: teoria e prática</em>. Rio de Janeiro: Guanabara Koogan.",
    "Tabuladores do SUS (TABNET e TABWIN): <a href=\"https://www.gov.br/saude/pt-br/composicao/seidigi/demas/tabuladores\" rel=\"noopener\">portal do Ministério da Saúde</a>.",
]
REFS_BIO = [
    "VIEIRA, S. <em>Introdução à bioestatística</em>. Rio de Janeiro: GEN, 2021.",
    "VIEIRA, S. <em>Bioestatística: tópicos avançados</em>. Rio de Janeiro: GEN, 2023.",
    "MARTINEZ, E. Z. <em>Bioestatística para os cursos de graduação da área da saúde</em>. São Paulo: Blucher, 2015.",
]

def index_page():
    intro_pt = [
        "Quando alguém diz que um medicamento funciona, por trás dessa frase há um número: uma diferença entre grupos, medida em um estudo. Para saber se vale a pena confiar nele, é preciso entender como o estudo foi feito: quem foi escolhido para participar (amostragem), como as pessoas foram distribuídas entre os grupos (randomização) e quanto da diferença pode ser acaso. É preciso entender também que o efeito pode variar de uma população para outra.",
        "O mesmo vale para a saúde coletiva. Não falamos da saúde de uma pessoa: falamos de populações, e uma população só aparece para nós em forma de indicadores, como incidência, prevalência e mortalidade. Saber ler esses números, e saber fazer as contas por trás deles, é a primeira habilidade desta disciplina. Mas número sozinho não explica nada.",
        "Dois erros são comuns. Quem entende bem os determinantes sociais da saúde, mas não domina a bioestatística, não consegue dizer se uma diferença é real, quão grande ela é e quanta incerteza carrega. Quem domina a conta, mas não conhece os determinantes sociais nem o funcionamento do sistema público de saúde, calcula bem e interpreta mal. Juntar as duas competências é difícil, e é exatamente isso que esta disciplina propõe.",
        "Uma diferença entre dois indicadores pode vir da região, da classe social, da cor ou etnia, da alimentação e do acesso a comida de qualidade, da água limpa, do acesso aos serviços de saúde. A epidemiologia nos dá as perguntas e os desenhos de estudo. A bioestatística nos dá as ferramentas para responder com rigor. Os determinantes sociais nos ajudam a entender o que está por trás do número. Sem os três olhares, enxergamos só uma parte do quadro.",
        "Esta disciplina é para futuros médicos. Ao final, o objetivo é que você consiga ler um indicador, dizer o que ele mostra e o que não mostra, e explicar o que pode estar por trás dele.",
    ]
    intro_en = [
        "When someone says a drug works, behind that sentence there is a number: a difference between groups, measured in a study. To know whether it is worth trusting, you need to understand how the study was done: who was chosen to take part (sampling), how people were assigned to the groups (randomisation) and how much of the difference may be chance. You also need to understand that the effect may vary from one population to another.",
        "The same goes for public health. We are not talking about one person's health: we are talking about populations, and a population only appears to us in the form of indicators, such as incidence, prevalence and mortality. Knowing how to read these numbers, and how to do the calculations behind them, is the first skill of this course. But a number alone explains nothing.",
        "Two mistakes are common. Someone who understands the social determinants of health well but has not mastered biostatistics cannot say whether a difference is real, how large it is and how much uncertainty it carries. Someone who masters the calculation but knows neither the social determinants nor how the public health system works calculates well and interprets badly. Combining the two skills is hard, and that is exactly what this course sets out to do.",
        "A difference between two indicators may come from region, social class, colour or ethnicity, diet and access to good food, clean water, access to health services. Epidemiology gives us the questions and the study designs. Biostatistics gives us the tools to answer rigorously. The social determinants help us understand what lies behind the number. Without the three views, we see only part of the picture.",
        "This course is for future physicians. By the end, the aim is that you can read an indicator, say what it shows and what it does not show, and explain what may lie behind it.",
    ]
    prose_pt = "".join(f"<p>{p}</p>" for p in intro_pt)
    prose_en = "".join(f"<p>{p}</p>" for p in intro_en)
    def toc(topics, fname, key, title_pt, title_en):
        lis = "".join(
            f'<li><a data-page="{fname}" data-hash="#{t["id"]}" href="{fname}#{t["id"]}"><span>{t["n"]}</span><span>{both(*t["title"])}</span></a></li>'
            for t in topics)
        return f'<div data-m="{key}"><h3>{both(title_pt, title_en)}</h3><ol>{lis}</ol></div>'
    body = f'''<div class="wrap">
<section class="hero" aria-labelledby="titulo">
<h1 id="titulo">{both("Indicadores de Saúde", "Health Indicators")}</h1>
<p class="hero__by">{both("Epidemiologia e bioestatística para futuros médicos, por <strong>Jason Gomes</strong>.", "Epidemiology and biostatistics for future physicians, by <strong>Jason Gomes</strong>.")}</p>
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
<h2 id="partes">{both("As duas partes do curso", "The two parts of the course")}</h2>
<p class="section__lede">{both("Cada tópico traz a ideia central, um exemplo resolvido e um exercício com resposta comentada.", "Each topic brings the core idea, a worked example and an exercise with a commented answer.")}</p>
<div class="toc2">
{toc(EPI, "epidemiologia.html", "epi", "Parte 1: Epidemiologia", "Part 1: Epidemiology")}
{toc(BIO, "bioestatistica.html", "bio", "Parte 2: Bioestatística", "Part 2: Biostatistics")}
</div>
</section>
</div>'''
    return page("index.html", SITE["title_pt"], SITE["title_en"], SITE["desc_pt"], SITE["desc_en"], body, "index.html")

def about_page():
    pend = ""
    if DRAFT:
        pend = ('<div class="note">' + both(
            "<strong>Pendências (visíveis só no rascunho):</strong> formas de contato (e-mail institucional, LinkedIn).",
            "<strong>Pending items (visible only in the draft):</strong> contact details (institutional e-mail, LinkedIn).", "p") + '</div>')
    pt = '''<p>Sou fonoaudiólogo, doutor e mestre em Ciências pela Universidade Federal de São Paulo (Unifesp), com formação em Educação e Saúde na Infância e Adolescência. Sou professor da Universidade Nove de Julho (Uninove) desde 2019: lecionei no curso de Psicologia de 2019 a 2025 e, em 2026, passei a lecionar no curso de Medicina, onde atuo na disciplina Indicadores de Saúde e como responsável por três Unidades Curriculares de Extensão, sobre doenças crônicas, pessoas idosas e populações vulneráveis.</p>
<h2>Trajetória</h2>
<ul>
<li>Autor de conteúdo e validador científico da trilha de fonoaudiologia de um curso do Ministério da Saúde sobre biofotônica, oferecido pela UNA-SUS e produzido pela Uninove, em 2026. Participei da análise das evidências, da validação do material e da elaboração e gravação das aulas, com exercícios e estudos de caso.</li>
<li>Vice-presidente do conselho regional de fonoaudiologia de São Paulo, de 2019 a 2022.</li>
<li>Conselheiro municipal e estadual de saúde, com participação em conferência nacional de saúde, em diálogo com gestores e atores políticos.</li>
<li>Membro fundador do Fórum sobre Medicalização.</li>
</ul>
<h2>Como posso contribuir</h2>
<ul>
<li>Ensino e produção de material educacional em epidemiologia, bioestatística e saúde coletiva, com exemplos práticos e linguagem acessível.</li>
<li>Revisão e validação científica de conteúdo em saúde, com leitura crítica de evidências.</li>
<li>Participação em políticas públicas de saúde e direitos, a partir da experiência em conselhos.</li>
</ul>'''
    en = '''<p>I am a speech-language pathologist with a PhD and a master's degree in Sciences from the Federal University of São Paulo (Unifesp), with training in Education and Health in Childhood and Adolescence. I have been a professor at Universidade Nove de Julho (Uninove) since 2019: I taught in the Psychology programme from 2019 to 2025 and, in 2026, began teaching in Medicine, where I work in the course Health Indicators and am responsible for three Extension Curricular Units, on chronic diseases, older people and vulnerable populations.</p>
<h2>Background</h2>
<ul>
<li>Content author and scientific validator of the speech-language pathology track of a Ministry of Health course on photonics, offered through UNA-SUS and produced by Uninove, in 2026. I took part in the analysis of the evidence, the validation of the material and the creation and recording of the lessons, with exercises and case studies.</li>
<li>Vice-president of the São Paulo regional council of speech-language pathology, from 2019 to 2022.</li>
<li>Municipal and state health councillor, with participation in a national health conference, in dialogue with managers and political actors.</li>
<li>Founding member of the Forum on Medicalisation.</li>
</ul>
<h2>How I can contribute</h2>
<ul>
<li>Teaching and producing educational material in epidemiology, biostatistics and public health, with practical examples and accessible language.</li>
<li>Review and scientific validation of health content, with critical reading of evidence.</li>
<li>Taking part in public policy on health and rights, drawing on experience in councils.</li>
</ul>'''
    body = f'''<div class="wrap about">
<h1>{both("Sobre", "About")}</h1>
<div data-l="pt" lang="pt-BR">{pt}</div>
<div data-l="en" lang="en">{en}</div>
{pend}
</div>'''
    return page("sobre.html", "Sobre | Indicadores de Saúde | Jason Gomes", "About | Health Indicators | Jason Gomes",
                "Quem escreve o site: formação, trajetória e como contribuir.", "Who writes the site: background, experience and how to contribute.",
                body, "sobre.html")

def main():
    os.makedirs(OUT, exist_ok=True)
    files = {
        "index.html": index_page(),
        "epidemiologia.html": part_page("epidemiologia.html", "epi", EPI,
            ("Parte 1: Epidemiologia", "Part 1: Epidemiology"),
            ("Da história da epidemiologia às transições demográfica, epidemiológica e nutricional.",
             "From the history of epidemiology to the demographic, epidemiological and nutritional transitions."), REFS_EPI),
        "bioestatistica.html": part_page("bioestatistica.html", "bio", BIO,
            ("Parte 2: Bioestatística", "Part 2: Biostatistics"),
            ("De variáveis e amostragem ao teste de hipóteses e ao intervalo de confiança.",
             "From variables and sampling to hypothesis testing and the confidence interval."), REFS_BIO),
        "sobre.html": about_page(),
    }
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
    print("ok", {k: len(v) for k, v in files.items()}, "tópicos:", len(EPI), len(BIO))

if __name__ == "__main__":
    main()
