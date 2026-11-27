import json, re, base64, io, subprocess, sys
from pathlib import Path
from PIL import Image

S = Path('/tmp/claude-0/-home-user/6876611a-e3b3-5ca1-9fbe-89a6ab72e872/scratchpad/art')
R = Path('/home/user/lp-calendario')
cache = S / 'imgcache'
cache.mkdir(exist_ok=True)

WIDTH = {'4tpaoklllts': 1500}  # hero background; everything else is scaled by rule below


def data_uri(url):
    key = re.sub(r'\W', '', url.split('/')[-1])
    f = cache / (key + '.bin')
    if not f.exists():
        subprocess.run(['curl', '-sfL', '-o', str(f), url], check=True)
    im = Image.open(f).convert('RGBA')
    w = WIDTH.get(key, 700 if im.width > 1100 else 420)
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    q = 62 if key in WIDTH else 80
    im.save(buf, 'WEBP', quality=q, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()


def build(folder, items, tpl_edits, out):
    data, assets = [], {}
    for fn, name, tag, kind, where, desc in items:
        txt = (R / folder / fn).read_text(encoding='utf-8')
        for u in re.findall(r'https://d335luupugsy2\.cloudfront\.net/[^"\')\s]+', txt):
            if u not in assets:
                assets[u] = data_uri(u)
        data.append({'file': fn, 'name': name, 'tag': tag, 'kind': kind, 'where': where, 'desc': desc,
                     'kb': round(len(txt.encode()) / 1024, 1), 'lines': txt.count('\n') + 1, 'code': txt})
    esc = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--')
    html = (S / 'page2.tpl').read_text(encoding='utf-8')
    html = html.replace('/*__DATA__*/[]', esc(data)).replace('/*__ASSETS__*/{}', esc(assets))
    for a, b in tpl_edits:
        assert a in html, a
        html = html.replace(a, b)
    (S / out).write_text(html, encoding='utf-8')
    print(out, round(len(html) / 1024), 'KB', len(assets), 'assets')


EN = [
 ('01-faixa.html', 'Faixa em loop (EN)', 'Bloco 1', 'html', 'Componente HTML', 'Faixa rosa "e-book ✦ Fashion Calendar" que corre sempre para a direita.'),
 ('02-hero.html', 'Hero (EN)', 'Bloco 2', 'html', 'Componente HTML', 'Logo EN, título em 2 linhas, texto, botão e mockup. Imagens EN já configuradas. No celular tudo alinhado à esquerda, com título maior.'),
 ('03-para-quem-e.html', 'Who is the Fashion Calendar 2027 for? (EN)', 'Bloco 3', 'html', 'Componente HTML', 'Quatro cards e o botão que leva ao formulário.'),
 ('04-planeje-antes.html', 'Make the most of every opportunity (EN)', 'Bloco 4', 'html', 'Componente HTML', 'Leque de páginas EN e lista numerada. Imagens EN já configuradas.'),
 ('05-css-rd.css', 'CSS do card, título e formulário (EN)', 'Bloco 5', 'css', 'Edição Avançada → CSS', 'Só aparência. Mesmos IDs da PT, cola inteiro. Não tem pré-visualização porque o formulário é nativo do RD.'),
 ('05-form-entrada.html', 'Entrada do formulário ao rolar (EN)', 'Bloco 5 (extra)', 'script', 'Componente HTML, em qualquer lugar da página', 'Não mostra nada: faz a imagem de fundo da seção e o card do formulário (nativo) aparecerem com animação só quando o visitante rola até eles. Mesmos IDs da PT, cola inteiro. Sem pré-visualização.'),
 ('06-rodape.html', 'Rodapé (EN)', 'Bloco 6', 'html', 'Componente HTML', 'Logo EN, botão Top, texto e redes sociais da Sizebay (site em /en/, Instagram sizebay.global).'),
]
PT = [
 ('01-faixa.html', 'Faixa em loop', 'Bloco 1', 'html', 'Componente HTML', 'Faixa rosa que corre sempre para a direita.'),
 ('02-hero.html', 'Hero', 'Bloco 2', 'html', 'Componente HTML', 'Logo, título em 3 linhas, texto, botão e mockup. O botão leva ao formulário.'),
 ('03-para-quem-e.html', 'Para quem é', 'Bloco 3', 'html', 'Componente HTML', 'Quatro cards e o botão que leva ao formulário.'),
 ('04-planeje-antes.html', 'Aproveite melhor cada oportunidade', 'Bloco 4', 'html', 'Componente HTML', 'Leque de páginas do ebook e a lista numerada.'),
 ('05-css-rd.css', 'CSS do card, título e formulário', 'Bloco 5', 'css', 'Edição Avançada → CSS', 'Só aparência: card #rd-box-mwxs78b1, título #rd-text-mwxu2l3a e formulário #rd-form-joq3m2m5.'),
 ('05-form-entrada.html', 'Entrada do formulário ao rolar', 'Bloco 5 (extra)', 'script', 'Componente HTML, em qualquer lugar da página', 'Não mostra nada: faz a imagem de fundo da seção (#rd-section-mwxscreo) e o card do formulário (nativo) aparecerem com animação só quando o visitante rola até eles. Cola inteiro, sem trocar nada. Sem pré-visualização porque anima um elemento nativo do RD.'),
 ('06-rodape.html', 'Rodapé', 'Bloco 6', 'html', 'Componente HTML', 'Logos, botão Topo, texto e redes sociais da Sizebay.'),
]
build('blocks-en', EN, [
    ('<title>Código dos Blocos</title>', '<title>Código dos Blocos EN</title>'),
    ('<h1>Código dos blocos</h1>', '<h1>Código dos blocos · EN</h1>'),
    ('LP do Calendário de Moda 2027. Clique em <b>Copiar código</b> no bloco e cole no RD Station. O arquivo vai inteiro, sem editar nada.',
     'LP Fashion Retail Calendar 2027 (inglês). Veja como ficou em <b>Ver como ficou</b> e clique em <b>Copiar código</b> para colar no RD Station. O arquivo vai inteiro, sem editar nada.'),
], 'page-en.html')
build('blocks', PT, [
    ('<title>Código dos Blocos</title>', '<title>Código dos Blocos</title>'),
    ('LP do Calendário de Moda 2027. Clique em <b>Copiar código</b> no bloco e cole no RD Station. O arquivo vai inteiro, sem editar nada.',
     'LP do Calendário de Moda 2027. Veja como ficou em <b>Ver como ficou</b> e clique em <b>Copiar código</b> para colar no RD Station. O arquivo vai inteiro, sem editar nada.'),
], 'page.html')
