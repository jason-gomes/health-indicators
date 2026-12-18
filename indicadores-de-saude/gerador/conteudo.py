"""Lê o arquivo conteudo.txt (todo o texto do site) e devolve estruturas prontas para o gen.py.

Formato (veja o cabeçalho do próprio conteudo.txt):
  linhas que começam com "##" são comentários e são ignoradas;
  linhas que começam com "@@" são marcadores; todo o resto é texto.
"""
import os, re

ARQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "conteudo.txt")

def _paras(texto):
    return [p.strip() for p in re.split(r"\n\s*\n", texto.strip()) if p.strip()]

def carregar(caminho=ARQ):
    with open(caminho, encoding="utf-8") as f:
        linhas = f.read().split("\n")
    partes, glob = [], {}
    parte = bloco = topico = None
    corpo_alvo, corpo = None, []

    def fechar():
        nonlocal corpo_alvo, corpo
        if corpo_alvo is not None:
            txt = "\n".join(corpo).strip("\n")
            kind, dest, key = corpo_alvo
            if kind == "global":
                glob[key] = txt
            else:
                dest[key] = txt
        corpo_alvo, corpo = None, []

    for n, linha in enumerate(linhas, 1):
        if linha.startswith("##"):
            continue
        m = re.match(r"^@@\s*([\w-]+)\s*:?\s*(.*)$", linha)
        if not m:
            if corpo_alvo is not None:
                corpo.append(linha)
            elif linha.strip():
                raise SystemExit(f"conteudo.txt, linha {n}: texto fora de um marcador: {linha[:60]!r}")
            continue
        nome, valor = m.group(1).lower(), m.group(2).strip()
        fechar()
        if nome == "parte":
            parte = dict(id=valor, refs=[], blocos=[])
            partes.append(parte); bloco = topico = None
        elif nome in ("arquivo", "titulo-pt", "titulo-en", "resumo-pt", "resumo-en"):
            parte[nome] = valor
        elif nome == "referencia":
            parte["refs"].append(valor)
        elif nome == "bloco-pt":
            bloco = dict(pt=valor, en="", topicos=[]); parte["blocos"].append(bloco); topico = None
        elif nome == "bloco-en":
            bloco["en"] = valor
        elif nome == "topico":
            topico = dict(id=valor, title=["", ""], pt="", en=""); bloco["topicos"].append(topico)
        elif nome == "topico-titulo-pt":
            topico["title"][0] = valor
        elif nome == "topico-titulo-en":
            topico["title"][1] = valor
        elif nome in ("pt", "en"):
            corpo_alvo = ("topico", topico, nome)
        elif nome in ("inicio-pt", "inicio-en", "sobre-pt", "sobre-en", "ia-pt", "ia-en"):
            corpo_alvo = ("global", None, nome)
        else:
            raise SystemExit(f"conteudo.txt, linha {n}: marcador desconhecido: @@ {nome}")
    fechar()
    for p in partes:
        for b in p["blocos"]:
            for t in b["topicos"]:
                t["title"] = tuple(t["title"])
                for k in ("pt", "en"):
                    if not t[k].strip():
                        raise SystemExit(f"conteudo.txt: o tópico {t['id']} está sem texto em {k.upper()}")
    for k in ("inicio-pt", "inicio-en", "sobre-pt", "sobre-en", "ia-pt", "ia-en"):
        if k not in glob:
            raise SystemExit(f"conteudo.txt: falta a seção @@ {k}")
    return partes, dict(
        inicio_pt=_paras(glob["inicio-pt"]), inicio_en=_paras(glob["inicio-en"]),
        sobre_pt=glob["sobre-pt"], sobre_en=glob["sobre-en"],
        ia_pt=_paras(glob["ia-pt"]), ia_en=_paras(glob["ia-en"]))
