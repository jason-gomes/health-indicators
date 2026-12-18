# Indicadores de Saúde: Epidemiologia e Bioestatística

Site de estudo, bilíngue (português e inglês), com o conteúdo de Indicadores de Saúde.
Três partes, organizadas em blocos: Epidemiologia (14 tópicos), Bioestatística (10) e Estudos em saúde (8).
É um site estático: HTML, um CSS e um JavaScript pequeno (troca de idioma e animação dos gráficos).
Não carrega nada de servidores externos; as fontes estão em `public/fonts`. As fórmulas usam MathML,
que os navegadores já entendem, e os gráficos são SVG com animação em CSS.

**Estado atual: rascunho.** Aparece uma faixa amarela no topo e a página "Sobre" tem uma nota de pendências.
Veja a seção "Antes de publicar".

## O que tem aqui

```
public/                 tudo o que vai para o ar
  index.html            introdução da disciplina e sumário
  epidemiologia.html    parte 1
  bioestatistica.html   parte 2
  estudos.html          parte 3: desenhos de estudo, associação e vieses
  sobre.html            sobre o autor
  assets/site.css       estilo
  assets/site.js        troca de idioma (PT/EN)
  fonts/                Literata e Public Sans, com as licenças (OFL)
  favicon.svg
  _headers              cabeçalhos de segurança e cache (a Cloudflare lê este arquivo)
gerador/                scripts em Python que escrevem os HTML de public/
  content_epi.py        texto da Epidemiologia (rascunho inicial)
  content_bio.py        texto da Bioestatística (rascunho inicial)
  content_rev_epi.py    tópicos reescritos a partir dos slides
  content_rev_bio.py    idem, Bioestatística
  content_novos_epi.py  testes diagnósticos e padronização de taxas
  content_est.py        Parte 3: Estudos em saúde
  mathify.py            converte as fórmulas dos textos em MathML
  tools/                script em Node (KaTeX) usado pelo mathify.py
  package.json          dependência para gerar as fórmulas (KaTeX)
  gen.py                monta as páginas, os gráficos e os dois idiomas
wrangler.jsonc          configuração da Cloudflare (nome do projeto e pasta publicada)
```

## Editar o conteúdo

O texto de cada tópico, em português e em inglês, está nos arquivos `content_*.py`.
Os arquivos `content_rev_*.py` têm prioridade: se um tópico aparece nos dois, vale o revisado.
Depois de editar, gere as páginas de novo, dentro da pasta `gerador`:

```
python3 gen.py              # versão de rascunho (com a faixa amarela)
RASCUNHO=0 python3 gen.py   # versão final, sem a faixa e sem as notas de pendência
```

É preciso ter Python 3 e Node.js. Na primeira vez, instale a dependência das fórmulas, dentro da pasta `gerador`:

```
npm install
```

O KaTeX só roda na hora de gerar; o site publicado não usa JavaScript para as fórmulas.
Para mudar a ordem ou os blocos de uma parte, edite as listas `EPI_BLOCKS`, `BIO_BLOCKS` e `EST_BLOCKS` no `gen.py`.
Nos textos, as contas dentro de `<div class="eq">` viram fórmulas automaticamente (por exemplo, `a ÷ b` vira fração).

## Ver no computador

```
python3 -m http.server 8080 --directory public
```

Abra http://localhost:8080. Para ver em inglês, acrescente `?lang=en` ao endereço.
O servidor local não aplica o arquivo `_headers`; isso só acontece na Cloudflare.

## Antes de publicar

- Complete a página "Sobre": contatos (estão marcados na nota de pendências).
- A página "Sobre" tem uma declaração de uso de IA que diz que o autor validou o conteúdo. Revise os textos antes de publicar.
- Revise os tópicos que ainda não partiram dos seus slides: determinantes sociais, história natural, mortalidade,
  DATASUS, transições epidemiológica e nutricional, tipos de variáveis, hipóteses e erros, valor Z, valor-p,
  intervalo de confiança e exercícios de revisão.
- Os exemplos numéricos são fictícios, exceto onde o texto diz o contrário. Confira os números de cada exemplo antes de publicar.
- Gere a versão final com `RASCUNHO=0 python3 gen.py`.

## Enviar para o GitHub

1. No GitHub, crie um repositório vazio, por exemplo `indicadores-de-saude`.
2. Nesta pasta, no terminal:

```
git init
git add .
git commit -m "Primeira versão do site"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/indicadores-de-saude.git
git push -u origin main
```

Troque `SEU-USUARIO` pelo seu nome de usuário no GitHub.

## Publicar na Cloudflare

**Opção A: pelo GitHub (recomendada).** A Cloudflare lê o repositório e publica de novo a cada `git push`.

1. No painel da Cloudflare, abra **Workers & Pages** e crie um novo aplicativo a partir de um repositório do GitHub.
2. Autorize o acesso ao repositório `indicadores-de-saude`.
3. Deixe o comando de build em branco e use `npx wrangler deploy` como comando de deploy.
4. O nome do projeto na Cloudflare precisa ser igual ao campo `name` do `wrangler.jsonc`
   (`indicadores-de-saude`). Para usar outro nome, como `indicadores`, troque nos dois lugares.
5. O endereço sai no formato `NOME.workers.dev` (ou `NOME.pages.dev`, conforme o tipo de projeto). Dá para ligar um domínio próprio depois.

**Opção B: envio direto.** No painel, em Workers & Pages, escolha criar um projeto Pages e enviar arquivos diretamente
(upload). Arraste a **pasta `public` ou o zip com o conteúdo dela na raiz**. Um projeto criado por envio direto
não pode ser ligado ao GitHub depois; para isso seria preciso criar outro projeto.

Os nomes dos botões mudam de tempos em tempos; a documentação oficial da Cloudflare tem os passos atuais.

## Licença

O conteúdo está sob Creative Commons Atribuição 4.0 (CC BY 4.0); veja `LICENSE.md`. A licença aparece no rodapé de todas as páginas.
Literata, Public Sans e STIX Two Math (subconjunto, para as fórmulas) estão sob a SIL Open Font License; o texto das licenças está em `public/fonts`.
