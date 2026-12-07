# Animações das landing pages Sizebay (RD Station) — guia para as próximas páginas

Origem: página **Nuvemshop** (`https://conteudos.sizebay.com/parceria-nuvemshop`), arquivos em `nuvemshop/`. **Deu certo com este padrão. Repita-o nas próximas páginas.**

## 0. Resumo (leia só isto se estiver com pressa)

1. **Um motor global** (`nuvemshop/00-animacoes.html`) cola-se **uma vez**, num bloco HTML no **fim da página**. Ele revela cada item quando o usuário chega nele.
2. **Cada bloco HTML só traz o visual** (CSS) e **marca os itens** com `sbz-rise` (ou `sbz-pop`, `sbz-fade`) + `style="--i:N"`. **Nenhum bloco tem JS de entrada próprio.**
3. **Todo bloco leva `sbz-nofx` na tag raiz** (`<section class="sbz-xx sbz-nofx">`), para o script antigo "Entrada ao rolar a página" não animar por cima.
4. **O bloco global de CSS não pode ter o script antigo** (`nuvemshop/00-global-css.html` = só botões, fonte, formulário).
5. **CSS de fundo por seção** (gradiente do hero, formulário nativo) vai no **campo de CSS da página** do RD (`nuvemshop/00-css-completo.css`), por ID `#rd-section-…`. São **lugares diferentes** do bloco HTML do fim da página: não cole um por cima do outro.

## 1. Onde cada arquivo é colado

| Arquivo | Onde no RD |
|---|---|
| `00-css-completo.css` | Campo de CSS da página. **VTEX: todo o CSS global fica só aqui** (fonte, botões, fundos por ID, formulário, reduzir movimento). **Os IDs mudam a cada página.** |
| `00-animacoes.html` | Bloco HTML no fim da página (motor de entrada). |
| `01` … `10` | Um bloco HTML por seção, na ordem da página. |

## 2. O que o bloco faz (CSS no próprio bloco)

```css
@keyframes sbz-fs{to{opacity:1;transform:none}}                 /* rede de segurança (só vale SEM o motor) */
.sbz-xx.is-ready .sbz-rise{transition:opacity .8s ease,transform .8s cubic-bezier(.2,.7,.2,1);
                            transition-delay:calc(var(--i,0)*.1s)}
.sbz-xx .sbz-rise:not(.is-vis){opacity:0;transform:translateY(26px);animation:sbz-fs .01s 4s forwards}
@media (prefers-reduced-motion:reduce){.sbz-xx.is-ready .sbz-rise{transition:none}
  .sbz-xx.is-ready .sbz-rise:not(.is-vis){opacity:1;transform:none}}
```

- O estado escondido é `:not(.is-vis)`. **Quem põe `is-vis` é o motor**, não o bloco.
- O JS do bloco só adiciona `is-ready` na raiz (e limpa as caixas do RD, `unfix()`, contadores etc.). Nada de `IntersectionObserver` para revelar itens.
- Hover: inclua `box-shadow`/`border-color` na `transition` dos itens que têm hover.
- Cards: use entrada diferente se quiser (`translateY(40px) scale(.96)`); ícones SVG: `pathLength="1"` + `stroke-dasharray:1` + `stroke-dashoffset:1 → 0` ligado a `.card:not(.is-vis)`.

## 3. O motor (`00-animacoes.html`) — como funciona

- Marca `<html class="sbz-motor">` e **desliga a rede de segurança de 4 s** (`animation:none !important`) enquanto estiver ativo.
- Espera a página assentar (`load` + fontes + 350 ms; máx. 2,5 s) antes de revelar qualquer coisa, para não revelar blocos de baixo com o layout ainda se montando.
- Decide pela **posição real** do item (topo < 78% da altura da tela), com `scroll`/`resize`, em vez de `IntersectionObserver` (que falhava em preview/iframe).
- Itens que entram juntos são escalonados em 0,1 s (máx. 6). O que já ficou para trás é revelado na hora. Ao chegar no fim da página, o que está na tela entra (rodapé baixinho).
- Revela `.sbz-rise`, `.sbz-pop`, `.sbz-fade`, `.sbz-cta__woman`. Hero e logos usam `is-in` do próprio bloco (ficam no topo).
- Sem o motor, o CSS dos blocos revela tudo sozinho em 4 s (nada fica escondido para sempre).

## 4. Erros que já custaram caro (não repita)

1. **Rede de segurança de 4 s revelando tudo sem rolar.** `animation:sbz-fs .01s 4s forwards` começa na carga da página: depois de 4 s todos os itens ficam visíveis e **quem chega devagar vê o bloco sem animação**. Com o motor ela é desligada (`html.sbz-motor …{animation:none !important}`). Nunca teste só rolando rápido: espere ~10 s e depois role.
2. **Script global antigo "Entrada ao rolar a página"** animava h/p/img por cima dos blocos e, 1 s depois, aplicava `.sbz-ready{transition:… !important}` que apagava o fade. Foi **removido** do bloco global. Se algum dia voltar, o `sbz-nofx` na raiz do bloco o ignora (e todos os itens do bloco precisam de animação própria).
3. **Classe `sbz-fx`** no CSS global dá `hover{translateY(-6px);box-shadow…}` ("fita cinza"). Nunca nomeie classe de bloco assim (o bloco 4 virou `sbz-pf`).
4. **`clip-path` para revelar**: elemento recortado fica invisível ao observador e some. Use só `opacity` + `transform`.
5. **Timer "força a aparecer em 2,5 s"** (rodapé): anima sem ninguém olhar. Nunca force; deixe o motor decidir.
6. **Marquee de logos**: clones **mantêm** `sbz-rise` e continuam o `--i` (`Math.min(track.children.length,14)`); pausar até entrar (`.sbz-logos.is-marquee:not(.is-in) .track{animation-play-state:paused}`).
7. **Prévia do RD** (iframe) engana: confira **na página publicada**, em aba anônima / Ctrl+F5, e só depois de colar os arquivos novos.
8. **Windows com "Efeitos de animação" desligado** (ou `prefers-reduced-motion`) desliga todas as animações do site (a regra de acessibilidade do bloco global é de propósito). Antes de culpar o código, teste no celular.
9. **Seção vazia do RD entre dois blocos** (ex.: `#rd-section-mxd79b9n`, linha de 50 px) cria um filete branco: apague no editor ou esconda com `display:none !important` no CSS da página. Sempre meça o espaço entre as seções no notebook (1366×650 e 1536×730).
10. Não cole o CSS de fundo (`00-css-completo.css`) no lugar do bloco global, nem o contrário: o gradiente do hero e o formulário somem.

## 5. Padrões prontos (copiar de `nuvemshop/`)

- **Hero com formulário nativo do RD** (`01-hero.html`): `sbzSettle` espera o CSS da seção e `sbz-form-ready` do formulário (máx. 2,5 s). Formulário: `#rd-box-ID:not(.sbz-form-ready){opacity:0;animation:sbz-form-show .5s ease 4s forwards}` + script que adiciona `sbz-form-ready` quando o CSS e os campos existem (timeout 6 s).
- **Logos em marquee** (`02-logos.html`).
- **Cards com ícones que se desenham** (`03`, `08`), **faixa com chips + cards de imagem** (`04`), **ciência com card de imagem** (`05`).
- **Painel fixo com a rolagem trocando o item** (`06-duvida.html`, padrão LP UOL): ver seção 6.
- **Números que contam** (`07`: `data-to`/`data-pre`/`data-suf`), **vídeo YouTube com capa e iframe só no clique** (`08`), **CTA com mulher + cartões** (`09`), **rodapé** (`10`).
- **Tag (pill) com contorno girando**: `conic-gradient(from var(--sbz-a) …)`, `--sbz-a` por `requestAnimationFrame` (3,5 s/volta).
- **Limpeza das caixas do RD** em volta do bloco (sobe até `rd-section*`): fundo transparente, `overflow:visible`, zera padding/margin; `unfix()` solta alturas fixas em px. **Fundo da seção pelo bloco**: `section:has(.sbz-xx){background…!important}`.
- **Botão** `href="#rd-box-ID" data-sbz-form`: scroll suave até o formulário (−24 px) e foca o 1º campo.

## 6. Painel fixo (sticky) com rolagem trocando o item — bloco Dúvidas

- `track` com altura `pinH + (N-1)*stepPx`; dentro, `stage` `position:sticky; top:pinTop`. `stepPx = round(vh*.42)`, `pinTop = max(12, round((vh-pinH)/2))`.
- Progresso `p = (pinTop - track.top)/stepPx`; troca o item quando `|p-ativo| > .55`; `settle()` encaixa 140 ms depois de parar de rolar (respeita a direção); clique em item → `goTo(i)` com scroll suave.
- Se algum ancestral corta (`overflow`), usa `position:fixed` (`is-fallback`).
- Desligado no celular (≤1023 px) e com reduzir movimento. **Em notebook (tela baixa) o painel inteiro encolhe com `transform:scale(K)`** (K = (altura da tela − 24)/altura do painel, mínimo .6; `transform-origin:top center`, `margin-bottom` negativo) em vez de cortar a imagem ou desligar o efeito. Nunca reduza só a altura da imagem com `object-fit:cover`: corta os balõezinhos.
- **Entrada: o bloco inteiro entra junto, uma vez** (`[data-rv]` + `is-reveal/is-armed/is-in`), sem animação texto a texto. Imagens trocam com `opacity` + `translateY` (28 px), sem mostrar a própria borda.

## 7. Checklist da próxima página

1. Prefixo único por bloco (`.sbz-xx`) e **IDs novos** (seção, formulário) no `00-css-completo.css`.
2. Copiar `00-animacoes.html` **sem alterar** (o motor é genérico); na VTEX o CSS global já está dentro do `00-css-completo.css` (não existe mais `00-global-css.html`).
3. Cada bloco: `sbz-nofx` na raiz, itens com `sbz-rise`/`sbz-pop`/`sbz-fade` + `--i`, JS só com `is-ready` e efeitos específicos.
4. Rodar a página publicada: esperar ~10 s parado e **só então** rolar devagar; cada item deve animar ao chegar.
5. Conferir no celular e com `prefers-reduced-motion`.
6. Mandar sempre os arquivos **já editados** e **todos juntos, em ordem** (00 → 10).

## 8. Gradiente contínuo entre duas seções (03 → 04)
Para duas seções seguidas parecerem um fundo só: a seção de cima (`#rd-section-mx9cc0oh`) repete no **rodapé** as mesmas manchas do **topo** da seção de baixo (mesma posição/tamanho, ancoradas em `100%`), e a de baixo **não tem fade branco no topo** (só no fim). Ao mudar uma mancha, mude nas duas.

## 9. Páginas feitas com este padrão
| Página | Pasta | Status |
|---|---|---|
| Nuvemshop (`conteudos.sizebay.com/parceria-nuvemshop`) | `nuvemshop/` | **Finalizada** (blocos 01–10, gradiente contínuo 03→04) |
| VTEX | `vtex/` | **Finalizada** (paleta azul, botões rosa `#cf8dad`; IDs do RD: hero `mnhr3s8z`, form `mnhrcpmi`, plataforma `mx9cc0oh`, vazia `mxd79b9n`) |

### Como começar uma página nova a partir da Nuvemshop (ex.: VTEX)
1. Criar a pasta `vtex/` e copiar **sem alterar** `00-animacoes.html` (já feito); na VTEX o CSS global foi fundido no `00-css-completo.css` (CSS num lugar só).
2. Copiar `01…10` de `nuvemshop/` como ponto de partida e trocar só textos, imagens, links e a plataforma (ex.: "Integre na sua Nuvemshop" → "Integre na sua VTEX"; logos/prints da VTEX). Manter as classes, `sbz-nofx` e `--i`.
3. Pegar os **IDs novos** das seções e do formulário no RD (hero, formulário, bloco 03, bloco 04, seção vazia) e gerar o `00-css-completo.css` da página trocando os IDs antigos (`mnhr3s8z`, `mnhrcpmi`, `mx9cc0oh`, `mx9cc20d`, `mxd79b9n`). **Nunca reutilizar os IDs da Nuvemshop.**
4. Se o Figma tiver gradiente contínuo entre seções, seguir a seção 8.
5. Testar na página publicada (aba anônima, esperar ~10 s, rolar devagar) e no notebook 1366×650.
6. Entregar sempre todos os arquivos editados, juntos e em ordem (00 → 10).

### VTEX — o que mudou em relação à Nuvemshop (`vtex/`)
- **Blocos:** 01 hero · 02 logos · 03 plataforma-faixa · 04 dúvida · 05 benefícios · 06 integração (substitui o vídeo: foto + 3 passos) · 07 cta · 08 rodapé. Saíram "confiança" e "ciência".
- **Cores (sistema azul Sizebay):** fundo claro `#eef7ff`/`#dcedfc` com gradiente em azul; textos navy `#07385a` e corpo `#2f4f6b`; acento `#1f6fa8`; **blocos escuros para contraste:** benefícios e CTA (`#07385a → #1f6fa8 → #4299d7`), com botão branco. Sem rosa/lilás (gradientes, anéis, sombras).
- **IDs a trocar no `00-css-completo.css` e nos blocos 01–03:** `HERO_ID` (seção do hero), `FORM_ID` (caixa do formulário), `PLAT_ID` (seção do bloco 03) e `VAZIA_ID` (seção vazia entre CTA e rodapé, se houver). Use localizar-e-substituir pelo ID real do RD.
- Logos VTEX são SVG inline (hero/CTA já com o divisor; rodapé só a VTEX).

> **Entrega:** os códigos são mostrados no chat para copiar (não enviar como download). Ver `CLAUDE.md`.

- **CSS num lugar só (VTEX):** `00-css-completo.css` = único arquivo de CSS da página (campo de CSS do RD). Não há bloco HTML de CSS global. Só o `<style>` interno de cada bloco continua dentro do próprio bloco.

## 10. Lições da VTEX (aplicar na próxima página)
- **Entrega:** página-artefato com um card por arquivo, botão Copiar e campos de ID no topo (substituem `HERO_ID`/`FORM_ID`/`PLAT_ID`/`VAZIA_ID` na hora; aceitam o ID completo colado). Pré-preencher os IDs conhecidos. Republicar a página a cada mudança.
- **CSS num lugar só:** `00-css-completo.css` (campo de CSS da página). Sem bloco HTML de CSS global. Ao recolar, apagar o CSS antigo antes.
- **Figma é a fonte da verdade:** o usuário muda cores no Figma durante o trabalho (ex.: botões viraram rosa `#cf8dad`, benefícios ficou claro). Antes de entregar, reler o Figma (fills por `use_figma`, screenshot em alta) e comparar.
- **Botões:** todos com a mesma interação (brilho no hover, seta, pulso). Incluir o botão do formulário nativo. Nunca usar `!important` no `box-shadow` do botão: ele bloqueia a animação de pulso.
- **Formulário sem "pisca":** a caixa inteira fica `opacity:0` até `.sbz-form-ready` (regra dentro do bloco do hero, igual à Nuvemshop). Não esconder só os filhos nem mover a regra para o CSS da página: ficou pior.
- **Logos (marquee):** as cópias do marquee NÃO podem ser recriadas depois da entrada (nascem sem animação). Só recriar se a quantidade mudar. Ordem de entrada pela posição na tela (esquerda para direita), cópias incluídas. A entrada espera a hero (`.sbz-hero.is-in` + 250 ms), com segurança de 3,5 s; não espera rolar.
- **Seção vazia do RD** (faixa branca antes do rodapé): some sozinha por CSS (`[id^="rd-section-"]:has(.sbz-cta) + ...:not(:has([class*="sbz-"]))`) e por JS no bloco do CTA, sem depender do ID.
- **Imagem com zoom no hover:** `overflow:hidden` + `isolation:isolate` na moldura, `scale(1.08)` na `img`, só com `(hover:hover)` e desligado com reduzir movimento.
- **Teste local:** Playwright com a página isolada; para ver o estado final desligar transições (`*{transition:none!important}`) e esperar ~2,5 s.
