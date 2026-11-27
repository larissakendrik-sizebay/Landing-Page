import json, re, base64, io, subprocess
from pathlib import Path
from PIL import Image

S = Path('/tmp/claude-0/-home-user/6876611a-e3b3-5ca1-9fbe-89a6ab72e872/scratchpad/art')
T = Path('/home/user/lp-calendario/typ')
cache = S / 'imgcache'
cache.mkdir(exist_ok=True)
WIDTH = {'4tpaoklllts': 1500}


def data_uri_remote(url):
    key = re.sub(r'\W', '', url.split('/')[-1])
    f = cache / (key + '.bin')
    if not f.exists():
        subprocess.run(['curl', '-sfL', '-o', str(f), url], check=True)
    im = Image.open(f).convert('RGBA')
    w = WIDTH.get(key, 700 if im.width > 1100 else 420)
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=62 if key in WIDTH else 80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()


def data_uri_file(path, w=700):
    im = Image.open(path).convert('RGBA')
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=82, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()


ITEMS = [
 ('01-faixa.html', 'Faixa em loop', 'Bloco 1', 'html', 'Componente HTML', 'Faixa rosa que corre sempre para a direita. É a mesma da landing page.'),
 ('02-hero-obrigada.html', 'Hero da obrigada', 'Bloco 2', 'html', 'Componente HTML', 'Logo, título, texto, botão que baixa o PDF e o leque de páginas do e-book. Antes de colar, troque COLE-AQUI-O-LINK-DO-PDF pelo link do PDF (aparece uma vez, no botão).'),
 ('03-outros-materiais.html', 'Achamos que você também vai gostar', 'Bloco 3', 'html', 'Componente HTML', 'Dois cards de outros materiais, cada um com imagem, título, texto e botão. Antes de colar, troque COLE_URL_CARD_CUSTO_INCERTEZA e COLE_URL_CARD_ANATOMIA pelas URLs das imagens no RD (arquivos card-custo-da-incerteza.webp e card-anatomia-da-pagina-de-produto.webp).'),
 ('04-rodape.html', 'Rodapé', 'Bloco 4', 'html', 'Componente HTML', 'Logos, botão Topo, texto e redes sociais da Sizebay. É o mesmo da landing page.'),
]
data, assets = [], {}
for fn, name, tag, kind, where, desc in ITEMS:
    txt = (T / 'blocks' / fn).read_text(encoding='utf-8')
    for u in re.findall(r'https://d335luupugsy2\.cloudfront\.net/[^"\')\s]+', txt):
        if u not in assets:
            assets[u] = data_uri_remote(u)
    data.append({'file': fn, 'name': name, 'tag': tag, 'kind': kind, 'where': where, 'desc': desc,
                 'kb': round(len(txt.encode()) / 1024, 1), 'lines': txt.count('\n') + 1, 'code': txt})
assets['COLE_URL_CARD_CUSTO_INCERTEZA'] = data_uri_file(T / 'assets/card-custo-da-incerteza.webp')
assets['COLE_URL_CARD_ANATOMIA'] = data_uri_file(T / 'assets/card-anatomia-da-pagina-de-produto.webp')

esc = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--')
html = (S / 'page2.tpl').read_text(encoding='utf-8')
html = html.replace('/*__DATA__*/[]', esc(data)).replace('/*__ASSETS__*/{}', esc(assets))
for a, b in [
    ('<title>Código dos Blocos</title>', '<title>Código da Página de Obrigada</title>'),
    ('<h1>Código dos blocos</h1>', '<h1>Página de obrigada · PT</h1>'),
    ('LP do Calendário de Moda 2027. Clique em <b>Copiar código</b> no bloco e cole no RD Station. O arquivo vai inteiro, sem editar nada.',
     'Página de obrigada do Calendário de Moda 2027. Veja como ficou em <b>Ver como ficou</b> e clique em <b>Copiar código</b> para colar no RD Station. Cada bloco avisa o que trocar antes de colar.'),
]:
    assert a in html, a
    html = html.replace(a, b)
(S / 'page-typ.html').write_text(html, encoding='utf-8')
print('ok', round(len(html) / 1024), 'KB', len(assets), 'assets')
