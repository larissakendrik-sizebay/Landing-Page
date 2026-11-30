# Landing Page · Material Rico · Calendário de Moda 2027 · PT

Documentação completa da versão **PT** (concluída). Serve de base para refazer tudo em **EN**.
Sizebay · RD Station · LP implementada **bloco por bloco** (HTML + CSS) a partir do Figma.

## 1. Links de referência

| O quê | Link |
|---|---|
| Figma da LP (PT, página finalizada) | https://www.figma.com/design/eITkDttfz0x9CtWd66Yu2n/Landing-Page?node-id=1018-932 |
| Figma da LP (**tradução EN**, ponto de partida da versão EN) | https://www.figma.com/design/eITkDttfz0x9CtWd66Yu2n/Landing-Page?node-id=1046-1407 |
| Ebook / KV (PT) | https://www.figma.com/design/TbdVrBrTkC3x44FPJWIIvU/Materiais-ricos?node-id=2275-56 |
| Copy (PT) | https://docs.google.com/document/d/1bBvWYeYOTAWDVFWRpDuw9sudhuoaokFpm_k3Itf4-6E |
| LP no RD (PT) | "[MATERIAL RICO] Calendário de Moda 2027", id 9508238, identificador `material-rico-calendario-de-moda-2027` (estava NÃO publicada quando consultei) |

## 2. Estrutura da página (ordem)

| # | Bloco | Arquivo | Onde colar no RD | O que é |
|---|---|---|---|---|
| 1 | Faixa em loop | `blocks/01-faixa.html` | Componente HTML | Faixa rosa "e-book ✦ calendário DE MODA" que anda **sempre para a direita**, ritmo constante (não reage ao scroll), pausa no hover |
| 2 | Hero | `blocks/02-hero.html` | Componente HTML | Logo, título (3 linhas no desktop), subtítulo, botão "Baixar grátis" (leva ao formulário), mockup do ebook, fundo escuro com textura |
| 3 | Para quem é | `blocks/03-para-quem-e.html` | Componente HTML | Título + subtítulo, 4 cards pretos, botão "Baixar meu calendário" (leva ao formulário) |
| 4 | Aproveite melhor cada oportunidade | `blocks/04-planeje-antes.html` | Componente HTML | Leque de 4 páginas do ebook + lista numerada de 4 itens |
| 5 | CTA final + formulário | `blocks/05-css-rd.css` | **Edição Avançada → CSS** | Foto de fundo e estrutura montadas **no editor do RD**; só o CSS é nosso (card, título, formulário nativo) |
| 6 | Rodapé | `blocks/06-rodape.html` | Componente HTML | Logo Sizebay, logo do calendário, botão Topo, texto institucional, 4 redes |

Outros arquivos: `blocks/05-css-rd-minimo.css` (versão mínima de segurança do CSS do bloco 5: só cor/borda/fonte, zero layout), `CLAUDE.md` (regras de trabalho), `assets/star.svg` (não usado).

### Elementos nativos do RD (bloco 5)

| Elemento | ID | Observação |
|---|---|---|
| Card preto (caixa que envolve título + formulário) | `#rd-box-mwxs78b1` | Alvo do botão da hero e do bloco 3 |
| Título nativo | `#rd-text-mwxu2l3a` | Texto: "Baixe gratuitamente o Calendário de Moda 2027" |
| Formulário nativo (2 colunas, montado no RD) | `#rd-form-joq3m2m5` / classe `.rd-form` | Campos: Nome, Email, Empresa, Cargo + pergunta anti-spam do RD ("1 + 6 = ?"). Texto do botão definido no RD: "Quero meu calendário" |

> Na versão EN o RD vai gerar **IDs novos** (outra LP, outro formulário): refazer o CSS trocando os 3 IDs.

## 3. Tokens de design

| Token | Valor |
|---|---|
| Escuro | `#202329` |
| Rosa | `#FF9ACB` (hover `#FFB0D7`) |
| Campos | fundo `#F0F4F7`, borda `#DDE7EE`, raio 12px |
| Texto secundário | `rgba(255,255,255,.8)` sobre escuro; `#434A50` sobre claro |
| Títulos | Anton, caixa alta, 48px, line-height 1.2, letter-spacing -1.0112px |
| Corpo | Outfit (300/400/500/600) |
| Botões / etiquetas | Instrument Sans Bold, 18px, caixa alta, letter-spacing 1.6px |
| Container | 1080px centralizado (canvas 1920px) |

**Tamanho de título padrão (todas as seções):** desktop 48px; tablet (768–899px) `clamp(24px, 7.2vw, 48px)`; **celular (≤767px) `clamp(28px, 8.6vw, 48px)` em todas as seções, igual ao título do formulário** (≈34px em 390px), com `!important`. Exceção: o bloco 4 encolhe entre ~900 e 1040px porque a coluna do texto fica estreita. O título do formulário (nativo) usa `clamp(28px, 8.6vw, 48px)`.

**Botões de CTA** (hero, bloco 3, formulário): pílula rosa, texto `#202329`, seta ↗; no hover clareia, sobe 2px com sombra e a seta sai pela diagonal enquanto outra entra (no formulário, por CSS, a seta só se desloca).

## 4. Imagens hospedadas no RD (PT)

| Uso | URL |
|---|---|
| Hero · fundo (WebP 3840×1600) — **sem texto, reaproveitável** | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$4tpaoklllts` |
| Hero · mockup da revista (WebP transparente 1258×1336) — **tem capa em PT** | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$qbui5flu52` |
| Bloco 4 · capa (748×1000, sombra embutida) — **PT** | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$xhj7f32ekrm` |
| Bloco 4 · página rosa (usada 2×) — **PT** | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$tw0kh085e28` |
| Bloco 4 · página Janeiro — **PT** | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$trplsdqx9h` |
| Bloco 5 · foto de fundo da seção (livro aberto) | configurada direto na seção do RD |

Imagens com sombra embutida: o cartão fica dentro de margem transparente; no CSS zerar `box-shadow`/`border-radius` e restringir o hover à área visível (`.cm27-pg__hit`).

## 5. Links do rodapé (PT)

| Rede | URL |
|---|---|
| Site / logo Sizebay | https://sizebay.com/pt/ |
| Instagram | https://www.instagram.com/sizebay/ |
| LinkedIn | https://br.linkedin.com/company/sizebay |
| YouTube | https://www.youtube.com/@Sizebay/videos |

Todos `target="_blank" rel="noopener noreferrer"` com `aria-label`.

## 6. Inventário de textos (PT → traduzir para EN)

Conferir cada item contra o Figma EN. Textos dentro de SVG (logos) **não** são editáveis aqui: precisam de SVG novo.

### Bloco 1 · Faixa
- `e-book`
- `calendário DE MODA`

### Bloco 2 · Hero
- Título (3 linhas desktop, `<br>` nas quebras): `As datas que movimentam | o universo da moda, | reunidos em um só lugar`
- Subtítulo: `Planeje compras, coleções e campanhas com mais estratégia. Tenha acesso a um **calendário completo** com as principais semanas de moda, feiras de negócios, lançamentos de coleções e datas comerciais de **2027.**`
- Botão: `Baixar grátis`
- `aria-label` do logo: `Calendário de Moda 2027`
- `alt` do mockup: `Mockup do e-book Calendário de Moda 2027 aberto sobre a revista`
- Logo "calendário DE MODA" + selo 2027: **SVG** (precisa da versão EN)

### Bloco 3 · Para quem é
- Título: `Para quem é o Calendário de Moda 2027?`
- Subtítulo: `Um guia essencial para quem trabalha com moda e quer se antecipar aos movimentos do mercado.`
- Card 01: `Gestores de | e-commerce` — `Planeje campanhas, lançamentos e ações comerciais com antecedência.`
- Card 02: `Compradores e profissionais de produto` — `Acompanhe semanas de moda, feiras e oportunidades para planejar coleções e compras.`
- Card 03: `Times de marketing` — `Organize o calendário de campanhas e aproveite as principais datas do varejo de moda.`
- Card 04: `Varejistas e marcas de moda` — `Tenha uma visão estratégica do ano para tomar decisões mais bem planejadas.`
- Botão: `Baixar meu calendário`

### Bloco 4 · Aproveite melhor cada oportunidade
- Título (`<br>` na quebra): `Aproveite melhor | cada oportunidade`
- Subtítulo: `Com as principais datas do setor organizadas em um só lugar, fica mais fácil:`
- Itens: `Antecipar tendências e movimentos do mercado.` · `Organizar compras, estoque e lançamentos.` · `Planejar campanhas com mais antecedência.` · `Identificar oportunidades comerciais ao longo do ano.`
- `alt` das 4 páginas: `Página do e-book Calendário de Moda 2027` · `Página de janeiro com semanas de moda e feiras` · `Página de conclusão do e-book` · `Capa do e-book Calendário de Moda 2027`
- As 4 imagens contêm texto do ebook em PT: **precisam ser regeradas a partir do ebook EN**

### Bloco 5 · Formulário (textos configurados no RD)
- Título: `Baixe gratuitamente o Calendário de Moda 2027`
- Rótulos: `Nome*` · `Email*` · `Empresa*` · `Cargo*` · pergunta anti-spam do RD
- Botão: `Quero meu calendário` (CSS coloca em maiúsculas e adiciona a seta)

### Bloco 6 · Rodapé
- Botão: `Topo` (`aria-label`: `Voltar ao topo`)
- Texto: `Há mais de uma década, desenvolvemos tecnologia e inteligência para transformar a experiência de compra no e-commerce de moda.`
- `aria-label`s: `Sizebay (abre em nova aba)` · `Calendário de Moda 2027` · `Site da Sizebay (abre em nova aba)` · `Instagram da Sizebay (abre em nova aba)` · `LinkedIn da Sizebay (abre em nova aba)` · `YouTube da Sizebay (abre em nova aba)`
- Logo Sizebay e logo do calendário: **SVG** (o do calendário precisa da versão EN)

## 7. Regras de trabalho (decisões do usuário e padrões)

**Entrega**
- Todo HTML sai **com animações e interações** e **mobile no mesmo código**.
- **Todo CSS num único arquivo** `.css` (Edição Avançada), sempre enviado como arquivo.
- O usuário copia os arquivos da lista **"Saídas"** do chat: cada arquivo ali é uma **cópia congelada**. Toda vez que um arquivo mudar, **reenviar** e avisar qual é o novo (isso já causou "não mudou nada").

**Visual (decidido pelo usuário)**
- Hero no **tamanho do design (800px)**: uma versão que encolhia pela altura da tela foi **rejeitada**; não refazer.
- Título da hero em **3 linhas** no desktop; coluna de texto de 485px; subtítulo na mesma largura do título.
- Faixa: **só para a direita**, ritmo independente do scroll, fonte 25px/altura ~50px (desktop), 17px/38px (celular).
- **Celular:** logo, título e subtítulo **centralizados** nas seções, margem lateral de **32px**; **exceções à esquerda**: conteúdo dos cards pretos do bloco 3 e título/subtítulo/lista do bloco 4.
- Rodapé no celular: logo Sizebay **pequena (96px)**, logo do calendário **grande (até 290px)**, tudo centralizado.
- Botão do bloco 3 e da hero levam ao card do formulário (`#rd-box-mwxs78b1`).

**Formulário nativo do RD (não recriar, só estilizar)**
- O CSS só mexe em **aparência** (cor, borda, cantos, fonte). **Nunca** definir largura/altura/margem/layout do formulário montado no RD (já desfez as 2 colunas e "quebrou a página").
- Regras de **botão** (única exceção de tamanho): altura automática (mín. 52px), padding vertical 14px, `align-items/justify-content: center`, fonte 18px (16px no celular), seta com `1.2em`. **Não** forçar `display:flex/block !important` em `button`.
- Todos os seletores começam pelo ID/classe do alvo (nada global). Plano, sem `:is()`, `:has()`, `@supports`.

## 8. Lições técnicas (evitar repetir)

1. **Prefixar tudo por bloco** (classes, `@keyframes`, variáveis): os blocos convivem na mesma página. Já houve colisão: `.cm27-br {display:none}` do bloco 3 escondia as quebras do título da hero; animações com o mesmo nome se sobrescreviam. Exceção segura: `.cm27-w`.
2. **Full-bleed**: o RD envolve cada bloco em seção > linha > coluna > componente. Blocos de largura total usam `width:100vw` + JS que mede `getBoundingClientRect().left` e aplica `margin-left` negativo. O JS só altera o próprio bloco.
3. **Folgas em volta da faixa**: zerar padding/margem vertical **só dos invólucros com um único filho** e parar no primeiro contêiner com outros elementos (`flush()`).
4. **Nunca escondido por JS**: conteúdo visível por padrão; JS só adiciona a animação; garantia por timeout (4,5–6s) se o `IntersectionObserver` falhar; `animation-fill-mode: backwards` (nunca `both`/`forwards`, que travam `transform`).
5. **Sem `container-type` / `animation-timeline: view()`** em blocos do RD: colapsam a largura ou deixam o conteúdo invisível dentro de contêineres com `overflow:hidden`.
6. **Texto com `white-space: nowrap` ou `min-width` grande** faz o RD **empilhar colunas**. Em coluna estreita, usar fonte menor com JS de ajuste em vez de `nowrap`.
7. **Margens negativas no fim de um texto** (para imitar o `text-box-trim` do Figma) cortam a última linha em wrappers com `overflow:hidden`: dar folga.
8. Regras do RD costumam vencer: alinhamento e propriedades críticas do mobile com **`!important`** (e, quando crítico, também **estilo inline**).
9. **Links internos** apontam para ids que existem no RD (`#rd-box-mwxs78b1`): funcionam até sem JS; o JS só acrescenta rolagem suave e foco no 1º campo.
10. **Imagens do RD com sombra embutida** (cartão dentro de margem transparente): ajustar tamanho/posição, zerar sombra no CSS, hover só na área visível.
11. **Fontes**: Anton, Outfit, Instrument Sans e Instrument Serif via Google Fonts; cada bloco carrega as suas. No CSS do bloco 5, `@import` no topo (se o RD ignorar, as fontes vêm dos outros blocos).
12. **Sem acesso ao HTML real do RD**: estilizar com seletores `.bricks-form__*` **e** genéricos (`label`, `input`, `select`, `button`) e testar contra um formulário simulado com estilos "hostis".
13. Para nomes de arquivo ou ids novos: sempre auditar que **nenhum seletor é global** e que o navegador aceita todas as regras (contagem de regras aceitas = regras do arquivo).

## 9. Como testar antes de entregar

- Chromium (Playwright), larguras 1920, 1536, 1366, 1024, 900, 768, 390, 360 e 320.
- Página com **todos os blocos juntos**, rolando do início ao fim (dispara animações).
- Verificar: sem erros no console, sem scroll horizontal, títulos com o nº de linhas esperado, alinhamento (centro/esquerda), hover, `prefers-reduced-motion`, sem JS, contêiner recuado simulando o RD, CSS global "hostil" (forçando `text-align`, `letter-spacing`, `button{width:280px}` etc.).
- Formulário: medir cada campo/rótulo/botão **com e sem** o CSS (diferença deve ser 0 nos campos).
- Entrega: arquivo final no chat (SendUserFile) + aviso de qual é o novo.

## 10. Roteiro para refazer em EN

1. Ler o Figma EN (link da seção 1) com `get_design_context`/`get_screenshot`, bloco a bloco, e **comparar com o PT**: diferenças de copy, de quebras de linha, de largura (inglês costuma ser mais curto/longo que PT).
2. Copiar os 5 HTMLs + o CSS para a versão EN (ex.: `blocks-en/01-faixa.html` …), trocando **só** os textos da seção 6 (e `lang`, `alt`, `aria-label`).
3. **Ajustar as quebras de linha** do título da hero (3 linhas) e do bloco 4 (2 linhas) à nova copy: medir a largura de cada linha em Anton 48px (a coluna do texto da hero tem 485px; a do bloco 4 tem 408px).
4. **Assets que têm texto em PT e precisam de versão EN**: logo "calendário DE MODA" (SVG da hero e do rodapé), mockup da hero, as 4 páginas do leque (regerar do ebook EN), selo "2027" (igual). O fundo da hero e a foto da seção do formulário podem ser reaproveitados.
5. Subir as imagens EN no RD e trocar as URLs (seção 4); manter as proporções e o enquadramento das imagens com sombra embutida (cartão 605×858 dentro de 748×1000).
6. **Links do rodapé**: trocar `https://sizebay.com/pt/` pela versão EN do site; confirmar os perfis (LinkedIn `br.linkedin.com` e outros) com o time.
7. **Formulário EN**: criar o formulário/LP no RD, anotar os **3 IDs novos** (card, título, formulário) e regerar o CSS trocando os IDs; botão do RD com o texto EN em maiúsculas via CSS.
8. Botões de CTA: manter `href="#<id do card>"` com o ID novo do card EN.
9. Rodar a checklist da seção 9 e **reenviar todos os arquivos** (cada um com legenda de versão).
10. Atualizar este documento com o que for diferente no EN.

## 11. Arquivos do projeto

```
lp-calendario/
├── CLAUDE.md                                   regras permanentes de trabalho
├── landing-page-material-rico_calendario-de-moda-2027_PT.md   este documento
├── assets/star.svg                             (não usado)
└── blocks/
    ├── 01-faixa.html
    ├── 02-hero.html
    ├── 03-para-quem-e.html
    ├── 04-planeje-antes.html
    ├── 05-css-rd.css                           CSS do bloco 5 (card + título + formulário)
    ├── 05-css-rd-minimo.css                    versão mínima de segurança
    └── 06-rodape.html
```

## 12. Versão EN (feita) · `blocks-en/` e `assets-en/`

Copy tirada do Figma EN (nó 1046:1407). Mesmos 6 blocos, mesma estrutura e comportamento da PT. Pastas do repositório: `blocks/` = PT, `blocks-en/` = EN, `assets-en/` = imagens e SVGs EN.

| Arquivo EN | Observação |
|---|---|
| `blocks-en/01-faixa.html` | "e-book ✦ Fashion Calendar" |
| `blocks-en/02-hero.html` | Título em 2 linhas ("The dates that move / fashion, all in one place"), botão "I want my calendar", logo EN em SVG, mockup EN |
| `blocks-en/03-para-quem-e.html` | "Who is the Fashion Calendar 2027 for?" + 4 cards + "Download my calendar" |
| `blocks-en/04-planeje-antes.html` | "Make the most of every opportunity" + leque com páginas EN |
| `blocks-en/05-css-rd.css` (+ `-minimo`) | Mesmo CSS da PT, com os mesmos IDs (a LP EN é importada da PT) |
| `blocks-en/06-rodape.html` | Logo EN; Instagram `sizebay.global`; site `sizebay.com/en/`; LinkedIn e YouTube iguais à PT |

**Imagens EN já no RD (conta 933370):**

| Uso | URL |
|---|---|
| Hero · mockup | `https://d335luupugsy2.cloudfront.net/cms/files/933370/1795785235/$yuwyxb64vnm` |
| Bloco 4 · capa | `https://d335luupugsy2.cloudfront.net/cms/files/933370/1795785235/$18qtphfqj7i` |
| Bloco 4 · página rosa (usada 2×) | `https://d335luupugsy2.cloudfront.net/cms/files/933370/1795785235/$w4t3baucqsp` |
| Bloco 4 · página branca (January) | `https://d335luupugsy2.cloudfront.net/cms/files/933370/1795785235/$xdltv7m4i09` |
| Hero · fundo | o mesmo da PT (`933366/1795703368/$4tpaoklllts`, sem texto) |

Os originais estão em `assets-en/` (`hero-mockup-en.webp`, `leque-capa-en.webp`, `leque-rosa-en.webp`, `leque-january-en.webp`; logo vetorizada `logo-calendar-en.svg` e selo `tag-2027-en.svg`).

**IDs do formulário:** a LP EN é importada a partir da PT, então os IDs ficam os mesmos (`#rd-box-mwxs78b1`, `#rd-text-mwxu2l3a`, `#rd-form-joq3m2m5`). Nenhuma troca é necessária nos blocos 2, 3 e 5. Só os rótulos do formulário precisam ser configurados em inglês no próprio RD (Name, Corporate email, Company, Role; botão "Download my calendar").

**Diferenças em relação ao Figma EN:** os cards do bloco 3 começam em minúscula no Figma e em maiúscula no HTML; o botão do rodapé diz "TOPO" no Figma e "Top" no HTML.

**Como foi feito:** a logo EN foi vetorizada a partir de um print do Figma (não é o vetor original); as páginas do leque vêm do e-book EN (páginas 1, 3, 4 e 32), encaixadas no molde das imagens PT (605×858 dentro de 748×1000, com sombra embutida).

## 13. Ajustes finais de celular (PT e EN) e entrega

- **Títulos (≤767px):** hero, bloco 3 e bloco 4 usam `clamp(28px, 8.6vw, 48px) !important`, o mesmo do título do formulário. Está num bloco `@media (max-width: 767px)` no fim do `<style>` de cada arquivo.
- **Bloco 3:** título e subtítulo à esquerda no celular (`!important`); no computador continuam centralizados. Conteúdo dos cards à esquerda.
- **Hero EN:** logo, título, texto e botão à esquerda no celular (a hero PT segue centralizada no celular).
- **Entrega:** todo HTML/CSS é entregue numa página Artifact com **Ver como ficou** (computador/celular) e **Copiar código**, sem download. Páginas atuais: PT https://claude.ai/artifact/SrdE7Z3i52NE4wkwj9MJap · EN https://claude.ai/artifact/Fg7fNNJpZUXubcSeshi7CF. Gerador em `tools/` (`page2.tpl` + `build_pv.py`): republicar o mesmo arquivo mantém a URL.
- **Repositório:** `larissakendrik-sizebay/Landing-Page`, branch `claude/youthful-ramanujan-nxeu4d`, pasta `calendario-de-moda-2027/`.

## 14. Página de obrigada (PT e EN) · `typ/` e `typ-en/`

Figma: PT nó 1064:2 ("TYP PT") · EN nó 1067:3638 ("TYP EN"), no arquivo Landing Page. Quatro blocos, nesta ordem:

| # | Arquivo | O que é |
|---|---|---|
| 1 | `01-faixa.html` | Faixa rosa (igual à da LP do idioma) |
| 2 | `02-hero-obrigada.html` | Logo, título ("Seu calendário já está disponível!" / "Your calendar is now available!"), texto, botão que baixa o PDF e o leque de páginas |
| 3 | `03-outros-materiais.html` | "Achamos que você também vai gostar" / "We think you'll like these": 2 cards (imagem, título, texto, botão) |
| 4 | `04-rodape.html` / `06-rodape.html` | Rodapé (igual ao da LP do idioma) |

- **PDF:** o botão da hero usa `href="COLE-AQUI-O-LINK-DO-PDF"` com `download`. Trocar pelo link real (um para PT, um para EN). Se o PDF estiver em outro domínio, o navegador pode abrir em vez de baixar.
- **Imagens PT dos cards (RD, conta 933366):** custo da incerteza `$6m4vhsxflg7` · anatomia `$t1jzg2m3k4` (base `.../cms/files/933366/1795797871/`).
- **Imagens EN dos cards (RD, conta 933370):** custo da incerteza `$xkorslq200g` · anatomia `$0q3u52nxyfl8` (base `.../cms/files/933370/1795799073/`). Originais em `typ-en/assets/`.
- **Leque EN na hero:** mesmas imagens do bloco 4 da LP EN.
- **Links dos botões dos cards:** PT `conteudos.sizebay.com/e-book-o-custo-da-incerteza` e `.../anatomia-da-pagina-de-produto-de-sucesso` · EN `contents.sizebay.com/e-book-the-cost-of-sizing-uncertainty` e `.../anatomy-of-a-high-converting-product-page`.
- **Entrada em sequência nos cards:** imagem (revela), título, texto e botão; segundo card 0,2s depois.
- Páginas de cópia: PT https://claude.ai/artifact/BBty5Umd6tckG6C6hUNUje · EN https://claude.ai/artifact/2DFCpkL1HU1x3h8fF6e4hg
- Detalhe técnico: `.cm27-w` da obrigada tem folga em cima para não cortar acentos (Ê, Á).

## 15. Estado final e forma de trabalho

- **Concluído:** LP PT e EN (6 blocos cada) e página de obrigada PT e EN (4 blocos cada). Repositório: `larissakendrik-sizebay/Landing-Page`, branch `claude/youthful-ramanujan-nxeu4d`, pasta `calendario-de-moda-2027/` (`blocks/`, `blocks-en/`, `typ/`, `typ-en/`, `assets*/`, `tools/`).
- **Pendente:** colar o link do PDF no botão da hero da obrigada (PT e EN); configurar os rótulos do formulário EN no RD.
- **Apresentação do HTML (aprovada):** página Artifact por página/idioma, com **Ver como ficou** (computador/celular) e **Copiar código** por bloco, avisos do que trocar antes de colar, e resumo no chat do que mudou e do que foi testado. Seguir assim nas próximas páginas.
- **Lições desta etapa:** conferir sempre a hierarquia de títulos com acentos (Ê, Á) dentro de máscaras de animação (dar folga em cima); cards lado a lado com `align-items: stretch` e botão com `margin-top:auto`; screenshots do Figma podem mostrar a edição anterior (esperar um instante e conferir de novo).

## 16. Entrada só ao rolar (PT e TYP PT feitos; EN pendente)

- **Regra:** a animação de entrada de cada bloco só começa quando o visitante rola até ele. Nada anima antes disso, mesmo que a página fique parada por muito tempo.
- **Como:** função `whenVisible(el, cb)` dentro do script de cada bloco (IntersectionObserver com margem de 12% embaixo + verificação na rolagem como reserva, **sem timers**). Antes, os blocos 3, 4 e o rodapé tinham "garantias" com timer de 4,5 a 6s que disparavam a entrada fora da tela.
- **Hero:** anima ao carregar se estiver visível; se o visitante chegar rolado, anima quando voltar a ela.
- **Aplicado em:** `blocks/` (hero, para quem é, aproveite melhor, rodapé), `typ/blocks/` e `typ-en/blocks/` (hero, outros materiais, rodapé). A LP EN (`blocks-en/`) e a obrigada EN (`typ-en/`) também já foram atualizadas.
- **Cada elemento anima quando ELE chega na tela (obrigada, bloco "outros materiais", PT e EN):** o título e cada card têm o próprio `whenVisible`. No celular, onde os cards ficam empilhados (bloco com ~1500px), o 2º card só anima quando o visitante rola até ele; antes todo o bloco animava junto assim que o topo aparecia. No celular os cards não esperam a fila (`--i: 0`). **Pendente:** o mesmo para os blocos altos da LP (`03-para-quem-e`, `04-planeje-antes`), se pedido.
- **Teste:** página parada 8s sem rolar (só a hero animada), depois rolar até cada bloco (cada um anima ao chegar), em 1440 e 390px.

## 17. Entrada do formulário e da seção ao rolar (dentro do `05-css-rd.css`)

- A entrada fica **no próprio CSS do bloco 5** (um arquivo só, Edição Avançada → CSS), sem JavaScript. A aparência do formulário não mudou. Duas etapas: (1) a seção `#rd-section-mwxscreo` (imagem de fundo) é **revelada de cima para baixo** (`clip-path` + fade) e (2) o **card `#rd-box-mwxs78b1` inteiro** (título, campos e botão juntos) sobe e aparece de uma vez.
- Técnica: animação ligada à rolagem (`animation-timeline: view()` com linha do tempo nomeada na seção). Só anima `opacity`, `clip-path`, `translate` e `scale` (o hover do botão, que usa `transform`, continua igual). A animação da seção usa `!important` para vencer estilos do RD. Dentro de `@supports`: navegadores sem suporte mostram tudo normalmente.
- **Risco conhecido:** se algum elemento acima da seção no RD tiver `overflow` (hidden/auto), a linha do tempo "gruda" nele e a animação trava (elementos ficam semi-apagados). Testado em Chromium: sem wrapper com overflow funciona; com wrapper com overflow trava. **Testar no Pré-visualizar do RD.** Plano B: o componente HTML com JavaScript (`tools/fallback-js/05-form-entrada.html`), que anima ao chegar na tela por IntersectionObserver e já foi aprovado no RD.
- O componente HTML antigo e o CSS novo não devem ficar juntos na página (se colou o componente, apague).

## 18. Regra permanente: animações Scroll-Triggered

- **Toda animação de entrada de landing page é Scroll-Triggered:** cada seção (e cada elemento de blocos altos) inicia a animação **somente quando entra no viewport**, independentemente de quanto tempo o visitante levou para chegar até ela. Nada anima no carregamento nem por timer (exceto a hero, 1º bloco, se estiver visível).
- Implementação, proibições, testes e status estão em `CLAUDE.md` ("Animações de entrada: Scroll-Triggered"). Elementos nativos do RD usam animação ligada à rolagem em CSS (seção 17).
- **Pendente de aplicar:** gatilho por elemento nos blocos altos da LP (`03-para-quem-e`, `04-planeje-antes`), em PT e EN. (A entrada só ao rolar por bloco já vale em todas as páginas e idiomas.)
- **Correção do rodapé (animava antes de o visitante chegar):** `whenVisible` agora só "arma" depois do `load` + 500ms (o layout do RD muda de altura enquanto imagens, fontes e o formulário carregam, e o rodapé podia ser tratado como visível cedo demais). Aplicado em todos os blocos com entrada (LP PT/EN e obrigada PT/EN); a hero não espera o `load`. Teste novo: layout que só cresce depois de 300ms; o rodapé não anima até rolar.

## 19. Download do PDF na hero da obrigada (automático + botão)

- **Links dos PDFs (RD, conta 933366):** PT `https://d335luupugsy2.cloudfront.net/cms%2Ffiles%2F933366%2F1796039247E-BOOK_Calendrio_de_Moda_2027.pdf` · EN `https://d335luupugsy2.cloudfront.net/cms%2Ffiles%2F933366%2F1796039316E-BOOK_2027_Fashion_Retail_Calendar.pdf`. Já estão no `href` do botão de `typ/blocks/02-hero-obrigada.html` e `typ-en/blocks/02-hero-obrigada.html`.
- **Download automático:** ao abrir a página o PDF é baixado sozinho (após 0,9s), **uma vez por visita** (guarda em `sessionStorage`; recarregar não baixa de novo). O botão "Baixar agora" baixa de novo quando clicado. Para desligar o automático: `var AUTO_DOWNLOAD = false;` no script da hero.
- **Como funciona:** o `download` do HTML só força download no mesmo domínio; como o PDF está no CDN do RD (outro domínio), o script baixa o arquivo com `fetch` e o salva como download (nome de `download="..."`: PT `calendario-de-moda-2027.pdf`, EN `fashion-retail-calendar-2027.pdf`). O CDN libera CORS (`access-control-allow-origin: *`) para `conteudos.sizebay.com`/`contents.sizebay.com`. Se o `fetch` falhar, o clique no botão abre o PDF em nova aba; o automático simplesmente não faz nada.
- **Limites dos navegadores:** o automático pode ser bloqueado em alguns (ex.: Safari no iPhone exige um toque); o botão sempre funciona.
- **Testado** em Chromium contra os PDFs reais (simulando o domínio `conteudos.sizebay.com`): abre e baixa sozinho, recarregar não baixa de novo, clique baixa de novo; PT e EN.
