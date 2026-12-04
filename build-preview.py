#!/usr/bin/env python3
"""Monta preview.html juntando os blocos (CSS da seção + HTML) para visualizar com alternância desktop/mobile.
Uso: python3 build-preview.py   → gera preview.html
Para novos blocos, adicione uma entrada em BLOCOS."""
import html, pathlib
R = pathlib.Path(__file__).parent
FORM_ANTIGO = '<div style="flex:1;min-width:300px;background:#fff;border-radius:32px;border:1.5px solid #ECE8F8;box-shadow:0 8px 24px rgba(110,90,200,.10);min-height:717px;padding:24px;font:500 15px Outfit,sans-serif;color:#6F7782">Formulário nativo do RD (coluna direita)</div>'
F='<label>%s*</label><input placeholder="%s *">'
FORM = '<div style="flex:1;min-width:300px;display:flex;align-items:center;padding:16px"><div id="rd-box-mnhrcpmi" class="rd-box" style="width:100%"><form><div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px"><div><label>Nome*</label><input placeholder="Nome *"></div><div><label>Email*</label><input placeholder="Email *"></div><div><label>Telefone*</label><div class="iti"><div class="iti__flag-container"><div class="iti__selected-flag"><div class="iti__flag" style="width:20px;height:14px;background:linear-gradient(#009c3b 33%,#ffdf00 33% 66%,#009c3b 66%)"></div><div class="iti__arrow" style="border:4px solid transparent;border-top:5px solid #6F7782"></div></div></div><input type="tel" placeholder="+55 (47) 99729-6209"></div></div><div><label>Empresa*</label><input placeholder="Empresa *"></div><div><label>Website*</label><input placeholder="Website *"></div><div><label>Operação*</label><select><option>Selecione</option></select></div></div><div style="margin-top:14px"><label>Qual é o principal segmento de produtos da sua loja?</label><select><option>Selecione</option></select></div><p style="margin:16px 0"><input type="checkbox"> Eu concordo em receber comunicações.</p><p>A nossa empresa está comprometida a proteger e respeitar sua privacidade. Este site é protegido por reCAPTCHA e a <a href="#">Política de Privacidade</a>.</p><button type="button" style="margin-top:20px">Quero testar agora</button></form></div></div>'
BLOCOS = [
  # (título, id da seção, arquivo css (ou None), arquivo html, html extra ao lado)
  ("1 · Hero", "rd-section-mnhr3s8z", "rd-hero-nuvemshop-fundo.css", "rd-hero-nuvemshop.html", FORM),
  ("2 · Logos", "rd-section-logos", None, "rd-logos.html", None),
  ("3 · Plataforma", "rd-section-plat", None, "rd-plataforma.html", None),
  ("4 · Plataforma faixa", "rd-section-mx9cc20d", "rd-plataforma-faixa-fundo.css", "rd-plataforma-faixa.html", None),   # sem coluna extra: bloco em largura total
  ("5 · Ciência", "rd-section-ciencia", None, "rd-ciencia.html", None),
  ("6 · Dúvida", "rd-section-duvida", None, "rd-duvida.html", None),
  ("7 · Benefícios", "rd-section-benef", None, "rd-beneficios.html", None),
  ("8 · Vídeo", "rd-section-video", None, "rd-video.html", None),
  ("9 · CTA final", "rd-section-cta", None, "rd-cta-final.html", None),
  ("10 · Rodapé", "rd-section-rodape", None, "rd-rodape.html", None),
]
def pagina(b):
    _, sid, css, htm, extra = b
    c = (R/css).read_text() if css else ""
    h = (R/htm).read_text()
    if extra is None:
        return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{{margin:0;background:#fff}}{c}</style></head><body><section id="{sid}" style="padding:{"0" if c else "0 24px"}">{h}</section></body></html>'''
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{margin:0}}{c}</style></head><body>
<section id="{sid}" style="padding-left:24px;padding-right:24px"><div style="max-width:1320px;margin:0 auto;display:flex;flex-wrap:wrap;gap:40px;width:100%">
<div style="flex:1;min-width:300px">{h}</div>{extra}</div></section></body></html>'''
frames = "\n".join(f'''<section class="b"><h2>{html.escape(b[0])}</h2><div class="fr"><iframe srcdoc="{html.escape(pagina(b), quote=True)}" loading="lazy"></iframe></div></section>''' for b in BLOCOS)
out = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Preview — LP Sizebay × Nuvemshop</title>
<style>
body{{margin:0;background:#eef0f4;font-family:system-ui,sans-serif;color:#222}}
.bar{{position:sticky;top:0;z-index:5;display:flex;gap:8px;align-items:center;padding:10px 16px;background:#222;color:#fff;font-size:14px}}
.bar button{{border:0;border-radius:100px;padding:6px 14px;font:inherit;cursor:pointer;background:#444;color:#fff}}
.bar button.on{{background:#fff;color:#222}}
.b h2{{margin:18px 16px 8px;font-size:14px;font-weight:600;color:#555}}
.fr{{margin:0 auto 24px;width:var(--w,100%);max-width:100%;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.12);transition:width .3s}}
iframe{{display:block;width:100%;height:var(--h,960px);border:0}}
.b:nth-of-type(2) iframe{{height:140px !important}}
.b:nth-of-type(3) iframe{{height:var(--h3,780px) !important}}
.b:nth-of-type(4) iframe{{height:1200px !important}}
.b:nth-of-type(5) iframe{{height:1000px !important}}
.b:nth-of-type(6) iframe{{height:1200px !important}}
.b:nth-of-type(7) iframe{{height:620px !important}}
.b:nth-of-type(8) iframe{{height:1300px !important}}
.b:nth-of-type(9) iframe{{height:800px !important}}
.b:nth-of-type(10) iframe{{height:66px !important}}
</style></head><body>
<div class="bar"><b>Preview</b><button id="d" class="on">Desktop</button><button id="t">Tablet</button><button id="m">Mobile</button></div>
{frames}
<script>
var set=function(id,w,h){{document.getElementById(id).onclick=function(){{
 document.documentElement.style.setProperty('--w',w);document.documentElement.style.setProperty('--h',h);
 ['d','t','m'].forEach(function(x){{document.getElementById(x).classList.toggle('on',x==id)}})}}}};
set('d','100%','960px');set('t','768px','1300px');set('m','390px','1250px');
</script></body></html>'''
(R/"preview.html").write_text(out)
print("preview.html gerado", len(out)//1024, "KB")


# CSS ÚNICO: junta o CSS de todos os blocos num arquivo só (cada trecho já usa o ID da sua seção)
_partes = ["/* ===== CSS COMPLETO — LP Sizebay × Nuvemshop =====\n   Todos os CSS de fundo juntos. Cada trecho vale só para o ID da sua seção. */\n"]
for _t, _sid, _css, _htm, _ in BLOCOS:
    if _css:
        _partes.append("\n/* ################ " + _t + "  (#" + _sid + ") ################ */\n" + (R/_css).read_text())
(R/"rd-css-completo.css").write_text("".join(_partes))
print("gerado rd-css-completo.css")
