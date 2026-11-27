<title>Código dos Blocos</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Outfit:wght@300;400;500;600&display=swap">
<style>
  /* Layout: lista de cartões, um por bloco. Cada cartão tem um botão grande de copiar. */
  :root {
    --bg: #f5f4f7;
    --surface: #ffffff;
    --fg: #202329;
    --muted: #5d636d;
    --line: #e0dfe6;
    --accent: #ff9acb;
    --accent-strong: #ffb3d8;
    --on-accent: #202329;
    --code-bg: #202329;
    --code-fg: #e9eaee;
    --ok: #1c7a4d;
    --font-display: "Anton", "Impact", sans-serif;
    --font-body: "Outfit", system-ui, -apple-system, "Segoe UI", sans-serif;
    --font-mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg: #17191d; --surface: #202329; --fg: #f2f2f5; --muted: #a2a7b0; --line: #343840;
      --code-bg: #14161a; --code-fg: #e4e6ea; --ok: #5fd39a; color-scheme: dark;
    }
  }
  :root[data-theme="dark"] {
    --bg: #17191d; --surface: #202329; --fg: #f2f2f5; --muted: #a2a7b0; --line: #343840;
    --code-bg: #14161a; --code-fg: #e4e6ea; --ok: #5fd39a; color-scheme: dark;
  }
  * { box-sizing: border-box; }
  body {
    background: var(--bg); color: var(--fg); font-family: var(--font-body); font-size: 16px; line-height: 1.5;
    padding-block: 40px 64px;
    padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
  }
  .wrap { max-width: 880px; margin: 0 auto; display: grid; gap: 28px; }
  header h1 { font-family: var(--font-display); font-weight: 400; font-size: clamp(32px, 7vw, 48px); line-height: 1.1; letter-spacing: -.5px; text-transform: uppercase; text-wrap: balance; margin: 0 0 10px; }
  header p { margin: 0; color: var(--muted); max-width: 62ch; }
  .tip { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 16px; font-size: 15px; display: grid; gap: 4px; }
  .tip b { font-weight: 600; }
  .tip span { color: var(--muted); }

  ol.list { list-style: none; margin: 0; padding: 0; display: grid; gap: 14px; }
  .card { background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 18px; display: grid; gap: 14px; }
  .top { display: flex; gap: 14px; align-items: flex-start; justify-content: space-between; flex-wrap: wrap; }
  .meta { min-width: 0; flex: 1 1 260px; display: grid; gap: 4px; }
  .tag { font-size: 12px; font-weight: 600; letter-spacing: 1.2px; text-transform: uppercase; color: var(--muted); }
  .name { font-size: 20px; font-weight: 600; margin: 0; line-height: 1.25; }
  .desc { margin: 0; color: var(--muted); font-size: 15px; }
  .chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 6px; }
  .chip { font-size: 13px; padding: 3px 10px; border-radius: 999px; border: 1px solid var(--line); color: var(--muted); }
  .chip.where { background: var(--accent); border-color: var(--accent); color: var(--on-accent); font-weight: 500; }
  .mono { font-family: var(--font-mono); font-size: 12.5px; }

  .copy { appearance: none; border: 0; cursor: pointer; font: inherit; font-weight: 600; letter-spacing: .3px; color: var(--on-accent); background: var(--accent);
    border-radius: 999px; padding: 14px 26px; min-height: 48px; display: inline-flex; align-items: center; gap: 10px; transition: background-color .2s, transform .2s; flex: none; }
  .copy:hover { background: var(--accent-strong); transform: translateY(-1px); }
  .copy:active { transform: scale(.98); }
  .copy:focus-visible, summary:focus-visible { outline: 3px solid var(--fg); outline-offset: 3px; }
  .copy[data-state="ok"] { background: var(--ok); color: #fff; }
  .copy svg { width: 18px; height: 18px; flex: none; }
  @media (max-width: 560px) { .copy { width: 100%; justify-content: center; } }

  details { border-top: 1px solid var(--line); padding-top: 12px; }
  summary { cursor: pointer; font-weight: 500; font-size: 15px; color: var(--muted); list-style: none; display: flex; align-items: center; gap: 8px; width: fit-content; }
  summary::-webkit-details-marker { display: none; }
  summary::before { content: "▸"; display: inline-block; transition: transform .2s; }
  details[open] summary::before { transform: rotate(90deg); }
  .hint { margin: 10px 0 8px; font-size: 14px; color: var(--muted); min-height: 21px; }
  textarea { width: 100%; height: 320px; resize: vertical; font-family: var(--font-mono); font-size: 12.5px; line-height: 1.5; background: var(--code-bg); color: var(--code-fg); border: 0; border-radius: 10px; padding: 14px; white-space: pre; overflow: auto; tab-size: 2; }


  .pv { border-top: 1px solid var(--line); padding-top: 12px; }
  .pv > summary { font-weight: 600; color: var(--fg); }
  .pvbar { display: flex; gap: 8px; margin: 12px 0; flex-wrap: wrap; }
  .pvbtn { font: inherit; font-size: 14px; font-weight: 500; padding: 8px 14px; border-radius: 999px; border: 1px solid var(--line); background: transparent; color: var(--fg); cursor: pointer; }
  .pvbtn[aria-pressed="true"] { background: var(--fg); color: var(--bg); border-color: var(--fg); }
  .pvbtn:focus-visible { outline: 3px solid var(--fg); outline-offset: 3px; }
  .pvnote { font-size: 13px; color: var(--muted); margin: 0 0 10px; }
  .pvbox { position: relative; overflow: hidden; width: 100%; border-radius: 10px; border: 1px solid var(--line); background: #888; }
  .pvbox iframe { position: absolute; top: 0; left: 0; border: 0; background: #fff; display: block; transform-origin: top left; }
  .toast { position: fixed; left: 50%; bottom: max(20px, env(safe-area-inset-bottom, 0px)); transform: translate(-50%, 16px); background: var(--fg); color: var(--bg); padding: 10px 18px; border-radius: 999px; font-size: 14px; font-weight: 500; opacity: 0; pointer-events: none; transition: opacity .2s, transform .2s; max-width: calc(100% - 32px); text-align: center; }
  .toast.show { opacity: 1; transform: translate(-50%, 0); }
  @media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>

<div class="wrap">
  <header>
    <h1>Código dos blocos</h1>
    <p>LP do Calendário de Moda 2027. Clique em <b>Copiar código</b> no bloco e cole no RD Station. O arquivo vai inteiro, sem editar nada.</p>
  </header>

  <div class="tip">
    <b>Antes de colar um bloco novo</b>
    <span>Substitua o conteúdo do componente que já existe. Se o componente antigo ficar na página junto com o novo, o estilo antigo continua valendo.</span>
  </div>

  <ol class="list" id="list"></ol>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
const FILES = /*__DATA__*/[];
const ASSETS = /*__ASSETS__*/{};
const ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
const OK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const list = document.getElementById('list'), toast = document.getElementById('toast');
let tt;
function say(msg) { toast.textContent = msg; toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 2400); }

function legacyCopy(text) {
  const ta = document.createElement('textarea');
  ta.value = text; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
  document.body.appendChild(ta); ta.select();
  let ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
  ta.remove(); return ok;
}
async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch (e) { return legacyCopy(text); }
}

FILES.forEach((f, i) => {
  const li = document.createElement('li');
  li.className = 'card';
  li.innerHTML = `
    <div class="top">
      <div class="meta">
        <span class="tag">${f.tag}</span>
        <h2 class="name">${f.name}</h2>
        <p class="desc">${f.desc}</p>
        <div class="chips">
          <span class="chip where">Colar em: ${f.where}</span>
          <span class="chip mono">${f.file}</span>
          <span class="chip">${f.kb} KB · ${f.lines} linhas</span>
        </div>
      </div>
      <button class="copy" type="button" id="copy-${i}">${ICON}<span>Copiar código</span></button>
    </div>
    ${f.kind === 'html' ? `<details class="pv">
      <summary>Ver como ficou</summary>
      <div class="pvbar" role="group" aria-label="Tamanho da tela">
        <button class="pvbtn" type="button" data-mode="d" aria-pressed="true">Computador</button>
        <button class="pvbtn" type="button" data-mode="m" aria-pressed="false">Celular</button>
      </div>
      <p class="pvnote">Pré-visualização do bloco sozinho. Role dentro dela para ver as animações.</p>
      <div class="pvbox"></div>
    </details>` : ''}
    <details class="cd">
      <summary>Ver o código</summary>
      <p class="hint" id="hint-${i}">Se o botão não copiar neste navegador, clique no código, use Ctrl+A e depois Ctrl+C.</p>
      <textarea id="code-${i}" readonly spellcheck="false" aria-label="Código de ${f.file}"></textarea>
    </details>`;
  list.appendChild(li);

  const btn = li.querySelector('.copy'), det = li.querySelector('details.cd'), ta = li.querySelector('textarea');
  const fill = () => { if (!ta.value) ta.value = f.code; };
  det.addEventListener('toggle', () => { if (det.open) fill(); });
  ta.addEventListener('focus', () => ta.select());
  const pv = li.querySelector('.pv');
  if (pv) {
    const box = pv.querySelector('.pvbox'); let mode = 'd', frame = null;
    function srcdoc() {
      let h = f.code; Object.keys(ASSETS).forEach(u => { h = h.split(u).join(ASSETS[u]); });
      return '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>html,body{margin:0}body{background:#fff}</style></head><body>' + h + '</body></html>';
    }
    function layout() {
      if (!frame) return;
      const H = { '01-faixa.html': [64, 64], '02-hero.html': [800, 900], '03-para-quem-e.html': [860, 1500], '04-planeje-antes.html': [840, 1250], '06-rodape.html': [392, 640], '04-rodape.html': [392, 640], '02-hero-obrigada.html': [800, 900], '03-outros-materiais.html': [900, 1500] };
      const hh = H[f.file] || [720, 760];
      const avail = box.clientWidth, w = mode === 'm' ? 390 : 1280, hgt = mode === 'm' ? hh[1] : hh[0];
      const s = Math.min(1, avail / w);
      frame.style.width = w + 'px'; frame.style.height = hgt + 'px';
      frame.style.transform = 'scale(' + s + ')'; frame.style.left = Math.max(0, Math.round((avail - w * s) / 2)) + 'px';
      box.style.height = Math.round(hgt * s) + 'px';
    }
    function build() {
      box.innerHTML = ''; frame = document.createElement('iframe');
      frame.setAttribute('sandbox', 'allow-scripts'); frame.setAttribute('title', 'Pré-visualização de ' + f.file);
      frame.srcdoc = srcdoc(); box.appendChild(frame); layout();
    }
    pv.addEventListener('toggle', () => { if (pv.open && !frame) build(); else layout(); });
    pv.querySelectorAll('.pvbtn').forEach(b => b.addEventListener('click', () => {
      mode = b.dataset.mode; pv.querySelectorAll('.pvbtn').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      build();
    }));
    window.addEventListener('resize', layout);
  }


  btn.addEventListener('click', async () => {
    const ok = await copyText(f.code);
    if (ok) {
      btn.dataset.state = 'ok'; btn.innerHTML = OK + '<span>Copiado</span>';
      say(f.file + ' copiado. Agora é só colar no RD.');
      setTimeout(() => { btn.dataset.state = ''; btn.innerHTML = ICON + '<span>Copiar código</span>'; }, 2600);
    } else {
      det.open = true; fill(); ta.focus(); ta.select();
      say('Este navegador bloqueou a cópia automática. O código está selecionado: use Ctrl+C.');
    }
  });
});
</script>
