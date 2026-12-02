# Diretrizes gerais – Landing Pages Sizebay (RD Station)

Base: padrões já usados nos blocos `rd-*.html` deste repositório + decisões da LP UOL.
Este arquivo é vivo: novas diretrizes entram aqui.

---

## 0. Blocos da LP UOL (ordem na página)

| # | Arquivo | O que é |
|---|---|---|
| 1 | `rd-hero-uol.html` | Hero completa de tela inteira: texto, foto das quatro mulheres (PNG transparente do RD) e botão que leva ao formulário (que agora fica abaixo da hero) |
| 1a | `rd-hero-texto.html` | Texto (logos, pill, título e texto, sem botão) ao lado do formulário, quando o formulário fica na hero (parcial) |
| 1c | `rd-hero-texto-botao.html` | Hero com imagem: só o texto (logos, título, texto e botão para o formulário); a foto é outro bloco |
| 1b | `rd-formulario-texto.html` | Texto ao lado do formulário nativo, logo abaixo da hero (parcial: logos, título e texto) |
| 2 | `rd-logos-uol.html` | Faixa de logos de clientes |
| 3 | `rd-plataforma-uol.html` | Plataforma: pill, título, segmentos e 3 cards com foto |
| 4 | `rd-duvidas-uol.html` | Dúvidas: painel fixo que troca texto e imagem com a rolagem |
| 5 | `rd-beneficios-uol.html` | Benefícios: 4 números que contam + botão |
| 6 | `rd-integracao-uol.html` | Integração: foto com tamanhos/medidas interativos + 3 passos |
| 7 | `rd-final-uol.html` | Final: foto de fundo, texto e botão |
| 8 | `rd-rodape-uol.html` | Rodapé |

| – | `rd-formulario.html` | CSS do formulário nativo (`#rd-box-mnhrcpmi` / `#rd-form-mnhr520e`) |
| – | `rd-interacoes.html` | Estilo global dos botões `rd-button-*` e entrada dos componentes nativos do RD |

> Dúvidas (bloco 3): no mobile (≤900px) não há painel fixo — são 5 cards empilhados, cada um com a própria imagem; no desktop mantém o painel fixo com troca a cada rolada.
> Botões (todos, inclusive o do formulário): fundo Rosa 300 `#dfaac3` com texto Azul 900 `#07385a`, padding 12px 65px, min-height 66px, fonte 18px/700, letter-spacing .1em, seta SVG 22px; mobile 14px 28px, min-height 58px, 16px.

## 1. Processo

1. Design no Figma (arquivo **Landing-Page**), seguindo o design system abaixo.
2. Copy sempre da fonte oficial (Google Docs). Textos inventados (subtítulos, pills) são marcados e aprovados.
3. HTML montado **bloco por bloco**, pronto para colar em um bloco HTML do RD Station.
4. Todo bloco nasce com versão **desktop e mobile**.

## 2. Design system (Figma)

### Fonte
- **Outfit** em toda a interface (Regular, Medium, SemiBold, Bold). Nenhuma outra família.

### Cores
Sempre variáveis da biblioteca **Sizebay Brandbook 2026** (nunca hex solto):

| Uso | Variável |
|---|---|
| Títulos, itens ativos, fundos escuros | Azul 900 `#07385A` |
| Destaques, números, texto de pill | Azul 600 `#2F82BC` |
| Hero/áreas claras, borda de pill | Azul 100 `#D2ECFF` |
| Fundo de painéis e seções alternadas | Branco 100 `#F0F4F7` |
| Fundo de seção, cards, textos sobre escuro | Branco 50 `#FFFFFF` |
| Detalhes rosa (bolinha do pill, botão) | Rosa 200 `#ECC4D7` / Rosa 300 `#DFAAC3` |
| Painel de imagem (degradê) | Azul 500 → Azul 200 (≈23%) → Azul 50 |
| Texto de apoio | `#434A50` (sem variável na biblioteca ainda) |

Paleta da marca: tons de **azul e rosa**. Não usar verde.

### Tipografia
| Elemento | Estilo |
|---|---|
| Título de seção (H1/H2) | Outfit Medium 46, linha 120%, Azul 900 |
| Subtítulo / texto de apoio | Outfit Regular 20 / 30, `#434A50` |
| Pill (eyebrow) | Outfit Medium 15, Azul 600, sem caixa alta |
| Título de item/card | Outfit SemiBold 26 / 32 |
| Corpo | Outfit Regular 16 / 23 |
| Número do item | Outfit Medium 20, Azul 600 |
| Números de destaque | Outfit SemiBold 92 |
| Botão | Outfit SemiBold 20 |

### Layout e espaçamento
- Largura da página: 1920. Container de conteúdo: **1370** (margens de 275).
- Padding vertical das seções: **110**.
- Cabeçalho de seção: pill → título (gap 28) com subtítulo à direita, alinhado à base do título.
- Painel de conteúdo: padding 33, gap 34.

### Raios
Painel 44 · cards/itens 32 · badge numérico 18 · pill e botões 100.

### Componentes padrão
- **Pill:** fundo Branco 50, borda Azul 100 (1,5), bolinha Rosa 200, padding 8/18.
- **Lista numerada + imagem:** item ativo em Azul 900 com texto branco; demais sem fundo; número em badge 60×60 branco.
- **Hero:** título + texto à esquerda, formulário à direita.
- **Formulário:** campos do RD (Nome, Email, Telefone, Empresa, Website, Operação, nicho, consentimento).
- **Botões:** contraste alto (texto legível sobre o fundo do botão). Evitar texto branco sobre rosa claro.

## 3. HTML para RD Station

### Estrutura
- **Um bloco global** (`rd-interacoes.html`), colado no fim da página: botões, entrada ao rolar, hovers, estilo do formulário.
- **Um bloco por componente**, com CSS dentro do próprio bloco e prefixo `sbz-` nas classes.
- Cada bloco se basta: `<style>` + HTML + `<script>` (quando precisa), sem dependências externas além da fonte.
- Fonte: Outfit via Google Fonts (`preconnect` + `display=swap`).

### Entrada ao rolar (regra principal)
- O efeito **começa quando o bloco entra na tela**, nunca no carregamento da página.
- `IntersectionObserver` com limiar ≈ 12%.
- Efeito padrão: fade + subida de ~28px, 0,7s, `cubic-bezier(.2,.7,.2,1)`.
- Elementos irmãos entram escalonados (~90ms de diferença, no máximo 5 passos).
- Roda uma vez por elemento (depois de revelado, deixa de ser observado).
- **Garantia:** checagem por posição em `scroll`, `resize` e `load` (e 1,2s/3,5s depois), para nada ficar escondido dentro de containers cortados.
- Se o script for bloqueado ou o navegador não tiver `IntersectionObserver`, tudo permanece visível.
- Números de destaque sobem contando de 0 até o valor (~1,1s) quando o bloco aparece.
- Classes: `sbz-pre` (estado inicial), `sbz-rv` (transição de entrada), `sbz-fx` (card com hover), `sbz-nofx` (exclui um elemento).
- Em seções altas, **cada parte tem o próprio gatilho** (pill/título, cada segmento, cada card), para a animação acontecer quando a parte aparece e não quando a seção começa. Elementos que aparecem juntos entram escalonados (~110ms).
- Cards: sobem, a foto assenta (zoom 1.12 → 1) e o texto de vidro aparece por último; depois da entrada o hover responde sem atraso (`is-done`).
- **Sem "pisca":** ao armar a entrada o script adiciona `is-ready`, força o reflow e só então adiciona `is-armed`; até lá `transition:none`. Assim os elementos nascem escondidos em vez de sumirem com fade logo após o carregamento.
- **Blocos vizinhos que formam uma coisa só** (ex.: logos + Plataforma) usam a **mesma linguagem de entrada** (sobe 28px + fade, `cubic-bezier(.2,.7,.2,1)`, escalonado) e a mesma cor de fundo; a superfície de fundo fica parada e só o conteúdo entra.
- Todo bloco com animação leva `sbz-nofx` na raiz, para a animação global do `rd-interacoes.html` não duplicar o efeito.

### Blocos de seção inteira (tela inteira)
- Só a **hero** é um bloco parcial (texto ao lado do formulário nativo do RD). **Todas as outras seções são blocos HTML completos**, de ponta a ponta da tela, com fundo, arredondamentos e conteúdo.
- O bloco precisa de `width:100%` no CSS (sem isso ele encolhe a zero dentro de linhas flex do RD, como no editor).
- Para ocupar a tela inteira o bloco usa um script de ajuste (`fit`): mede onde o bloco está e estica com **margens negativas** até as bordas da janela (`clientWidth`), refazendo em `resize`, `load` e quando o container muda. Não usa `100vw` nem `position`, para não criar barra de rolagem horizontal.
- Teste obrigatório do ajuste: bloco dentro de (a) linha flex centralizada, (b) coluna com margem/padding, (c) container com `max-width` + flex, em desktop e mobile, conferindo `left = 0`, largura = janela e nenhuma barra horizontal.
- Opt-out: `data-sbz-fit="off"` na `<section>` (usado nas páginas de prévia).

### Seção com painel fixo na tela (troca com a rolagem)
Padrão do bloco `rd-duvidas-uol.html`:
- Uma trilha alta (`track`) com um painel `position:sticky` dentro; o progresso de rolagem escolhe o item ativo. A página **não é sequestrada** (rolagem nativa, funciona com mouse, trackpad e toque).
- Distância de um passo = 42% da altura da janela. **Uma rolada = um item**: ao parar de rolar (140ms) a página assenta (`scrollBy` suave) no próximo item **na direção do movimento**. Depois do último item a página volta a rolar normalmente.
- O item ativo é um destaque único (`.hl`) que desliza entre os itens; a imagem troca com fade + deslize (as anteriores saem para cima, as próximas esperam embaixo). Clique no item/bolinha leva direto a ele.
- `overflow-x:clip` na raiz (nunca `hidden`: quebra o sticky). Se algum ancestral do RD tiver `overflow` diferente de `visible`, o script usa o **modo alternativo** (`position:fixed` por JS) automaticamente.
- Em telas baixas o painel é reduzido por um fator `--sbz-k` (mín. 0,55) até a lista caber; se ainda não couber, sem painel fixo.
- **Mobile:** imagem em cima, bolinhas 01–05 e só o texto do item ativo embaixo (os outros ficam sobrepostos na mesma célula e a altura é a do maior).
- **Sem JavaScript / "reduzir movimento":** sem painel fixo; aparece o item 01 e dá para clicar nos outros.
- Imagens do painel já vêm **com o fundo**: `object-fit:cover` preenchendo o painel; o degradê azul fica só como reserva enquanto carregam.
- Na página de visualização, o mobile é simulado com `@container` + `matchMedia` substituído (só no Artifact).

### Hovers
- Cards: sobem 6px com sombra (`0 18px 40px rgba(4,42,68,.18)`).
- Botões: leve subida, brilho que cruza o botão e seta que anda; efeito de pulso suave em repouso.
- Imagens com PNG transparente: `drop-shadow` em vez de `box-shadow`.
- Depois da entrada, a transição troca para a de hover (sem atraso).

### Imagens
- As imagens **sempre ficam hospedadas no RD** (CDN `d335luupugsy2.cloudfront.net/cms/files/...`). A Larissa sobe as imagens no RD e envia as URLs; usar **na ordem enviada** (card 1, 2, 3...) e conferir a ordem na entrega.
- Fotos e artes saem do Figma em **2x**, comprimidas em JPG (qualidade ~82); ficam em `assets/<bloco>/` só como arquivo-fonte. O HTML do bloco aponta para a URL do RD, nunca para o GitHub.
- Na página de visualização (Artifact) as imagens vão embutidas (data URI), porque ela só carrega imagens embutidas; o código mostrado e copiado continua com as URLs do RD.
- Ícones e logos pequenos vão em **SVG inline** (`currentColor` quando o ícone muda de cor).
- Toda `<img>` tem `alt` descritivo, `loading="lazy"` (abaixo da primeira dobra) e `decoding="async"`.

### Botões que levam ao formulário
- Todo botão "Quero testar grátis" dos blocos leva ao **formulário nativo da página**, de ID **`#rd-box-mnhrcpmi`** (classe `.rd-box`). O clique faz rolagem suave até ele (centralizado; se o formulário for mais alto que a tela, alinha perto do topo com 24px de folga). Se o ID não existir, o botão volta ao topo da página.
- Blocos com botão hoje: Hero (`rd-hero-uol.html`), Benefícios (`rd-beneficios-uol.html`) e Final (`rd-final-uol.html`). O botão do formulário (envio) segue o mesmo padrão visual.
- **Padrão de todos os botões:** fundo Rosa 300 `#dfaac3`, texto Azul 900 `#07385a`, pill, Outfit 700 maiúsculo, letter-spacing .1em, seta SVG 22px; hover: sobe 3px, brilho 1,05, sombra `0 12px 28px rgba(2,22,36,.35)` e seta anda 5px.
- O botão é um `<a href="#rd-box-mnhrcpmi">` (funciona como âncora mesmo sem JavaScript).

### Formulário nativo do RD
- Estilizado só por CSS (`rd-formulario.html`), escopado à caixa **`#rd-box-mnhrcpmi`** (`.rd-box`) e ao formulário **`#rd-form-mnhr520e`** (`.rd-form`). Colado em um bloco HTML, no fim da página.
- Visual do Figma: painel Azul 700 (r32, padding 44), rótulos brancos Medium 14, campos brancos de 38px (r8), checkbox branco com borda Azul 500, textos de privacidade 12px, links Ciano 100 e botão Rosa 300 pill com seta. Cores em variáveis `--f-*` no topo.
- Foco com anel Azul 300; erro em Rosa 200; campos simples em 2 colunas (1 coluna no mobile, campos de 44px e fonte 16px para o iPhone não dar zoom).
- Usa `!important` onde o RD aplica estilo inline, e seletores com ID para vencer o estilo global dos botões `rd-button-*`.
- **Telefone (validado no RD):** o campo de telefone fica *colado* na bandeira. O input não tem cantos arredondados do lado esquerdo, o quadrado da bandeira não tem arredondamento do lado direito e o espaço entre os dois é zero (`gap:0`, `margin-right:0`). A regra do input repete a cadeia `:not([type=...])` do campo comum para ter especificidade maior que o estilo base; cobre `input[type=tel]` e `.iti input` (intl-tel-input).
- **Botão de envio:** tamanho responsivo por `clamp()` na própria regra base (altura 46–66px, fonte 14,5–18px), sem depender só do `@media`, porque o elemento do botão no RD muda de formato (`a#rd-button-…`, `button`, `a` dentro de caixa). O hover usa a propriedade `translate`, para não ser anulado por nenhum `transform` do RD, e vale também se o hover cair na caixa em volta do botão.
- **Entrada animada:** pequeno script no fim do mesmo bloco esconde a caixa só depois de armada, anima ao entrar na tela (caixa sobe, campos entram em sequência) e **remove todas as classes no fim**, para hover e foco voltarem ao normal. Espera até 10 s o RD montar o formulário. Sem JavaScript ou com "reduzir movimento", o formulário aparece normal.

### Botões do RD
- Estilizados por seletor geral nos IDs `rd-button-*` (inclusive os criados depois), mais a classe `sbz-btn` para botões fora do RD.
- Botão de formulário ocupa a largura toda.

### Formulário
- Estilizado pelo ID do box do RD (`#rd-box-...`): labels, inputs, foco, erro e checkbox.
- Foco com anel azul; erro em rosa.

### Lições do editor do RD (obrigatório seguir)
- **Nunca usar `container-type` na raiz do bloco:** ele zera a largura "natural" e, quando o RD encolhe a caixa ao conteúdo, o bloco vira uma faixa fina. Responsividade só com `@media (max-width:768px)`.
- Raiz do bloco de seção: `width:100%` + `min-width:min(80vw,640px)` (80vw, e não 100vw: com 100vw o bloco estoura a coluna no mobile e cria barra de rolagem horizontal quando o script não roda) + `flex:1 1 100%`. Qualquer conteúdo que se move (marquee) fica com `contain:inline-size` para não alargar o bloco.
- Tela inteira só com o script `fit` (margens negativas), nunca `100vw`/`position`.
- No editor do RD o script pode não rodar: o bloco precisa ficar correto (largura mínima, conteúdo visível) mesmo sem JavaScript.
- Bloco **parcial ao lado do formulário (hero)** no mobile precisa de margens próprias no bloco: topo 40px, base 32px, lados 28px (variáveis `--sbz-pt`, `--sbz-pb`, `--sbz-px`), porque o RD corta margens externas.
- Blocos de seção inteira levam o espaçamento vertical **dentro** do bloco (desktop 110px, mobile 64px) e margem lateral de 40px (mobile 28px).

## 4. Mobile (obrigatório em todo bloco)

- Breakpoint principal: **768px** (`@media`), mais `@container` nos blocos que reagem à largura do próprio bloco.
- Hero: texto em cima, formulário embaixo, largura total.
- Listas/painéis de duas colunas viram uma coluna.
- Grades de cards/números: 4 → 2 colunas (ou 1, conforme o conteúdo).
- Tamanhos de fonte reduzidos (títulos ~32, números ~52, corpo 15–16) e botões 17px.
- Margens laterais mínimas de 20–40px; margem inferior dos blocos dentro do bloco (`display:flow-root`), porque o RD corta margens externas.
- Testar em desktop e em celular antes de entregar.

## 5. Acessibilidade e performance

- `prefers-reduced-motion: reduce`: desliga animações e transições; conteúdo sempre visível.
- `:focus-visible` com contorno visível em botões e links.
- Imagens com `alt`; ícones decorativos com `aria-hidden`.
- Imagens hospedadas no CDN do RD; `loading="lazy"` abaixo da primeira dobra.
- Nenhum conteúdo depende de JavaScript para existir.

## 6. Como entregar cada bloco

- Além do arquivo no repositório, publicar uma **página de visualização (Artifact)** por bloco:
  - **Prévia ao vivo** do bloco, com alternância **desktop / mobile**, para conferir entrada ao rolar e hovers.
  - **Código HTML** pronto para colar no bloco HTML do RD Station, com botão **Copiar**.
- Link da página enviado junto com o resumo do que o bloco faz.

## 7. Checklist de entrega de um bloco

- [ ] Layout igual ao Figma (cores por variável, Outfit, tamanhos do design system)
- [ ] Versão mobile conferida
- [ ] Entrada começa ao aparecer na tela
- [ ] Hover nos cards/botões
- [ ] `prefers-reduced-motion` respeitado
- [ ] Funciona com o script bloqueado (conteúdo visível)
- [ ] IDs do RD conferidos (botões, box do formulário)

## 8. Diretrizes a incluir (pendentes)

- _Novas diretrizes passadas pela Larissa entram aqui._

> Logo da hero: agora é **Sizebay | Loja Virt UOL** (SVG colorido de 318,5 x 42,3, vindo do Figma; largura máxima 319px, mobile 240px). Já aplicada em `rd-hero-texto.html`, `rd-hero-texto-botao.html`, `rd-hero-uol.html`, `rd-formulario-texto.html` e no rodapé `rd-rodape-uol.html` (versão branca, ao lado da etiqueta branca do Sizebay; máx. 200px, mobile 160px). A seção final antiga (`rd-final-uol.html`) ainda usa a logo Shopping UOL.
