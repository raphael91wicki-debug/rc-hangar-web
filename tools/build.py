#!/usr/bin/env python3
"""Baut die Seiten von rc-hangar.ch in allen Sprachen.

Deutsch liegt im Wurzelordner, die Übersetzungen in /fr/, /it/, /en/.
Texte: tools/lang/<sprache>.py. Aufruf im Repo-Ordner: python3 tools/build.py

handbuch.html wird nicht erzeugt (pflegt der Handbuch-Thread), aber Kopf- und
Fusszeile jeder vorhandenen <sprache>/handbuch.html werden hier ersetzt.
"""
import importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = os.environ.get("LANGS", "de fr it en").split()
PAGES = ["index.html", "handbuch.html", "datenschutz.html", "konto-loeschen.html", "impressum.html"]

COMMON = dict(
    BETREIBER="Modellflug Kompetenzcenter Schweiz GmbH",
    ADRESSE="Wysshüslistrasse 11<br>6207 Nottwil",
    EMAIL='<a href="mailto:info@rc-hangar.ch">info@rc-hangar.ch</a>',
    UID="CHE-170.765.864",
)

def load(lang):
    spec = importlib.util.spec_from_file_location(lang, os.path.join(ROOT, "tools", "lang", lang + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def prefix(lang): return "/" if lang == "de" else f"/{lang}/"
def url(lang, fn):
    # Noch nicht übersetztes Handbuch: auf das deutsche verweisen
    if fn == "handbuch.html" and lang != "de" and not os.path.exists(os.path.join(ROOT, lang, fn)):
        return "/handbuch.html"
    return prefix(lang) + ("" if fn == "index.html" else fn)

def switch_url(lang, fn):
    if fn == "handbuch.html" and lang != "de" and not os.path.exists(os.path.join(ROOT, lang, fn)):
        return prefix(lang)
    return url(lang, fn or "index.html")
def outdir(lang): return ROOT if lang == "de" else os.path.join(ROOT, lang)

def pdf_link(lang):
    p = f"media/RC-Hangar-Handbuch-{lang}.pdf"
    if lang != "de" and os.path.exists(os.path.join(ROOT, p)): return "/" + p
    return "/media/RC-Hangar-Benutzerhandbuch.pdf"

def header(L, lang, fn):
    nav = "".join(f'<a href="{url(lang, p)}"{" aria-current=\"page\"" if p == fn else ""}>{L.NAV[p]}</a>' for p in PAGES)
    sw = "".join(
        f'<a href="{switch_url(l, fn)}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>'
        for l in LANGS)
    return (f'<header><div class="bar"><a class="brand" href="{prefix(lang)}"><img src="/logo.svg" alt="">RC-Hangar</a>'
            f'<nav>{nav}</nav><div class="lang" aria-label="{L.UI["sprache"]}">{sw}</div></div></header>')

def footer(L, lang):
    links = "".join(f'<a href="{url(lang, p)}">{L.NAV[p]}</a>' for p in ["datenschutz.html", "konto-loeschen.html", "impressum.html"])
    return f'<footer><div class="bar"><span>© 2026 {COMMON["BETREIBER"]}</span><span>{links}</span></div></footer>'

def head(lang, fn, title, desc):
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="https://rc-hangar.ch{url(l, fn)}">\n' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="https://rc-hangar.ch{url("de", fn)}">\n'
    return f'''<!DOCTYPE html>
<html lang="{"de-CH" if lang == "de" else lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{alts}<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="stylesheet" href="/style.css">
</head>
'''

LIGHTBOX = '''<dialog id="lb"><img alt=""><button type="button" aria-label="×">×</button></dialog>
<script>
(()=>{const d=document.getElementById('lb'),im=d.querySelector('img');
document.querySelectorAll('.shot').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();im.src=a.href;im.alt=a.querySelector('img').alt;d.showModal();}));
d.addEventListener('click',()=>d.close());})();
</script>
'''

def index_body(L, lang):
    cards = "\n".join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in L.CARDS)
    shots = "\n".join(
        f'<a class="shot" href="/media/screenshots/{lang}/screenshot-{i}-gross.jpg"><img src="/media/screenshots/{lang}/screenshot-{i}.jpg" width="540" height="960" loading="lazy" alt="{L.UI["screenshot"]}: {c}"></a>'
        for i, c in enumerate(L.SHOTS, 1))
    U = L.UI
    return f'''
<section class="hero">
<img src="/logo.svg" alt="RC-Hangar Logo">
<h1>RC-<span>Hangar</span></h1>
<p>{U["hero"]}</p>
<a class="badge" href="https://play.google.com/store/apps/details?id=ch.rchangar.app&amp;hl={lang}" style="text-decoration:none">{U["badge"]}</a>
<a class="badge ios" href="https://apps.apple.com/ch/app/id6851745531" style="text-decoration:none">{U["badge_ios"]}</a>
<p style="margin-top:16px;font-size:16px"><a href="{url(lang, "handbuch.html")}">{U["zum_handbuch"]}</a> · <a href="{pdf_link(lang)}">{U["pdf"]}</a></p>
</section>
<div class="grid">
{cards}
</div>
<section class="sec">
<h2>{U["video"]}</h2>
<video class="promo" controls muted playsinline preload="none" poster="/media/video-poster.jpg" width="1920" height="1080">
<source src="/media/rc-hangar-promo.mp4" type="video/mp4">
</video>
</section>
<section class="sec">
<h2>{U["einblicke"]}</h2>
{U.get("nur_de", "")}
<div class="shots">
{shots}
</div>
</section>
{LIGHTBOX}'''

def write(path, html):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(html)

def main():
    for lang in LANGS:
        L = load(lang)
        ctx = dict(COMMON, STAND=L.STAND, **{k: url(lang, v) for k, v in dict(L_DATENSCHUTZ="datenschutz.html", L_KONTO="konto-loeschen.html").items()})
        for fn in PAGES:
            if fn == "handbuch.html":
                p = os.path.join(outdir(lang), fn)
                if os.path.exists(p):
                    s = open(p, encoding="utf-8").read()
                    s = re.sub(r"<header>.*?</header>", lambda m: header(L, lang, fn), s, count=1, flags=re.S)
                    s = re.sub(r"<footer>.*?</footer>", lambda m: footer(L, lang), s, count=1, flags=re.S)
                    write(p, s)
                continue
            title, desc = L.META[fn]
            body = index_body(L, lang) if fn == "index.html" else L.BODY[fn].format(**ctx)
            cls = "" if fn == "index.html" else "doc"
            html = head(lang, fn, title, desc) + "<body>\n" + header(L, lang, fn) + f'\n<main class="{cls}">\n{body}\n</main>\n' + footer(L, lang) + "\n</body>\n</html>\n"
            write(os.path.join(outdir(lang), fn), html)
    # 404 (GitHub Pages nutzt nur die im Wurzelordner)
    L = load("de")
    body = '<h1>404</h1>\n' + "\n".join(
        f'<p lang="{l}">{load(l).UI["404"]} <a href="{prefix(l)}">{load(l).NAV["index.html"]}</a></p>' for l in LANGS)
    write(os.path.join(ROOT, "404.html"), head("de", "index.html", "404 – RC-Hangar", "") + "<body>\n" + header(L, "de", "") +
          f'\n<main class="doc">\n{body}\n</main>\n' + footer(L, "de") + "\n</body>\n</html>\n")

if __name__ == "__main__":
    main()
