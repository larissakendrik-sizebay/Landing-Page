# Padrão de animações — blocos HTML do RD Station

Este é o padrão que funcionou (arquivo de interações da página Nuvemshop). **Use exatamente assim nas próximas páginas.** Exemplos prontos em `nuvemshop/`.

## 1. Estrutura (CSS)

Cada bloco tem uma classe raiz própria (`.sbz-xx`) e três estados, aplicados pelo JS:

| Classe na raiz | Significado |
|---|---|
| `is-ready` | JS rodou. Só agora os itens `.sbz-rise` ficam escondidos e ganham `transition`. |
| `is-in` | O bloco chegou na tela: os itens entram em sequência. |
| `is-done` | Entrada terminou (~1,8 s depois): zera o `transition-delay` para o hover não ter atraso. |

```css
@keyframes sbz-fs{to{opacity:1;transform:none}}            /* rede de segurança */

.sbz-xx.is-ready .sbz-rise{
  transition:opacity .8s ease,transform .8s cubic-bezier(.2,.7,.2,1);
  transition-delay:calc(var(--i,0) * .1s);                  /* escalonamento via --i */
}
.sbz-xx:not(.is-in) .sbz-rise{
  opacity:0;transform:translateY(26px);
  animation:sbz-fs .01s 4s forwards;                         /* se o JS falhar, aparece em 4 s */
}
.sbz-xx.is-done .sbz-rise{transition-delay:0s !important}
@media (prefers-reduced-motion:reduce){
  .sbz-xx.is-ready .sbz-rise{transition:none}
  .sbz-xx.is-ready:not(.is-in) .sbz-rise{opacity:1;transform:none}
}
```

No HTML, cada item animado leva `class="sbz-rise" style="--i:N"` (N = ordem de entrada: 0, 1, 2…).

**Regras**
- Sem JS tudo fica visível (o estado escondido só vale com `.is-ready`... e o `sbz-fs` revela em 4 s de qualquer forma).
- Elementos com hover próprio (cards, botões) incluem `box-shadow`/`border-color` na `transition` para não brigar com o `.sbz-rise`.
- Respeitar `prefers-reduced-motion`.

## 2. Disparo: só quando o bloco chega na tela (`sbzWatch`)

O problema clássico: a animação rodava antes de o usuário chegar no bloco. O RD mostra a prévia em **iframe**, onde `IntersectionObserver` acha que tudo já está visível. Por isso:

```js
function sbzWatch(el,cb){
  var done=false,tm,P,fe=null;
  function fire(){if(done)return;done=true;clearInterval(tm);cb()}
  try{fe=window.frameElement;P=window.parent;if(fe)void P.innerHeight}catch(e){fe=null}
  if(fe){   // dentro de iframe: mede pela janela de fora
    tm=setInterval(function(){try{
      var r=el.getBoundingClientRect(),f=fe.getBoundingClientRect(),
          t=f.top+r.top,b=f.top+r.bottom;
      if(b>0&&t<P.innerHeight*.85)fire()}catch(e){fire()}},200);
  }else if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(e){
      if(e[0].isIntersecting){io.disconnect();fire()}
    },{threshold:.15,rootMargin:'0px 0px -12% 0px'});
    io.observe(el);
  }else fire();
}
```

Uso:

```js
root.classList.add('is-ready');
sbzWatch(root,function(){
  root.classList.add('is-in');
  setTimeout(function(){root.classList.add('is-done')},1800);
});
```

- `rootMargin -12%` + `threshold .15`: só dispara quando o bloco já entrou um pouco na tela.
- Blocos **abaixo da dobra** nunca devem animar no carregamento.

## 2b. Cada item aparece quando ELE entra na tela (importante)

Disparar o bloco inteiro de uma vez faz itens mais abaixo (textos, tags, subtítulos, cards) já estarem animados quando o usuário chega neles. Regra: **não use `.is-in` para esconder/revelar `.sbz-rise`**; use `.is-vis` por item:

```css
.sbz-xx .sbz-rise:not(.is-vis){opacity:0;transform:translateY(26px);animation:sbz-fs .01s 4s forwards}
```
```js
function sbzReveal(root){
  var els=[].slice.call(root.querySelectorAll('.sbz-rise,.sbz-pop')),q=[],tm=null;
  function flush(){tm=null;q.sort(function(a,b){return els.indexOf(a)-els.indexOf(b)});
    q.forEach(function(el,k){el.style.transitionDelay=(k*.1)+'s';el.classList.add('is-vis')});q=[]}
  els.forEach(function(el){sbzWatch(el,function(){q.push(el);if(!tm)tm=setTimeout(flush,80)})});
}
sbzReveal(root);   // depois de root.classList.add('is-ready')
```
Itens que entram juntos na tela são escalonados (0,1 s cada); itens que ficam abaixo esperam o usuário chegar. `.is-in` continua só para o que é do bloco (contagem de números, carrosséis). O hero (topo da página) continua com `sbzSettle`.

## 3. Esperar o layout assentar (`sbzSettle`) — só no hero

No hero o CSS da seção (no RD) e o formulário nativo demoram a aplicar; animar antes causa "travada". Espera-se (máx. 2,5 s) a seção ter `isolation:isolate` e o formulário a classe `sbz-form-ready`:

```js
function sbzSettle(cb){var t0=Date.now();(function c(){
  var hs=document.getElementById('rd-section-mnhr3s8z'),b=document.getElementById('rd-box-mnhrcpmi');
  var ok=!hs||(getComputedStyle(hs).isolation==='isolate'&&(!b||b.classList.contains('sbz-form-ready')));
  if(ok||Date.now()-t0>2500)cb();else setTimeout(c,60)})()}
sbzWatch(h,function(){sbzSettle(function(){h.classList.add('is-in');/* … */})});
```

(Troque os IDs pelos da nova página.)

## 4. Formulário nativo do RD: sem "pisca"

```css
#rd-box-ID:not(.sbz-form-ready){opacity:0;animation:sbz-form-show .5s ease 4s forwards}
#rd-box-ID.sbz-form-ready{opacity:1;transition:opacity .5s ease}
@keyframes sbz-form-show{to{opacity:1}}
```

Um segundo `<script>` adiciona `sbz-form-ready` quando o CSS da seção e os campos (`input,select`) existem (timeout 6 s).

## 5. Marquee de logos (lição aprendida)

Bug: o lado direito aparecia antes do esquerdo. Causa: os **clones** não tinham `sbz-rise`, então apareciam na hora enquanto os originais entravam em sequência; e o marquee rodava com tudo invisível.

Correção (ver `nuvemshop/02-logos.html`):
- Clones **mantêm** `sbz-rise` e continuam o escalonamento: `c.style.setProperty('--i',Math.min(track.children.length,14))`.
- Pausar até entrar: `.sbz-logos.is-marquee:not(.is-in) .sbz-logos__track{animation-play-state:paused}`.

## 6. Outros padrões que já fazem parte

- **Tag (pill) com contorno girando**: `conic-gradient(from var(--sbz-a) …)` em `border-box`; `--sbz-a` atualizado por `requestAnimationFrame` (3,5 s por volta). Bolinha pulsando com `@keyframes` de `box-shadow`.
- **Números que contam** (`data-to`, `data-pre`, `data-suf`): contam de 0 ao valor com ease-out cúbico, disparados dentro do `sbzWatch`, com atraso `300 + k*120 ms`.
- **Ícones SVG que se desenham**: `pathLength="1"` + `stroke-dasharray:1` e `stroke-dashoffset:1 → 0`.
- **Limpeza das caixas do RD** ao redor do bloco (sobe até `rd-section*`): fundo transparente, `overflow:visible`, zera padding/margin vertical; e `unfix()` solta alturas fixas em px e `flex:0 0 auto` em colunas empilhadas (mobile).
- **Fundo da seção pelo próprio bloco**: `section:has(.sbz-xx){background…!important}` no CSS (sem esperar o JS) + reforço via JS na seção.
- **Botão "Quero testar agora"**: `href="#rd-box-ID" data-sbz-form`; clique faz scroll suave até o formulário (−24 px) e foca o 1º campo após 700 ms.
- **Vídeo YouTube**: capa + botão play; o `iframe` (`youtube-nocookie`, `autoplay=1`) só é criado no clique.

## 7. Checklist para a próxima página

1. Definir prefixo único por bloco (`.sbz-xx`) e IDs da seção/formulário da nova página.
2. Colocar `sbz-nofx` na tag raiz de cada bloco (seção 8) e copiar o scaffold: `@keyframes sbz-fs` + regras `is-ready / is-in / is-done`.
3. Todo item animado: `sbz-rise` + `--i`.
4. JS: limpeza das caixas do RD → `unfix()` → `is-ready` → `sbzWatch` → `is-in` → `is-done`.
5. Hero: adicionar `sbzSettle` e o script `sbz-form-ready`.
6. Clones (marquee/carrossel) herdam a classe de entrada e pausam até `is-in`.
7. Testar **na página publicada e na prévia do RD** (iframe), rolando devagar: nada deve estar animado antes de o bloco aparecer.
8. Conferir `prefers-reduced-motion` e a rede de segurança de 4 s.

## 8. Script global da página × blocos (IMPORTANTE)

A página tem um script global ("Entrada ao rolar a página") que adiciona sozinho `sbz-rv`/`sbz-pre`/`sbz-fx` em `h1–h6`, `p`, `img`, `video` e `[id^=rd-text-|rd-image-|rd-title-|rd-video-|rd-button-]`. Ele ignora o que estiver dentro de `.sbz-hero, .sbz-logos, .sbz-cards, .sbz-stats, .sbz-alert` ou da lista SKIP, que inclui `.sbz-nofx`.

- **Todo bloco novo leva `sbz-nofx` na tag raiz, e TODOS os seus elementos precisam ter animação própria** (`sbz-rise`/`sbz-pop`/`sbz-fade`); com a classe, o script global não anima nada ali dentro (`<section class="sbz-xx sbz-nofx">`). Sem isso o texto anima duas vezes (a do bloco e a do script global) e a página fica "esquisita".
- **Nunca nomeie uma classe `sbz-fx`**: o CSS global dá `.sbz-fx:hover{transform:translateY(-6px);box-shadow:…}` e aparece uma "fita cinza" no hover (aconteceu no bloco 4; renomeado para `sbz-pf`).
- **Nunca use `clip-path` para revelar**: elemento recortado fica invisível para o `IntersectionObserver` e a rede de segurança de 4 s não restaura (os cards sumiram). Use `opacity` + `transform`.

## 9. Painel fixo com rolagem trocando o item (padrão UOL / bloco Dúvidas)

Ver `nuvemshop/06-duvida.html`. Um painel `position:sticky` fica parado na tela e cada rolagem do mouse avança para o próximo texto + imagem; depois do último item a página rola normal.

- `track` com altura `pinH + (N-1)*stepPx`; dentro, `stage` com `position:sticky; top:pinTop`. `stepPx = round(vh*.42)`, `pinTop = max(12, round((vh-pinH)/2))`.
- Progresso `p = (pinTop - track.top)/stepPx`; troca o item ativo quando `|p-ativo| > .55`.
- `settle()`: 140 ms sem rolar, "encaixa" no item mais próximo (respeitando a direção).
- Clique no item: `goTo(i)` com `scrollBy` suave.
- Se algum ancestral tem `overflow` cortando, usa `position:fixed` (modo `is-fallback`).
- Desligado no celular (≤1023px), com `prefers-reduced-motion` ou se o painel não cabe na tela (`pinH > vh-8`); a altura da imagem é limitada para caber.
- Entrada: o bloco inteiro (cabeçalho + painel) entra **junto**, uma vez, via `[data-rv]` + `.is-reveal/.is-armed/.is-in`; sem animação texto a texto.
- Imagens trocam com `opacity` + `translateY` (28px), sem mostrar a própria borda.

## 10. Arquivos de referência (`nuvemshop/`)

`00-css-completo.css` (CSS de fundo de cada seção, por ID) e `01`…`10` (blocos HTML). Os IDs `#rd-section-…` / `#rd-box-…` mudam a cada página.

### Por que o script global atrapalha (visto na LP Nuvemshop)
O script global revela cada `h/p/img` por conta própria (`sbz-pre` → `sbz-rv`) e, ~1,1 s depois, aplica `.sbz-ready{transition:transform .3s,box-shadow .3s,filter .3s !important;transition-delay:0s !important}`. Isso **remove a transição de opacity e o atraso** da animação do nosso bloco: o texto/imagem "já está na tela" ou aparece de uma vez, sem fade. Solução: `sbz-nofx` na raiz + animação própria por item (`.is-vis`). Também: o gatilho dos itens usa `rootMargin -24%` (só anima quando já está bem dentro da tela).

## 11. Motor global (a partir da página Nuvemshop)

A revelação dos itens (`.is-vis`) é feita **uma vez só**, por `nuvemshop/00-animacoes.html`, colado num bloco HTML no FIM da página. Os blocos só trazem o CSS visual (`.sbz-xx .sbz-rise:not(.is-vis){opacity:0;…}`) e marcam os itens com `sbz-rise` / `sbz-pop` / `--i`; **não têm mais `sbzReveal` próprio**.
- Espera a página assentar (load + fontes + 350 ms) antes de revelar qualquer coisa, e decide pela posição real do item (topo < 78% da tela), não pelo IntersectionObserver.
- Itens que entram juntos são escalonados em 0,1 s; sem o motor, a rede de segurança de 4 s do CSS revela tudo.
- Hero, logos e rodapé continuam com `is-in` do próprio bloco; o bloco Dúvidas tem entrada e rolagem próprias.
- Bloco novo: `sbz-nofx` na raiz + `sbz-rise`/`sbz-pop` nos itens. Não crie JS de entrada dentro do bloco.
