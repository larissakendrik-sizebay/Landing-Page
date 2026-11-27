import re
from pathlib import Path

R = Path('/home/user/lp-calendario')
OUT = R / 'typ' / 'blocks'
OUT.mkdir(parents=True, exist_ok=True)
CF = 'https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$'


def rep(t, old, new, n=1):
    assert t.count(old) >= 1, 'not found: ' + old[:80]
    return t.replace(old, new, n)


def sub(t, pat, new, flags=re.S):
    out, k = re.subn(pat, lambda m: new, t, count=1, flags=flags)
    assert k == 1, 'regex not found: ' + pat[:80]
    return out


# ================= 01 faixa (igual à da LP) =================
(OUT / '01-faixa.html').write_text((R / 'blocks/01-faixa.html').read_text(encoding='utf-8'), encoding='utf-8')

# ================= 04 rodapé (igual ao da LP) =================
f = (R / 'blocks/06-rodape.html').read_text(encoding='utf-8')
f = rep(f, 'BLOCO 06', 'BLOCO 04') if 'BLOCO 06' in f else f
(OUT / '04-rodape.html').write_text(f, encoding='utf-8')

# ================= 02 hero da página de obrigada =================
h = (R / 'blocks/02-hero.html').read_text(encoding='utf-8')

h = sub(h, r'<!-- =+\s*BLOCO 02 · Hero.*?=+ -->', '''<!-- ============================================================
  OBRIGADA · BLOCO 02 · Hero (título, texto, botão de download do PDF e leque de páginas)
  Cole este arquivo inteiro em um componente "HTML" do RD Station.
  Autocontido (HTML + CSS + JS). Tudo escopado em .cm27-hero.
  >>> Antes de colar: troque COLE-AQUI-O-LINK-DO-PDF pelo link do PDF (aparece 1 vez, no botão).
============================================================ -->''')

# grid: texto (492px) + leque (548px), como no design
h = sub(h, r'    grid-template-columns: minmax\(0, 485px\) minmax\(0, 1fr\);[^\n]*\n    column-gap: clamp\(32px, 5\.2vw, 100px\);[^\n]*\n',
        '    grid-template-columns: minmax(0, 492px) minmax(0, 548px);   /* texto 492px + leque 548px (design) */\n    justify-content: space-between;\n    column-gap: clamp(24px, 3.7vw, 40px);\n')

# botão: ícone de download (uma seta só, desce no hover)
h = sub(h, r'  /\* Seta: no hover a atual sai.*?\.cm27-hero__cta:active', '''  /* Ícone de download: no hover a seta desce um pouco */
  .cm27-hero__cta-arrow { position: relative; display: block; width: 26px; height: 26px; flex: none; }
  .cm27-hero__cta-arrow svg { display: block; width: 100%; height: 100%; transition: transform .35s cubic-bezier(.2, .8, .2, 1); }
  @media (hover: hover) and (pointer: fine) {
    .cm27-hero__cta:hover { transform: translateY(-2px); box-shadow: 0 10px 22px rgba(0, 0, 0, .28); background: #ffb0d7; border-color: #ffb0d7; }
    .cm27-hero__cta:hover .cm27-hero__cta-arrow svg { transform: translateY(3px); }
  }
  .cm27-hero__cta:active''')

# leque no lugar do mockup
h = sub(h, r'  /\* -+ Mockup -+ \*/.*?  @keyframes cm27-hero-float \{[^\n]*\n  @keyframes cm27-hero-rise', '''  /* ---------- Leque de páginas do e-book ---------- */
  .cm27-hero__media { position: relative; width: 100%; justify-self: end; }
  .cm27-hero__fan { position: relative; width: 100%; aspect-ratio: 548 / 600; animation: cm27-hero-fanfloat 8s ease-in-out 2s infinite; }
  /* As imagens do RD já trazem sombra embutida e margem transparente (cartão de 605×858 dentro de 748×1000) */
  .cm27-pg {
    position: absolute; left: var(--l); top: var(--t); width: 68.43%; z-index: var(--z);
    pointer-events: none;                              /* só a área visível da página (.cm27-pg__hit) recebe o mouse */
    transform: translate3d(var(--dx, 0px), var(--dy, 0px), 0);   /* parallax (JS) */
  }
  .cm27-pg.is-top { z-index: 10; }
  .cm27-pg__card {
    position: relative; display: block; width: 100%; aspect-ratio: 748 / 1000;
    transform: rotate(var(--r)); transform-origin: 49.93% 47.1%;
    transition: transform .55s cubic-bezier(.2, .8, .2, 1);
    pointer-events: none;
  }
  .cm27-pg__card.is-hover { transform: translateY(-3.5%) rotate(calc(var(--r) * .55)); }
  .cm27-pg__card img { display: block; width: 100%; height: 100%; user-select: none; -webkit-user-drag: none; }
  .cm27-pg__hit { position: absolute; inset: 4.2% 9.63% 10% 9.49%; pointer-events: auto; }

  @keyframes cm27-hero-fanfloat { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-8px); } }
  @keyframes cm27-hero-fan-in { from { opacity: 0; transform: translate(var(--ex), var(--ey)) rotate(0deg) scale(.88); } to { opacity: 1; transform: rotate(var(--r)); } }
  @keyframes cm27-hero-rise''')
h = sub(h, r'  @keyframes cm27-hero-mock [^\n]*\n', '')

h = rep(h, '''  .cm27-hero.is-js .cm27-rise,
  .cm27-hero.is-js .cm27-hero__media { opacity: 0; }''', '''  .cm27-hero.is-js .cm27-rise,
  .cm27-hero.is-js .cm27-pg__card { opacity: 0; }''')
h = rep(h, '''  .cm27-hero.is-in .cm27-rise,
  .cm27-hero.is-in .cm27-hero__media { opacity: 1; }''', '''  .cm27-hero.is-in .cm27-rise,
  .cm27-hero.is-in .cm27-pg__card { opacity: 1; }''')
h = sub(h, r'  \.cm27-hero\.is-in \.cm27-hero__media \{ animation: cm27-hero-mock[^\n]*\n',
        '  .cm27-hero.is-in .cm27-pg__card { animation: cm27-hero-fan-in 1.05s cubic-bezier(.2, .7, .2, 1) calc(250ms + var(--k) * 140ms) backwards; }\n')
h = rep(h, '.cm27-hero.is-js .cm27-rise, .cm27-hero.is-js .cm27-hero__media { opacity: 1 !important; }',
        '.cm27-hero.is-js .cm27-rise, .cm27-hero.is-js .cm27-pg__card { opacity: 1 !important; }')
h = rep(h, '    .cm27-hero__media { justify-self: center; max-width: min(100%, 460px); }',
        '    .cm27-hero__media { justify-self: center; width: min(100%, 440px); }')

# ---- HTML ----
h = sub(h, r'<h1 class="cm27-hero__title".*?</h1>',
        '<h1 class="cm27-hero__title" id="cm27-hero-title" data-cm27-words>Seu calendário já está<br class="cm27-br"> disponível!</h1>')
h = sub(h, r'<p class="cm27-hero__lead cm27-rise" style="--i:3">.*?</p>',
        '<p class="cm27-hero__lead cm27-rise" style="--i:3">Também enviamos o material para o <strong>e-mail cadastrado.</strong> Caso não encontre, confira as caixas de promoções e spam.</p>')
DL = ('<svg class="cm27-hero__arrow" aria-hidden="true" focusable="false" viewBox="0 0 26 26" fill="none" xmlns="http://www.w3.org/2000/svg">'
      '<path d="M13 4v12M7.5 11.5L13 17l5.5-5.5M5 21h16" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" stroke="currentColor"/></svg>')
h = sub(h, r'<a class="cm27-hero__cta cm27-rise".*?</a>',
        '<a class="cm27-hero__cta cm27-rise" style="--i:4" href="COLE-AQUI-O-LINK-DO-PDF" download target="_blank" rel="noopener" data-cm27-cta>\n'
        '        <span>Baixar agora</span>\n'
        '        <span class="cm27-hero__cta-arrow" aria-hidden="true">' + DL + '</span>\n      </a>')
fan = f'''<div class="cm27-hero__media" data-cm27-media>
      <div class="cm27-hero__fan" data-cm27-fan>
        <div class="cm27-pg" data-depth=".4" style="--l:-0.70%; --t:-0.05%; --r:-9deg; --z:1; --k:0; --ex:42%; --ey:6%">
          <div class="cm27-pg__card"><img src="{CF}tw0kh085e28" alt="Página do e-book Calendário de Moda 2027" width="748" height="1000" decoding="async"><span class="cm27-pg__hit"></span></div>
        </div>
        <div class="cm27-pg" data-depth=".6" style="--l:33.53%; --t:1.28%; --r:5deg; --z:2; --k:1; --ex:-42%; --ey:8%">
          <div class="cm27-pg__card"><img src="{CF}trplsdqx9h" alt="Página de janeiro com semanas de moda e feiras" width="748" height="1000" decoding="async"><span class="cm27-pg__hit"></span></div>
        </div>
        <div class="cm27-pg" data-depth=".8" style="--l:28.43%; --t:19.24%; --r:16deg; --z:3; --k:2; --ex:-30%; --ey:-10%">
          <div class="cm27-pg__card"><img src="{CF}tw0kh085e28" alt="Página de conclusão do e-book" width="748" height="1000" decoding="async"><span class="cm27-pg__hit"></span></div>
        </div>
        <div class="cm27-pg" data-depth="1" style="--l:10.95%; --t:17.24%; --r:-3deg; --z:4; --k:3; --ex:0%; --ey:14%">
          <div class="cm27-pg__card"><img src="{CF}xhj7f32ekrm" alt="Capa do e-book Calendário de Moda 2027" width="748" height="1000" decoding="async" fetchpriority="high"><span class="cm27-pg__hit"></span></div>
        </div>
      </div>
    </div>'''
h = sub(h, r'<div class="cm27-hero__media" data-cm27-media>.*?\n    </div>\n  </div>\n</section>', fan + '\n  </div>\n</section>')

# ---- JS ----
JS = r'''<script>
(function () {
  var root = document.querySelector('[data-cm27-hero]');
  if (!root || root.dataset.ready) return;
  root.dataset.ready = '1';

  /* Full-bleed: ocupa a largura da janela mesmo dentro de container com recuo (RD) */
  function bleed() {
    root.style.width = document.documentElement.clientWidth + 'px';
    root.style.maxWidth = 'none';
    root.style.marginLeft = '0px';
    root.style.marginLeft = (-root.getBoundingClientRect().left) + 'px';
  }
  bleed();
  window.addEventListener('resize', bleed);
  window.addEventListener('load', bleed);
  setTimeout(bleed, 300); setTimeout(bleed, 1500);

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Título: cada palavra vira uma "máscara" para subir em sequência */
  var title = root.querySelector('[data-cm27-words]');
  if (title && !title.dataset.split) {
    title.dataset.split = '1';
    var nodes = Array.prototype.slice.call(title.childNodes), wi = 0;
    title.textContent = '';
    nodes.forEach(function (n) {
      if (n.nodeType === 1 && n.tagName === 'BR') { title.appendChild(n); return; }
      (n.textContent || '').split(/\s+/).filter(Boolean).forEach(function (w) {
        var m = document.createElement('span'); m.className = 'cm27-w'; m.style.setProperty('--wi', wi++);
        var sp = document.createElement('span'); sp.textContent = w; m.appendChild(sp);
        title.appendChild(m); title.appendChild(document.createTextNode(' '));
      });
    });
  }

  /* Entrada: quando a fonte estiver pronta (ou após 900ms) */
  var started = false;
  function start() { if (started) return; started = true; requestAnimationFrame(function () { root.classList.add('is-in'); }); }
  if (reduce) { root.classList.add('is-in'); } else {
    var ready = [document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()];
    Promise.all(ready).then(start); setTimeout(start, 900);
  }
  if (reduce) return;

  /* Interações só com mouse: página sob o cursor vem para a frente + parallax em camadas + brilho que acompanha o mouse */
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;

  var pages = Array.prototype.slice.call(root.querySelectorAll('.cm27-pg'));
  pages.forEach(function (pg) {
    var card = pg.querySelector('.cm27-pg__card'), hit = pg.querySelector('.cm27-pg__hit'), t;
    hit.addEventListener('pointerenter', function () { clearTimeout(t); pages.forEach(function (o) { if (o !== pg) o.classList.remove('is-top'); }); pg.classList.add('is-top'); card.classList.add('is-hover'); });
    hit.addEventListener('pointerleave', function () { card.classList.remove('is-hover'); t = setTimeout(function () { pg.classList.remove('is-top'); }, 380); });
  });

  var cur = pages.map(function () { return { x: 0, y: 0 }; }), tgt = pages.map(function () { return { x: 0, y: 0 }; });
  var g = { x: 72, y: 50, tx: 72, ty: 50 };
  var visible = true, running = false;
  function loop() {
    var moving = false;
    pages.forEach(function (pg, i) {
      var dx = tgt[i].x - cur[i].x, dy = tgt[i].y - cur[i].y;
      if (Math.abs(dx) > 0.01 || Math.abs(dy) > 0.01) { cur[i].x += dx * 0.08; cur[i].y += dy * 0.08; moving = true; }
      pg.style.setProperty('--dx', cur[i].x.toFixed(2) + 'px');
      pg.style.setProperty('--dy', cur[i].y.toFixed(2) + 'px');
    });
    var gx = g.tx - g.x, gy = g.ty - g.y;
    if (Math.abs(gx) > 0.01 || Math.abs(gy) > 0.01) { g.x += gx * 0.09; g.y += gy * 0.09; moving = true; }
    root.style.setProperty('--gx', g.x.toFixed(1) + '%');
    root.style.setProperty('--gy', g.y.toFixed(1) + '%');
    if (moving && visible) requestAnimationFrame(loop); else running = false;
  }
  function kick() { if (!running && visible) { running = true; requestAnimationFrame(loop); } }
  root.addEventListener('pointermove', function (e) {
    var r = root.getBoundingClientRect();
    var nx = ((e.clientX - r.left) / r.width) * 2 - 1, ny = ((e.clientY - r.top) / r.height) * 2 - 1;
    pages.forEach(function (pg, i) { var d = parseFloat(pg.dataset.depth) || 0; tgt[i].x = -nx * d * 16; tgt[i].y = -ny * d * 10; });
    g.tx = (e.clientX - r.left) / r.width * 100; g.ty = (e.clientY - r.top) / r.height * 100;
    kick();
  });
  root.addEventListener('pointerleave', function () { tgt.forEach(function (t) { t.x = 0; t.y = 0; }); g.tx = 72; g.ty = 50; kick(); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) kick(); }).observe(root);
})();
</script>'''
h = sub(h, r'<script>\n\(function \(\) \{\n  var root = document\.querySelector\(\'\[data-cm27-hero\]\'\).*?</script>', JS)
(OUT / '02-hero-obrigada.html').write_text(h, encoding='utf-8')
print('hero ok', len(h))
