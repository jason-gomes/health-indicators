# Indicadores de Saúde: Epidemiologia, Bioestatística e Estudos em saúde

Site de estudo, bilíngue (português e inglês). Três partes, organizadas em blocos:
Epidemiologia (14 tópicos), Bioestatística (10) e Estudos em saúde (8).
É um site estático: HTML, um CSS e um JavaScript pequeno (troca de idioma e animação dos gráficos).
Não carrega nada de servidores externos. As fórmulas usam MathML e os gráficos são SVG com animação em CSS.

**Estado atual: rascunho.** Aparece uma faixa amarela no topo e a página "Sobre" tem uma nota de pendências.
Veja "Antes de publicar".

## Onde editar o texto

**Todo o texto do site está em um arquivo só: `conteudo.txt`** (português e inglês). Use a busca do editor (Ctrl+F)
para achar um trecho. O cabeçalho do arquivo explica o formato e o que não mexer (fórmulas, lugares de gráficos).
O texto é HTML simples. Linhas que começam com `##` são comentários.

Para mudar a ordem de um tópico ou de um bloco, mova o trecho inteiro dentro do `conteudo.txt`.

Depois de editar, gere as páginas de novo. É preciso ter Python 3 e Node.js. Na primeira vez, dentro da pasta `gerador`:

```
npm install
```

Para gerar:

```
cd gerador
python3 gen.py              # versão de rascunho (com a faixa amarela)
RASCUNHO=0 python3 gen.py   # versão final, sem a faixa e sem as notas de pendência
```

Isso reescreve os arquivos da pasta `public`. As contas dentro de `<div class="eq">` viram fórmulas sozinhas
(por exemplo, `a ÷ b` vira fração). O KaTeX só roda na hora de gerar.

## O que tem aqui

```
conteudo.txt            todo o texto do site (PT e EN)
public/                 tudo o que vai para o ar
  index.html            introdução e sumário
  epidemiologia.html    parte 1
  bioestatistica.html   parte 2
  estudos.html          parte 3
  sobre.html            sobre o autor e declaração de uso de IA
  assets/               site.css e site.js
  fonts/                Literata, Public Sans e STIX Two Math (subconjunto), com as licenças
  favicon.svg
  _headers              cabeçalhos de segurança e cache (a Cloudflare lê este arquivo)
gerador/                scripts que escrevem os HTML de public/ a partir do conteudo.txt
  gen.py, conteudo.py, mathify.py, tools/, package.json
wrangler.jsonc          configuração da Cloudflare Pages
LICENSE.md              licença do conteúdo (CC BY 4.0)
```

## Ver no computador

```
python3 -m http.server 8080 --directory public
```

Abra http://localhost:8080. Para ver em inglês, acrescente `?lang=en` ao endereço.
O servidor local não aplica o arquivo `_headers`; isso só acontece na Cloudflare.

## Publicar na Cloudflare Pages, pelo GitHub

O site fica numa pasta do repositório (`indicadores-de-saude`), então a configuração do projeto Pages é:

- **Pasta raiz (root directory):** `indicadores-de-saude`
- **Framework:** nenhum
- **Pasta de saída (build output directory):** `public`
- **Comando de build:** deixe em branco se você gera as páginas no seu computador e envia a pasta `public` junto.
  Se preferir que a própria Cloudflare gere as páginas a partir do `conteudo.txt` (assim basta editar o texto no GitHub),
  use: `npm --prefix gerador install && python3 gerador/gen.py`. Para a versão final, acrescente `RASCUNHO=0` antes de `python3`.
  Confira no primeiro deploy se o ambiente de build tem Python; se o build falhar por isso, volte a gerar no seu computador.

Cada envio ao GitHub gera um novo deploy. O nome do projeto na Cloudflare deve ser igual ao campo `name` do `wrangler.jsonc`.

## Antes de publicar

- Complete a página "Sobre": contatos (estão marcados na nota de pendências).
- A página "Sobre" tem uma declaração de uso de IA que diz que o autor validou o conteúdo. Revise os textos antes de publicar.
- Revise os tópicos que ainda são rascunho: determinantes sociais, história natural, mortalidade, DATASUS, transições epidemiológica e nutricional,
  tipos de variáveis, hipóteses e erros, valor Z, valor-p, intervalo de confiança, revisão, testes diagnósticos, padronização e toda a parte de Estudos em saúde.
- Os exemplos numéricos são fictícios, exceto onde o texto diz o contrário. Confira os números de cada exemplo.
- Gere a versão final com `RASCUNHO=0 python3 gen.py`.

## Licença

O conteúdo está sob Creative Commons Atribuição 4.0 (CC BY 4.0); veja `LICENSE.md`. A licença aparece no rodapé de todas as páginas.
Literata, Public Sans e STIX Two Math estão sob a SIL Open Font License; o texto das licenças está em `public/fonts`.
