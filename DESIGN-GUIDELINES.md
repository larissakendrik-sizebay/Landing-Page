# Landing Page Sizebay × Nuvemshop — Diretrizes de design

Decisões tomadas no Figma (arquivo "Landing-Page", página "Nuvemshop", frame "LP Nuvemshop").
Use como referência ao passar para HTML (RD Station) e em novos blocos.

## Princípio
O **hero guia a identidade visual**: base branca, gradiente pastel difuso (rosa, azul, roxo), cards brancos
suaves, texto grafite. Nada de blocos chapados em azul-marinho.

## Cores
| Uso | Valor |
|---|---|
| Títulos / texto forte (ink) | `#222222` |
| Texto corrido | `#434a50` |
| Placeholder de formulário | `#6F7782` |
| Acento / links / ícones | `#2f82bc` |
| Superfície sólida de destaque (azul clarinho) | `#EAF5FF` |
| Card | branco, borda `#ECE8F8` 1.5px, sombra `rgba(110,90,200,.10)` 0 8 24 |
| Gradiente da marca (bordas, tags, números) | rosa `#F59CC0` → roxo `#A98BF0`/`#B79BF5` → azul `#4FA3EA`/`#7DBBF5` |
| Gradiente de fundo (blobs) | `#BFE0FA` `#F5B5D0` `#86C2F3` `#B9A6F3` `#F7C1D9`, blur alto (difuso) |
| Rodapé | `#222222` |

- Nem todo destaque precisa de gradiente: use **cor sólida azul clarinho** (`#EAF5FF`) em painéis (Dúvida, Ciência, faixa CTA, vídeo).
- Gradiente de fundo só nas áreas principais (hero, plataforma, impacto, CTA final) e sempre **difuso** (blur 140–300, manchas largas).
- Números grandes (bloco de impacto): gradiente **claro**, nunca saturado.
- Quando uma cor sólida precisar "puxar" para algo, puxe para o azul clarinho.

## Tipografia (Outfit)
| Papel | Tamanho | Peso | Altura de linha |
|---|---|---|---|
| Título hero / CTA final | 44 | Medium | 120% |
| Título de seção (H2) | 40 | Medium | 120% |
| Título de card | 24 | Medium | 130% |
| Título de item (lista/passos) | 20 | Medium | 130% |
| Subtítulo de cabeçalho (ao lado do título) | 20 | Regular | 150% |
| Texto corrido de apoio | 18 | Regular | 150% |
| Descrição de card/lista/legenda, texto corrido abaixo do título | 16 | Regular | 150% |
| Números de impacto | 72 | SemiBold | 110% |
| Rótulo dos números | 18 | SemiBold | 130% |
| Tags | 14 | Medium | 120% |
| Chips de segmento | 15 | Medium | 120% |
| Botão | 17 | SemiBold | 120% |
| Formulário | 15 (notas 13–14) | — | 130–140% |

- **Alturas de linha sempre em porcentagem** (nunca em pixels/auto).
- Texto corrido de 20 px é grande demais — 20 só para o subtítulo de cabeçalho (lead). Corrido abaixo de título: 16.

## Raios
16 (campos/botões retangulares) · 24 (cards internos) · 32 (cards) · 40 (painéis grandes) · 100 (tags, chips, botões pílula).

## Espaçamento
- Seções: 110 px de respiro vertical (topo/baixo).
- Tag → título: 24 px. Cabeçalho → conteúdo: 56 px.
- Título → descrição dentro de cards, passos e itens de lista: 12 px (6 px era apertado demais). Estrutura: ícone → 20 px → frame [título + 12 px + descrição] (igual em Cards e Passos).

## Alinhamento vertical
- Cabeçalhos de seção (título à esquerda, subtítulo à direita): `space-between` na horizontal e alinhamento **inferior** (base) na vertical — vale para todos os blocos, incluindo Ciência.
- Linhas de cards/passos: alinhadas ao topo; números de impacto e hero: centralizados.
- Altura de linha sempre em % também nos textos com trechos em negrito (estilo misto).

## Componentes
- **Tag (pill):** fundo branco, borda 1.5px em gradiente rosa→roxo→azul, bolinha em gradiente, texto `#2f82bc` 14.
- **Passos ("Como instalar")**: ícone de contorno na caixa padrão no lugar do número.
- **Ícones:** sempre **contorno** (stroke 1.8, `#2f82bc`), nunca preenchidos. Caixa padrão: 72×72, raio 20, `#EAF5FF`, ícone 32.
- **Botão "Quero testar":** pílula grafite `#222222`, texto branco à esquerda em minúsculas ("Quero testar agora"),
  círculo branco com seta ↗ à direita (referência "Let's Collaborate"). No formulário ocupa a largura toda;
  nos demais, largura do conteúdo.
- **Cards sobre foto (legendas):** brancos opacos (sem vidro), mesma borda/sombra dos cards, ícone padrão.
- **Formulário do hero:** vidro com anel em gradiente rosa→roxo→azul ao redor; textos em `#222222`.

## HTML (RD Station) — animações e interações
**Regra:** ao criar o HTML de qualquer bloco, já incluir animações e interações nos elementos (não deixar para depois).
- **Entrada:** elementos sobem 22 px + fade (0,8 s, `cubic-bezier(.2,.7,.2,1)`) em sequência (delay 0,12 s por item, via `--i`). Só ativa se o JS rodar (`.is-ready` / `.is-in`); sem JS tudo fica visível.
- **Fundo em gradiente:** manchas flutuam muito devagar (22–30 s, translate + scale 1.06).
- **Hover:** cards/tags sobem 2–6 px com sombra maior; botões com seta animam a seta; links/ênfases ganham sublinhado em gradiente.
- **Detalhes vivos:** bolinha das tags pulsa; contadores (números de impacto) contam ao entrar na tela; carrosséis/marquees pausam no hover.
- **Acessibilidade:** sempre respeitar `prefers-reduced-motion` (desliga animações e deixa tudo visível).
- Só animar `transform` e `opacity` (performance); CSS puro + poucas linhas de JS, sem bibliotecas.
- Mobile: mesmas animações, sem efeitos de hover dependentes de mouse.

## Fluxo de trabalho
- **Sempre que um HTML for criado ou alterado, enviar o arquivo para o usuário ver** (SendUserFile com o `.html` renderizado), junto com o resumo do que mudou.
- **Preview:** `python3 build-preview.py` gera `preview.html` (blocos montados, com alternância desktop/tablet/mobile); adicionar cada bloco novo em `BLOCOS`.
- **Estrutura de cada bloco no RD:** o fundo (gradiente/cores) vai em um arquivo `.css` separado, colado na edição avançada da seção (pelo ID `#rd-section-...`); o bloco HTML leva só o conteúdo + animações. Hero: seção `#rd-section-mnhr3s8z` → `rd-hero-nuvemshop-fundo.css` + `rd-hero-nuvemshop.html`.

## Regras fixas para todo bloco HTML no RD Station (valem para qualquer página)
Estas regras não mudam de página para página. Aplicar **sempre**, sem o usuário precisar pedir, e conferir antes de enviar.

### Layout e alinhamento
- **Alinhamento vertical:** conteúdo ao lado de formulário/imagem fica **centralizado na vertical** com o vizinho (medir e compensar por script, não depender do layout do RD). Empilhado (tablet/mobile): sem compensação.
- **Alinhamento interno:** ícones, bandeiras, setas e textos na mesma linha ficam **centralizados no eixo** (ex.: bandeira do telefone alinhada ao número).
- **Margem lateral no mobile/tablet:** mínimo de **24 px** nas laterais (texto e formulário na mesma linha de borda); 24 px de respiro embaixo antes do próximo elemento. Nunca texto colado na borda da tela.
- **Mobile é entregue junto com o desktop** em todo bloco: títulos menores (32/16), colunas empilhadas, espaçamentos reduzidos, sem rolagem horizontal. Testar em 390 px antes de enviar.
- Quebra de título: manter o número de linhas do Figma (ex.: título do hero em 3 linhas no desktop).

### Convivência com o RD (ele sobrescreve estilos)
- Caixas do RD ao redor do bloco ficam **sem fundo** (script limpa `background` e libera `overflow`) — senão aparece azul atrás do texto e hover/sombra são cortados.
- **Zerar margens** dos elementos do bloco (`margin:0 !important`) e controlar o respiro só por `gap`.
- **Forçar com `!important`** cor, fonte e peso de títulos/textos (o RD pinta h1 de azul-marinho).
- Formulário: campo de telefone **sem bandeira** (esconder o seletor de país).
- Fundo/gradiente vai em **CSS separado** na seção (`#rd-section-…`); formulário nativo estilizado por `#rd-box-…`. Campo de telefone: tratar tanto `.iti__*` quanto `.intl-tel-input/.flag-container/.selected-flag`.

### Animações e hovers
- Hover que **move ou dá sombra** (tag, logos, botões, cards) tem que ter **folga ao redor** e `overflow:visible` nos pais — **nunca cortar**. Se cortar, corrigir o corte, não remover o hover.
- **Fundo em gradiente:** manchas se movem sozinhas, cada uma em ritmo/direção diferente (ciclos de 11–21 s, deslocamento de 5–8%), via variáveis `--bx/--by` animadas por script.
- **Gradientes animados** (anel do formulário, contorno de tags): rotação via script (variável `--sbz-a`), ciclo de 3–4 s, cores contrastadas o bastante para **dar para ver o movimento**.
- Sempre `prefers-reduced-motion`.

### Entrega
- A cada criação/alteração: gerar o preview (`python3 build-preview.py`), conferir desktop e mobile, commitar e **enviar os arquivos** (`.html` e `.css`) ao usuário.

### Animação de entrada só quando aparece na tela (regra fixa)
- Toda animação de entrada (`is-in`) dispara via `IntersectionObserver` (threshold ~.15), nunca no carregamento. Sem `IntersectionObserver`, mostra direto.
- No mobile/tablet empilhado, o texto do hero alinha com as bordas do formulário nativo do RD: o script mede o box e define `--sbz-pl/--sbz-pr`, sem somar margens do RD.

### Entrega dos arquivos (regra fixa)
- O **CSS** vai todo junto num arquivo só: `rd-css-completo.css` (gerado pelo `build-preview.py`, com o trecho de cada seção separado por comentário). Enviar esse arquivo quando qualquer CSS mudar.
- O **HTML** de cada bloco vai separado, em arquivo próprio. **Nunca** juntar HTML e CSS no mesmo arquivo, nem reenviar um só porque o outro mudou: mandar apenas o que de fato foi alterado.

### Botões (regra fixa)
- Todo botão de CTA ("Quero testar agora" etc.) leva ao formulário do hero: rola suave até `#rd-box-mnhrcpmi` (fallback `#rd-section-mnhr3s8z`) e foca o primeiro campo; `href="#rd-box-mnhrcpmi"` como reserva.
