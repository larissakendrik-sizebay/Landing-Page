# LP Calendário de Moda 2027 — regras para gerar HTML

Projeto: landing page do ebook "Calendário de Moda 2027" (Sizebay), desenhada no Figma e
implementada **bloco por bloco no RD Station** (componente HTML).

Design (Figma): https://www.figma.com/design/eITkDttfz0x9CtWd66Yu2n/Landing-Page?node-id=1018-932
Ebook / KV: https://www.figma.com/design/TbdVrBrTkC3x44FPJWIIvU/Materiais-ricos?node-id=2275-56
Copy: https://docs.google.com/document/d/1bBvWYeYOTAWDVFWRpDuw9sudhuoaokFpm_k3Itf4-6E

## Regra permanente

**Sempre que for pedido o HTML de uma página/bloco, entregar assim — sem precisar o usuário repetir:**

1. **Com animações** (entrada, loops, microanimações) e **interações** (hover, foco, scroll, clique) que façam sentido para o bloco.
2. **Mobile-first no MESMO código**: um único HTML/CSS responsivo (nada de versão separada para mobile).
   Preferir tipografia/espaçamento fluidos (`clamp()`, `em`, `vw`, `min()`) e container queries/media queries só onde o layout muda (ex.: grid 2×2 → 1 coluna).
3. **Fiel ao Figma**: ler o bloco com `get_design_context`/`get_screenshot` do arquivo acima antes de codar e conferir o resultado visualmente.

## Formato de cada bloco (RD Station)

- Um arquivo por bloco em `blocks/NN-nome.html`, **autocontido**: `<style>` + HTML + `<script>` no mesmo arquivo, para colar inteiro num componente HTML do RD.
- **Tudo escopado** com o prefixo `cm27-` (classes, ids, keyframes, símbolos SVG) para não conflitar com o CSS do RD.
- Sem dependências externas além de fontes (Google Fonts: Instrument Serif, Outfit, Instrument Sans, Anton). Ícones/estrelas em **SVG inline**; imagens só se forem hospedadas no RD (avisar o usuário o que precisa subir).
- **Full-bleed**: o RD envolve o bloco em container com recuo. Seções de largura total devem estourar o container
  (`width:100vw` + JS que mede `getBoundingClientRect().left` e aplica `margin-left` negativo, vide `blocks/01-faixa.html`). Conteúdo interno usa container de 1080px centralizado.
- **Funcionar sem JS** (fallback em CSS) e **respeitar `prefers-reduced-motion`**.
- Animar só `transform`/`opacity`; pausar loops fora da viewport (`IntersectionObserver`); sem layout shift.
- Acessibilidade: elementos decorativos com `aria-hidden`, foco visível, alvos de toque ≥ 44px, contraste AA.

## Tokens do design

| Token | Valor |
|---|---|
| Escuro | `#202329` |
| Rosa | `#FF9ACB` |
| Branco | `#FFFFFF` |
| Cinza claro (inputs/fundos) | `#F0F4F7`, borda `#DDE7EE` |
| Texto secundário | `#434A50` / `#C9CED6` (sobre escuro) |
| Títulos | Anton, caixa alta, 48px, line-height 120%, letter-spacing -1px |
| Serifa editorial | Instrument Serif |
| Corpo | Outfit (Light/Regular/Medium/SemiBold), 18–20px, line-height 150% |
| Botão | Instrument Sans Bold 18px, caixa alta, tracking 1.6px, pílula, padding 16/72 |
| Container | 1080px centralizado (canvas 1920px) |

## Blocos (ordem na página)

1. Faixa em loop infinito — **feito** (`blocks/01-faixa.html`). Anda só para a direita; fonte 22px / altura ~48px no desktop (15px / 36px no mobile)
2. Hero (título em 3 linhas: "As datas que movimentam / o universo da moda, / reunidos em um só lugar"; coluna de texto de 485px) — **feito** (`blocks/02-hero.html`). O botão rola até `id="cm27-form"` (colocar esse id no bloco do formulário, bloco 5)
3. Para quem é (4 cards em linha; 2×2 no tablet, 1 coluna no mobile + botão "Baixar meu calendário" que leva ao formulário) — **feito** (`blocks/03-para-quem-e.html`)
4. Aproveite melhor cada oportunidade (leque de páginas + lista numerada) — **feito** (`blocks/04-planeje-antes.html`). Imagens do leque já hospedadas no RD (abaixo)
5. CTA final (foto + título nativo + formulário nativo em 2 colunas) — **feito**: só CSS, em `blocks/05-css-rd.css` (arquivo único, colar na Edição Avançada; alvos `#rd-box-mwxs78b1`, `#rd-text-mwxu2l3a`, `#rd-form-joq3m2m5`/`.rd-form`). **Só aparência: nunca alterar tamanho/largura/layout do form montado no RD.** O botão da hero rola até o card `#rd-box-mwxs78b1`
6. Rodapé — **feito** (`blocks/06-rodape.html`; links: sizebay.com/pt, instagram.com/sizebay, br.linkedin.com/company/sizebay, youtube.com/@Sizebay/videos)

## Imagens já hospedadas no RD (usar estas URLs)

| Uso | URL |
|---|---|
| Hero · fundo (WebP 3840×1600) | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$4tpaoklllts` |
| Hero · mockup da revista (WebP transparente 1258×1336) | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$qbui5flu52` |
| Leque (bloco 4) · capa (WebP 748×1000, sombra embutida) | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$xhj7f32ekrm` |
| Leque · página rosa (usada 2×: "img2" e "img4") | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$tw0kh085e28` |
| Leque · página Janeiro ("img3") | `https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$trplsdqx9h` |

Imagens do RD com sombra embutida: o cartão fica dentro de uma margem transparente; zerar `box-shadow`/`border-radius` no CSS e restringir o hover à área visível (vide `.cm27-pg__hit`).

Para novos blocos, pedir ao usuário que suba as imagens no RD e envie as URLs (não usar URLs temporárias do Figma).

## Lições técnicas (evitar repetir erros)

- **Fonte fluida**: no desktop usar o tamanho do design; abaixo disso escalar com `vw` (ex.: `clamp(18px, 1.458vw, 28px)`), senão fica grande em telas de ~1500px.
- **Animação de entrada**: usar `animation-fill-mode: backwards` e fixar o estado final por regra normal. `both`/`forwards` trava `transform`/`opacity` e quebra hover, botão magnético e `:active`.
- **Estados escondidos só com JS** (classe `.is-js` aplicada por um `<script>` logo no início do bloco): sem JS tudo aparece.
- **Figma `text-box-trim`**: o Figma corta a folga da entrelinha dos textos; no CSS compensar com `margin-block` negativo (≈ metade da diferença) para manter os espaços do design.
- **Item de grid com margem negativa não alarga**: usar `width: calc(100% + Npx)` junto com `margin-right: -Npx`.
- SVGs do Figma: tirar `id`, `style`, `width/height` e `preserveAspectRatio="none"`; usar `currentColor` quando a cor precisar mudar no hover.

## Regra de entrega: CSS sempre num arquivo só

- **Todo CSS destinado à Edição Avançada do RD vai junto, num único arquivo `.css`** (card + formulário + o que mais houver), porque no RD o usuário cola tudo no mesmo lugar. Nunca entregar CSS em arquivos separados.
- Sempre **enviar o arquivo** ao usuário (SendUserFile), não só descrever.
- Antes de entregar: auditar que **todo seletor** começa com o ID/classe dos elementos-alvo (nada global) e que o navegador aceita todas as regras. Regras com largura/margem em colunas do RD podem desmontar a página: no card, mexer só em aparência (fundo, raio, padding).
- Scripts que alterem layout do RD devem ter **trava de segurança** (só agir dentro do elemento-alvo).

## Formulários nativos do RD

- O formulário é nativo do RD: não recriar. Entregar só o **CSS** para a Edição Avançada, escopado no id do elemento (`#rd-form-...`).
- Sem acesso ao HTML real do form (LP não publicada): usar seletores `.bricks-form__*` **e** genéricos (`form`, `label`, `input`, `select`, `button`), com `!important` nas propriedades visuais, e testar contra um form simulado com estilos "hostis" do RD.
- Cuidado com especificidade: regras do RD como `#id input {…}` vencem `#id * { font-family: inherit }`; forçar `font-family` direto nos campos/rótulos/botão.
- `container-type: inline-size` zera a largura se o pai encolher ao conteúdo: manter `min-width` de guarda.

## Espaçamento do RD em volta dos blocos

- O RD envolve cada bloco HTML em seção > linha > coluna > componente, com padding/margem próprios (folgas "estranhas" em cima/embaixo). Para blocos de largura total, o script zera o espaçamento vertical **apenas dos invólucros que têm um único filho** (existem só para o bloco) e para no primeiro contêiner com outros elementos (vide `flush()` em `blocks/01-faixa.html`).
- Links internos devem apontar direto para o id **que existe no RD** (ex.: `#rd-box-mwxs78b1`), assim o navegador navega mesmo se o JS não rodar; o JS só acrescenta rolagem suave e foco.

## Padrões visuais (valem para todos os blocos)

- **Tamanho dos títulos de seção: um só.** Desktop 48px; tablet `clamp(24px, 7.2vw, 48px)`; **celular (≤767px) `clamp(28px, 8.6vw, 48px)` em todas as seções, igual ao título do formulário**. Não criar fórmulas diferentes por bloco. Exceção conhecida: o bloco 4 ainda encolhe entre ~900 e 1040px porque a coluna do texto fica estreita.
- **Celular (≤ 767px):** logo, títulos e subtítulos **centralizados** nas seções **exceto o conteúdo dos cards pretos do bloco 3 e o título/subtítulo do bloco 3 (sempre à esquerda), a hero EN (à esquerda) e o bloco 4 ("Aproveite melhor cada oportunidade"), que mantém título, subtítulo e lista alinhados à esquerda por pedido do usuário**; **margem lateral de 32px** (`width: min(…, 100% - 64px)`); título do formulário em **2 linhas**; rodapé com logo Sizebay pequena (96px) e logo do calendário grande (até 290px).

## Hero, faixa e botões

- **A hero fica no tamanho do design (800px de altura) em qualquer altura de janela.** Foi testada uma versão que encolhia pela altura da tela (zoom em faixas `max-height`) e **foi rejeitada pelo usuário: não refazer.** Se pedirem a hero mais baixa, propor outra abordagem antes (ex.: só reduzir padding) e confirmar.
- A faixa (`01-faixa.html`) anda sempre para a direita em **ritmo constante** (não reage ao scroll); só pausa no hover.
- Botões de CTA (hero, bloco 3 e formulário) usam o mesmo estilo: pílula rosa, Instrument Sans 18px, seta que troca no hover.

## Vários blocos na mesma página (colisões)

- Os blocos convivem na mesma página do RD: **toda classe, `@keyframes` e variável deve ser prefixada pelo bloco** (`.cm27-who …`, `cm27-plan-rise`…). Já houve bug: `.cm27-br { display:none }` do bloco 3 escondia as quebras de linha do título da hero entre 900–999px, e animações com o mesmo nome (`cm27-rise`) se sobrescreviam. Exceção segura: `.cm27-w` (idêntica em todos).
- Testar sempre com **todos os blocos juntos** numa página só, rolando do início ao fim.

## Como testar antes de entregar

Rodar o bloco no Chromium (Playwright já instalado) em 1920, ~1536 e 390px; conferir: sem erros no console, sem scroll horizontal,
altura/fonte esperadas, animações rodando, pausa no hover, `prefers-reduced-motion` e o bloco dentro de um container recuado (simulando o RD).
Scripts de teste ficam fora da pasta do projeto.

## Documentação PT → EN
Ver `landing-page-material-rico_calendario-de-moda-2027_PT.md`: estrutura completa da versão PT, inventário de textos, assets e roteiro para refazer em EN (Figma EN: node 1046:1407).

## Regra de entrega: ver e copiar sem baixar (vale sempre)

Sempre que o usuário pedir o HTML (ou CSS) de um bloco, **entregar numa página Artifact** em que ele possa:
1. **Ver como ficou** (pré-visualização do bloco renderizado, desktop e celular) e
2. **Copiar o código inteiro com um botão** ("Copiar código"), sem baixar nada.

Regras da página: reaproveitar a mesma URL (republicar o mesmo arquivo `art/page*.html`), um bloco por seção, avisar no topo o que precisa trocar antes de colar (URLs de imagem, IDs), e conferir o código exibido contra o arquivo final. PT e EN em páginas separadas. Enviar o arquivo por SendUserFile só como complemento, nunca no lugar da página. Depois de cada edição, **republicar a página** e avisar que é preciso recarregar para não copiar a versão antiga.

## Páginas feitas (status)

- **LP Material Rico Calendário de Moda 2027**: PT (`blocks/`) e EN (`blocks-en/`), 6 blocos cada. **Finalizada.**
- **Página de obrigada**: PT (`typ/`) e EN (`typ-en/`), 4 blocos cada (faixa, hero com download do PDF, outros materiais, rodapé). **Finalizada.** Falta só colar o link do PDF (`COLE-AQUI-O-LINK-DO-PDF`) no botão da hero de cada idioma.
- Detalhes, URLs de imagem e links: `landing-page-material-rico_calendario-de-moda-2027_PT.md` (seções 12 a 15).

## Como apresentar o HTML (aprovado pelo usuário, seguir nas próximas páginas)

Uma página Artifact por página/idioma, um bloco por seção, cada um com: nome e tag do bloco, onde colar, aviso do que trocar antes de colar, **Ver como ficou** (computador e celular) e **Copiar código**. Gerador em `tools/` (`page2.tpl` + `build_*.py`). No chat: link da página, lista curta do que mudou, o que precisa trocar antes de colar, e o que foi testado.

## Animações de entrada: Scroll-Triggered (REGRA PERMANENTE, vale para toda landing page)

**Cada seção/elemento inicia a própria animação de entrada somente quando entra no viewport, independentemente de quanto tempo o visitante levou para chegar até ela.** Nada anima no carregamento da página nem por timer.

- **Gatilho por elemento, não só por bloco:** em blocos altos (cards empilhados no celular, listas, leque), o título e cada card/item têm o próprio gatilho (`whenVisible(el, cb)` marca `.is-in` no próprio elemento). Em colunas lado a lado, entram juntos; empilhados, cada um quando chega. No celular zerar o atraso de fila (`--i: 0 !important`).
- **Implementação padrão (HTML/JS dos blocos):** `whenVisible` = `IntersectionObserver` com `rootMargin: '0px 0px -12% 0px'` e `threshold: 0` + verificação no `scroll`/`resize` como reserva. **Só "arma" depois do evento `load` + 500ms** (imagens, fontes e o formulário do RD mudam a altura da página; sem isso um bloco longe pode ser tratado como visível por causa de um layout ainda incompleto e animar antes de o visitante chegar, como aconteceu no rodapé). A hero (`early`) não espera o `load`. O listener de rolagem usa `capture: true` (pega rolagem dentro de wrappers). O estado escondido só existe com `.is-js` (sem JS tudo aparece) e a entrada usa `animation-fill-mode: backwards`.
- **Proibido:** `setTimeout(show, …)` de "garantia", disparar a entrada no `load`/`DOMContentLoaded`, ou animação `animation: … ` direta no CSS que rode ao carregar. Exceção única: a hero (1º bloco), que anima ao carregar se estiver visível (e, se o visitante chegar rolado, anima quando voltar a ela).
- **Elementos nativos do RD (só CSS):** usar animação ligada à rolagem (`animation-timeline: view()` com linha do tempo nomeada na seção, dentro de `@supports`), só com `opacity`/`clip-path`/`translate`/`scale`. Risco: wrapper com `overflow` acima da seção trava a linha do tempo. Testar no Pré-visualizar; plano B: componente HTML com JS (`tools/fallback-js/05-form-entrada.html`).
- **Testar sempre:** layout tardio (conteúdo acima do rodapé que só ganha altura depois do carregamento: o rodapé não pode animar), e página parada ~8s sem rolar (só a hero animada), depois rolar até cada bloco/elemento (cada um anima ao chegar), em 1440 e 390px; conferir o 2º card/itens de blocos altos no celular.
- **Status:** aplicado em LP PT, LP EN, obrigada PT e obrigada EN (e CSS do formulário PT/EN). Gatilho por elemento (cards empilhados no celular) feito na obrigada (PT/EN). **Pendente:** gatilho por elemento nos blocos altos da LP (`03-para-quem-e`, `04-planeje-antes`, PT e EN).
