"""Gera o site (PT na raiz, EN em /en) a partir de conteudo.py.  Uso: python _src/build.py"""
import json, sys
from html import escape as e
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from conteudo import *
RAIZ = Path(__file__).resolve().parent.parent
LOGO = '<svg viewBox="14 14 370 304" fill="currentColor" aria-hidden="true"><path d="M14 208 175 133V272H144V181L45 228V287H124V318H14ZM222 91 384 14V318H222V287H353V64L222 125Z"/></svg>'
PLAY = '<svg viewBox="0 0 14 14" fill="currentColor" aria-hidden="true"><path d="M2 0.8 13 7 2 13.2Z"/></svg>'
ENDPOINT = 'https://script.google.com/macros/s/AKfycbwY84tOK2rgetIdIO7-0cFJwUhVhdISmrsFco2mwRbavrvBprAmmrmp5QxoyOQaoSoz/exec'
# Só para a cópia no GitHub Pages, que não sabe o país: usa o fuso horário. Na Vercel quem decide é o vercel.json.
FUSO = r"""<script>if(/github\.io$/.test(location.hostname)&&!/lang=/.test(document.cookie)&&!/bot|crawl|spider/i.test(navigator.userAgent)){var z=Intl.DateTimeFormat().resolvedOptions().timeZone||'';if(z&&!/Lisbon|Madeira|Azores|Sao_Paulo|Bahia|Fortaleza|Recife|Maceio|Araguaina|Belem|Santarem|Manaus|Cuiaba|Campo_Grande|Porto_Velho|Boa_Vista|Rio_Branco|Eirunepe|Noronha/.test(z))location.replace('%s'+location.hash)}</script>"""

def rac(f): return round(f["r"][0]/f["r"][1], 4)
def dims(f):
    a, b = f["r"]; return (1600, round(1600*b/a)) if a >= b else (1000, round(1000*b/a))

def pagina(l, caminho, p, titulo, desc, corpo, classe="", img="hero", extra=""):
    """caminho = endereço sem idioma ('' ou 'projetos/x.html'); p = prefixo até à raiz do site"""
    u = UI[l]; i = 0 if l == "pt" else 1
    pt, en = f"{SITE}/{caminho}", f"{SITE}/en/{caminho}"
    home = "" if not caminho else "../index.html"
    outro = (f"{p}en/{caminho or 'index.html'}" if l == "pt" else f"{p}{caminho or 'index.html'}")
    nav = "".join(f'<a href="{home}#{a}">{t}</a>' for a, t in u["nav"])
    fuso = FUSO % outro if l == "pt" else ""
    html = f'''<!DOCTYPE html>
<html lang="{u['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{fuso}
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{pt if l=='pt' else en}">
<link rel="alternate" hreflang="pt" href="{pt}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="x-default" href="{en}">
<meta property="og:type" content="website">
<meta property="og:url" content="{pt if l=='pt' else en}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/partilha.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#101512">
<link rel="icon" type="image/png" sizes="32x32" href="{p}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{p}assets/favicon-180.png">
<link rel="preload" as="font" type="font/woff2" href="{p}assets/fonts/host-grotesk.woff2" crossorigin>
{extra}<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body class="{classe}">
<a class="skip" href="#main">{u['skip']}</a>
<header class="top{'' if classe=='' else ' solido'}">
  <div class="w">
    <a class="marca" href="{home or '#main'}" aria-label="WillScope">{LOGO}<span>WillScope</span></a>
    <nav id="nav" aria-label="{u['menu']}">{nav}<a class="so-menu" href="{home}#formulario">{u['cta']}</a></nav>
    <a class="idioma" href="{outro}" data-lang="{'en' if l=='pt' else 'pt'}" hreflang="{'en' if l=='pt' else 'pt'}" aria-label="{u['outro_label']}">{u['outro_lang']}</a>
    <a class="bt" href="{home}#formulario">{u['cta']}</a>
    <button class="abre" type="button" aria-expanded="false" aria-controls="nav" data-fechar="{u['fechar']}">{u['menu']}</button>
  </div>
</header>
<main id="main">
{corpo}
</main>
<footer class="pe">
  <div class="w">
    <div class="cima">
      <div><span class="marca">{LOGO}WillScope</span><p>{u['foot']}<br>{u['slogan']}</p></div>
      <div class="listas">
        <ul>{"".join(f'<li><a href="{home}#{a}">{t}</a></li>' for a, t in u["nav"]+[("formulario",u["cta"])])}</ul>
        <ul><li><a href="https://instagram.com/willscope" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.linkedin.com/company/willscope" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="https://www.youtube.com/@willscope" target="_blank" rel="noopener">YouTube</a></li></ul>
        <ul><li><a href="https://wa.me/351924695405" target="_blank" rel="noopener">+351 924 695 405</a></li><li><a href="mailto:willscopelabs@gmail.com">willscopelabs@gmail.com</a></li></ul>
      </div>
    </div>
    <div class="baixo"><span>{u['direitos']}</span><a href="#main">{u['topo']}</a></div>
  </div>
</footer>
<script src="{p}assets/site.js" defer></script>
</body>
</html>
'''
    destino = RAIZ / ("" if l == "pt" else "en") / (caminho or "index.html")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8", newline="\n")

def logo(f, p):
    if not f.get("logo"): return ""
    m, larg, y = f["logo"]
    return f'<span class="logo" style="--l:{larg}%;--y:{y}%"><img src="{p}assets/brands/{m}.png" alt="" loading="lazy" decoding="async"></span>'

def cartao(f, l, p):
    i = 0 if l == "pt" else 1; w, h = dims(f); r = rac(f)
    return f'''<a class="filme{' alto' if r<1 else ''}" style="--r:{r}" href="projetos/{f['id']}.html">
  <span class="quadro" data-loop="{p}assets/video/{f['id']}-loop.mp4"><img src="{p}assets/posters/{f['id']}.webp?v=2" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">{logo(f, p)}</span>
  <span class="leg"><b>{f['nome']}</b><span class="t">{f['dur']}</span><span>{f['facto'][i]}</span></span>
</a>'''

def player(pid, r, p, u, nome, eager=False, marca=""):
    v = f"{p}assets/video/{pid}"
    return f'''<div class="player" style="--r:{r}" data-hd="{v}-1080.mp4" data-sd="{v}-720.mp4">
  <video playsinline preload="none"></video>
  <img src="{p}assets/posters/{pid}.webp?v=2" alt="" {'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'}>{marca}
  <button class="tocar" type="button" aria-label="{u['play']}: {e(nome)}"><span>{PLAY}{u['play']}</span></button>
</div>'''

def home(l):
    u = UI[l]; i = 0 if l == "pt" else 1; p = "" if l == "pt" else "../"; f = u["f"]
    linhas = "".join(f'<div class="linha">{"".join(cartao(x,l,p) for x in FILMES if x["linha"]==n)}</div>' for n in sorted({x["linha"] for x in FILMES}))
    fotos = "".join(f'<img src="{p}assets/proc/{x[0]}.webp" alt="" loading="lazy" decoding="async"{" class=on" if k==0 else ""}>' for k, x in enumerate(PROCESSO))
    fases = "".join(f'<li class="fase"><img src="{p}assets/proc/{x[0]}.webp" alt="" loading="lazy" decoding="async"><h3>{x[1+2*i]}</h3><p>{x[2+2*i]}</p></li>' for x in PROCESSO)
    faq = "".join(f'<div class="grupo"><h3>{g[i]}</h3>{"".join(f"<details><summary>{q[2*i]}</summary><p>{q[2*i+1]}</p></details>" for q in g[2])}</div>' for g in FAQ)
    op = lambda xs: "".join(f'<option value="{a}">{b}</option>' for a, b in xs)
    campo = lambda n, t, tipo, ac, req=True: f'<div><label for="{n}">{t}</label><input type="{tipo}" id="{n}" name="{n}" autocomplete="{ac}"{" required" if req else ""}></div>'
    corpo = f'''<section class="hero" id="hero">
  <div class="tela"><picture><source media="(max-width:760px)" srcset="{p}assets/posters/hero-m.webp"><img src="{p}assets/posters/hero.webp" width="1920" height="1080" alt="" fetchpriority="high"></picture>
    <video muted loop playsinline preload="none" data-hd="{p}assets/video/hero-1080.mp4" data-sd="{p}assets/video/hero-720.mp4" aria-hidden="true"></video></div>
  <div class="w"><div><h1>{u['h1']}</h1><p>{u['sub']}</p></div>
    <div class="acoes"><a class="bt" href="#formulario">{u['cta']}</a><button class="bt bt-claro" type="button" data-reel>{PLAY}{u['reel']}</button></div></div>
</section>
<section class="marcas" id="trust"><div class="w"><p>{u['clientes']}</p><ul>{"".join(f'<li><img src="{p}assets/brands/{a}.png" alt="{b}" loading="lazy"></li>' for a, b in MARCAS)}</ul></div></section>
<section class="sec" id="portfolio"><div class="w"><h2>{u['h_work']}</h2><div class="filmes">{linhas}</div></div></section>
<section class="sec proc" id="processo"><div class="w"><div><div class="cab"><h2>{u['h_proc']}</h2><p>{u['p_proc']}</p></div><ol class="fases">{fases}</ol></div><div><div class="fotos" aria-hidden="true">{fotos}</div></div></div></section>
<section class="sec faq" id="faq"><div class="w"><h2>{u['h_faq']}</h2><div>{faq}</div></div></section>
<section class="sec pedido" id="formulario"><div class="w">
  <div class="intro"><h2>{u['h_form']}</h2><p>{u['p_form']}</p><div class="vias">{"".join(f'<a href="{a}"{"" if a.startswith("mailto") else " target=_blank rel=noopener"}><span>{b}</span><span>{c}</span></a>' for a, b, c in u['alt'])}</div></div>
  <form id="briefingForm" data-endpoint="{ENDPOINT}" data-msgs="{e(json.dumps(u['msgs'],ensure_ascii=False))}" data-enviando="{f['enviando']}">
    <input class="oculto" type="text" name="website" autocomplete="off" tabindex="-1" aria-hidden="true">
    {campo("nome",f["nome"],"text","name")}{campo("email",f["email"],"email","email")}{campo("telefone",f["telefone"],"tel","tel")}{campo("empresa",f["empresa"],"text","organization",False)}
    <div><label for="tipoProjeto">{f['tipo']}</label><select id="tipoProjeto" name="tipoProjeto" required><option value="">{f['sel']}</option>{op(u['tipos'])}</select></div>
    <div><label for="orcamento">{f['orc']}</label><select id="orcamento" name="orcamento" required><option value="">{f['sel']}</option>{op(u['orcs'])}</select></div>
    <div class="todo" id="dataEventoField" hidden><label for="dataEvento">{f['data']}</label><input type="date" id="dataEvento" name="dataEvento"></div>
    <div class="todo"><label for="mensagem">{f['msg']}</label><textarea id="mensagem" name="mensagem" placeholder="{f['ph']}"></textarea></div>
    <div class="todo"><button class="bt" type="submit">{f['enviar']}</button></div>
    <p class="todo msg" id="formMsg" role="status"></p>
  </form></div></section>
<dialog id="reel" data-hd="{p}assets/video/showreel-1080.mp4" data-sd="{p}assets/video/showreel-720.mp4" aria-label="{u['reel']}"><button class="bt bt-claro" type="button">{u['fechar']}</button><video controls playsinline preload="none"></video></dialog>'''
    pagina(l, "", p, u["title"], u["desc"], corpo)

def filme(l, k):
    u = UI[l]; i = 0 if l == "pt" else 1; p = "../" if l == "pt" else "../../"
    f = FILMES[k]; nx = FILMES[(k+1) % len(FILMES)]; r = rac(f)
    cli = f["nome"].replace(" Proteína","").replace(" É Natural","")
    vals = (cli, u["ano"], f["tipo"][i], f["serv"][i], f["rod"][i], f["dur"])
    dl = "<dl>" + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in zip(u["dl"], vals)) + "</dl>"
    nota = f'<p class="nota">{f["nota"][i]}</p>' if f.get("nota") else ""
    txt = f'<div class="texto"><div><h2>{u["sobre"]}</h2>{"".join(f"<p>{x}</p>" for x in f["sobre"][i])}<h2>{u["processo"]}</h2><p>{f["proc"][i]}</p>{nota}</div>{dl}</div>'
    palco = f'<div class="palco" style="--r:{r}">{player(f["id"], r, p, u, f["nome"], True, logo(f, p))}</div>'
    meio = f'<div class="em-pe" style="--r:{r}">{palco}{txt}</div>' if r < 1 else palco + txt
    mais = ""
    if f.get("mais"):
        mais = f'<section class="extras w"><h2>{u["mais"]}</h2><div class="grelha">' + "".join(
            f'<div>{player(a, r, p, u, b[i])}<div class="leg"><b>{b[i]}</b><span class="t">{d}</span></div></div>' for a, b, d in f["mais"]) + "</div></section>"
    corpo = f'''<article><div class="ficha w"><a class="volta" href="../index.html#portfolio">{u['voltar']}</a><h1>{f['nome']}</h1><p class="facto">{f['facto'][i]}</p>
{meio}</div>{mais}</article>
<div class="fecho w"><h2>{u['cta2']}</h2><a class="bt" href="../index.html#formulario">{u['cta']}</a></div>
<a class="prox" href="{nx['id']}.html"><img src="{p}assets/posters/{nx['id']}.webp?v=2" alt="" loading="lazy" decoding="async"><div class="w"><p>{u['prox']}</p><b>{nx['nome']}</b></div></a>'''
    pagina(l, f"projetos/{f['id']}.html", p, f"{f['nome']} | WillScope", f"{f['facto'][i]}. {f['sobre'][i][0]}"[:155].rsplit(" ",1)[0], corpo, "sala")

for l in UI:
    home(l)
    for k in range(len(FILMES)): filme(l, k)
print("ok:", 2*(1+len(FILMES)), "páginas")
