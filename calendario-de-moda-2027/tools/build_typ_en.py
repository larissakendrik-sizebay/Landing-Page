import re
from pathlib import Path

R = Path('/home/user/lp-calendario')
OUT = R / 'typ-en' / 'blocks'
OUT.mkdir(parents=True, exist_ok=True)
B = 'https://d335luupugsy2.cloudfront.net/cms/files/933370/1795785235/'   # EN fan images (same as EN landing page block 4)


def rep(t, old, new, n=1):
    assert old in t, 'not found: ' + old[:80]
    return t.replace(old, new, n)


def sub(t, pat, new, flags=re.S):
    out, k = re.subn(pat, lambda m: new, t, count=1, flags=flags)
    assert k == 1, 'regex not found: ' + pat[:80]
    return out


# ---------- 01 faixa e 04 rodapé: iguais aos da LP EN ----------
(OUT / '01-faixa.html').write_text((R / 'blocks-en/01-faixa.html').read_text(encoding='utf-8'), encoding='utf-8')
(OUT / '04-rodape.html').write_text((R / 'blocks-en/06-rodape.html').read_text(encoding='utf-8'), encoding='utf-8')

# ---------- 02 hero ----------
h = (R / 'typ/blocks/02-hero-obrigada.html').read_text(encoding='utf-8')
en_hero = (R / 'blocks-en/02-hero.html').read_text(encoding='utf-8')

# logo EN (svg + selo) e o CSS do logo, copiados do hero EN da LP
art = re.search(r'<svg class="cm27-hero__logo-art".*?</svg>', en_hero, re.S).group(0)
tag = re.search(r'<span class="cm27-hero__tag" aria-hidden="true">.*?</svg>\s*</span>', en_hero, re.S).group(0)
h = sub(h, r'<svg class="cm27-hero__logo-art".*?</svg>', art)
h = sub(h, r'<span class="cm27-hero__tag" aria-hidden="true">.*?</svg>\s*</span>', tag)
en_css = re.search(r'  \.cm27-hero__logo \{.*?\.cm27-hero__tag svg \{[^}]*\}\n', en_hero, re.S).group(0)
h = sub(h, r'  \.cm27-hero__logo \{.*?\.cm27-hero__tag svg \{[^}]*\}\n', en_css)
h = rep(h, 'aria-label="Calendário de Moda 2027"', 'aria-label="Fashion Retail Calendar 2027"')

h = sub(h, r'<!-- =+\s*OBRIGADA · BLOCO 02.*?=+ -->', '''<!-- ============================================================
  THANK-YOU PAGE (EN) · BLOCO 02 · Hero (título, texto, botão de download do PDF e leque de páginas)
  Cole este arquivo inteiro em um componente "HTML" do RD Station.
  Autocontido (HTML + CSS + JS). Tudo escopado em .cm27-hero.
  >>> Antes de colar: troque COLE-AQUI-O-LINK-DO-PDF pelo link do PDF em inglês (aparece 1 vez, no botão).
============================================================ -->''')
h = sub(h, r'<h1 class="cm27-hero__title".*?</h1>',
        '<h1 class="cm27-hero__title" id="cm27-hero-title" data-cm27-words>Your calendar is now<br class="cm27-br"> available!</h1>')
h = sub(h, r'<p class="cm27-hero__lead cm27-rise" style="--i:3">.*?</p>',
        '<p class="cm27-hero__lead cm27-rise" style="--i:3">We also sent the material to the email you registered. If you can\'t find it, check your promotions and spam folders.</p>')
h = rep(h, '<span>Baixar agora</span>', '<span>Download now</span>')
# leque EN
for pt, en in (('tw0kh085e28', 'w4t3baucqsp'), ('trplsdqx9h', 'xdltv7m4i09'), ('xhj7f32ekrm', '18qtphfqj7i')):
    old = 'https://d335luupugsy2.cloudfront.net/cms/files/933366/1795703368/$' + pt
    assert old in h
    h = h.replace(old, B + '$' + en)
for a, b in (('Página do e-book Calendário de Moda 2027', '2027 Fashion Retail Calendar e-book page'),
             ('Página de janeiro com semanas de moda e feiras', 'January page with fashion weeks and trade shows'),
             ('Página de conclusão do e-book', 'Closing page of the e-book'),
             ('Capa do e-book Calendário de Moda 2027', '2027 Fashion Retail Calendar e-book cover')):
    h = rep(h, a, b)
(OUT / '02-hero-obrigada.html').write_text(h, encoding='utf-8')

# ---------- 03 outros materiais ----------
m = (R / 'typ/blocks/03-outros-materiais.html').read_text(encoding='utf-8')
m = sub(m, r'<!-- =+\s*OBRIGADA · BLOCO 03.*?=+ -->', '''<!-- ============================================================
  THANK-YOU PAGE (EN) · BLOCO 03 · Outros materiais ("We think you'll like these")
  Cole este arquivo inteiro em um componente "HTML" do RD Station.
  Autocontido (HTML + CSS + JS). Tudo escopado em .cm27-mat.
  >>> Antes de colar: troque as 2 imagens dos cards pelas URLs do RD:
      COLE_URL_CARD_CUSTO_INCERTEZA_EN  (arquivo: card-cost-of-size-uncertainty.webp)
      COLE_URL_CARD_ANATOMIA_EN         (arquivo: card-anatomy-high-converting-product-page.webp)
============================================================ -->''')
m = rep(m, 'Achamos que você também vai gostar</h2>', "We think you'll like these</h2>")
m = rep(m, 'O custo da incerteza de tamanho<br class="cm27-br"> no e-commerce de moda', 'The cost of size uncertainty<br class="cm27-br"> in fashion e-commerce')
m = rep(m, 'Baixe gratuitamente o guia e entenda o tamanho real desse problema e como resolver.', 'Download the free guide and understand the real size of this problem and how to solve it.')
m = rep(m, 'Anatomia da página de produto<br class="cm27-br"> que converte', 'Anatomy of a High-Converting<br class="cm27-br"> Product Page')
m = rep(m, 'Descubra a anatomia da página de produto de sucesso. Baixe o conteúdo gratuito e eleve seu e-commerce de moda.', 'Discover the anatomy of a successful product page. Download the free content and elevate your fashion e-commerce.')
m = rep(m, '<span>Baixar e-book</span>', '<span>Download e-book</span>', 2)
m = rep(m, 'https://d335luupugsy2.cloudfront.net/cms/files/933366/1795797871/$6m4vhsxflg7', 'COLE_URL_CARD_CUSTO_INCERTEZA_EN')
m = rep(m, 'https://d335luupugsy2.cloudfront.net/cms/files/933366/1795797871/$t1jzg2m3k4', 'COLE_URL_CARD_ANATOMIA_EN')
(OUT / '03-outros-materiais.html').write_text(m, encoding='utf-8')
print('ok')
