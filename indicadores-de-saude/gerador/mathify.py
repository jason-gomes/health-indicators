"""Converte os blocos <div class="eq"> em fórmulas MathML (padrão do LaTeX, via KaTeX, em tempo de geração).
O resultado é MathML puro: sem JavaScript e sem CDN no site publicado."""
import html as _h, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OPS = {"÷": "div", "×": r"\times", "+": "+", "−": "-", "=": "=", "±": r"\pm", "≈": r"\approx"}
OP_RE = re.compile(r" (÷|×|\+|−|=|±|≈) ")
NUM_RE = re.compile(r"^(\d[\d.,]*\d|\d)(\^\{[^}]*\})?(%)?")

def esc_text(s):
    for a, b in (("\\", r"\textbackslash{}"), ("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("$", r"\$"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\~{}")):
        s = s.replace(a, b)
    return s

def text(s):
    s = s.strip()
    return r"\text{" + esc_text(s) + "}" if s else ""

def num(s):
    return s.replace(",", "{,}")

def split_top(s):
    """Divide em [chunk, op, chunk, ...] nos operadores fora de parênteses."""
    out, depth, i, last = [], 0, 0, 0
    while i < len(s):
        c = s[i]
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        elif depth == 0 and c == " ":
            m = OP_RE.match(s, i)
            if m:
                out.append(s[last:i]); out.append(m.group(1)); i = m.end(); last = i; continue
        i += 1
    out.append(s[last:])
    return out

def group_inner(s):
    """Se s é um único grupo (...), devolve o conteúdo; senão None."""
    s = s.strip()
    if s.startswith("(") and s.endswith(")"):
        d = 0
        for k, c in enumerate(s):
            d += (c == "(") - (c == ")")
            if d == 0 and k < len(s) - 1:
                return None
        return s[1:-1]
    return None

def chunk(s, strip_group=False):
    s = s.strip()
    if not s:
        return ""
    if s.startswith("−") and len(s) > 1 and s[1] != " ":
        return "-" + chunk(s[1:])
    if s.startswith("√"):
        rest = s[1:].strip()
        g = group_inner(rest)
        if g is not None:
            return r"\sqrt{" + expr(g) + "}"
        m = NUM_RE.match(rest)
        if m:
            return r"\sqrt{" + chunk(rest[:m.end()]) + "}" + (text(rest[m.end():]) if rest[m.end():].strip() else "")
        return r"\sqrt{" + text(rest) + "}"
    g = group_inner(s)
    if g is not None and any(o in g for o in "÷×+−=±≈"):
        return expr(g) if strip_group else r"\left(" + expr(g) + r"\right)"
    if re.fullmatch(r"[A-Za-z]", s):
        return s
    m = NUM_RE.match(s)
    if m:
        n = num(m.group(1)) + (m.group(2) or "") + (r"\%" if m.group(3) else "")
        rest = s[m.end():]
        if not rest.strip():
            return n
        return n + (r"\ " if not rest.startswith(",") else "") + text(rest)
    return text(s)

def expr(s):
    parts = split_top(s)
    items = []  # ('c', tex) | ('o', op)
    for k, p in enumerate(parts):
        items.append(("c", p) if k % 2 == 0 else ("o", p))
    # frações: numerador = produto imediatamente anterior; denominador = um bloco
    out = []
    i = 0
    toks = items[:]
    while toks:
        kind, v = toks.pop(0)
        if kind == "o" and v == "÷":
            # recolhe o produto anterior em `out`
            num_parts = []
            while out:
                if out[-1][0] == "c":
                    num_parts.insert(0, out.pop())
                    if out and out[-1] == ("o", "×"):
                        num_parts.insert(0, out.pop())
                        continue
                break
            nk, nv = toks.pop(0)
            numer = " ".join(chunk(x[1], True) if x[0] == "c" else OPS[x[1]] for x in num_parts) or "1"
            denom = chunk(nv, True)
            out.append(("t", r"\frac{" + numer + "}{" + denom + "}"))
        else:
            out.append((kind, v))
    res = []
    for kind, v in out:
        if kind == "t":
            res.append(v)
        elif kind == "c":
            res.append(chunk(v))
        else:
            res.append(OPS[v])
    return " ".join(x for x in res if x)

def line_to_tex(line):
    line = _h.unescape(re.sub(r"<sup>(.*?)</sup>", r"^{\1}", line.strip())).replace("\xa0", " ")
    segs = []
    for seg in re.split(r";\s+", line):
        label = ""
        m = re.match(r"^([^:]{1,60}):\s+(.+)$", seg)
        if m and not re.search(r"[÷×]", m.group(1)):
            lab = m.group(1)
            label = (expr(lab) + ":" if " = " in lab else text(lab + ":")) + r"\ "
            seg = m.group(2)
        if not any(o in seg for o in "÷×+−=±≈√"):
            segs.append(label + (chunk(seg) if NUM_RE.match(seg) else text(seg)))
        else:
            segs.append(label + expr(seg))
    return r"\quad ".join(segs)

def block_to_tex(inner):
    lines = [x for l in inner.split("<br>") for x in re.split(r";\s+", l) if x.strip()]
    texs = [line_to_tex(l) for l in lines]
    if len(texs) == 1:
        return texs[0]
    return r"\begin{array}{l}" + r" \\ ".join(texs) + r"\end{array}"

EQ_RE = re.compile(r'<div class="eq">(.*?)</div>', re.S)

def convert_pages(pages):
    """pages: dict nome -> html. Devolve dict com os blocos .eq trocados por MathML."""
    tex_by_block = {}
    for html in pages.values():
        for m in EQ_RE.finditer(html):
            if m.group(1) not in tex_by_block:
                tex_by_block[m.group(1)] = block_to_tex(m.group(1))
    keys = list(tex_by_block)
    r = subprocess.run(["node", os.path.join(HERE, "tools", "katex-mathml.mjs")], input=json.dumps([tex_by_block[k] for k in keys]),
                       capture_output=True, text=True, cwd=HERE)
    if r.returncode != 0:
        raise SystemExit("KaTeX falhou:\n" + r.stderr[-2000:])
    ml = dict(zip(keys, json.loads(r.stdout)))
    out = {}
    for name, html in pages.items():
        out[name] = EQ_RE.sub(lambda m: '<div class="eq">' + ml[m.group(1)] + "</div>", html)
    return out
