"""Baut das Benutzerhandbuch (PDF + Webseite) aus handbuch-quelle/<sprache>.html.

Aufruf im Repo-Wurzelordner:  python3 handbuch-quelle/build.py de [fr it en]
Braucht: Python 3 mit pypdf und Pillow, Node mit Playwright (Chromium), Schrift Inter.
Bilder: Ausschnitte aus media/screenshot-N-gross.jpg (Handy-Bereich).
Ausgabe: PDF in media/, Webseite handbuch.html (de) bzw. <sprache>/handbuch.html.
"""
import os, re, subprocess, sys, tempfile
from PIL import Image
from pypdf import PdfReader, PdfWriter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'handbuch-quelle')

T = {
    'de': dict(kicker='BENUTZERHANDBUCH', sub='Dein digitaler Hangar für RC-Flugzeuge, Helikopter, Segler und Multicopter',
               meta='App-Version {v} · Ausgabe {d}', toc='Inhalt', page='Seite', label='RC-Hangar · Benutzerhandbuch',
               pdf='RC-Hangar-Benutzerhandbuch.pdf', title='Benutzerhandbuch', html_title='Benutzerhandbuch – RC-Hangar',
               desc='Benutzerhandbuch der App RC-Hangar: alle Funktionen Schritt für Schritt erklärt, auch als PDF.',
               stand='Für RC-Hangar Version {v} · Stand {d}', dl='⬇ Handbuch als PDF herunterladen', top='↑ Nach oben',
               pdf_title='RC-Hangar Benutzerhandbuch', date='Dezember 2026', lang='de-CH'),
    'fr': dict(kicker="MODE D'EMPLOI", sub='Ton hangar numérique pour avions, hélicoptères, planeurs et multicoptères RC',
               meta="Version de l'app {v} · Édition {d}", toc='Sommaire', page='Page', label="RC-Hangar · Mode d'emploi",
               pdf='RC-Hangar-Handbuch-fr.pdf', title="Mode d'emploi", html_title="Mode d'emploi – RC-Hangar",
               desc="Mode d'emploi de l'app RC-Hangar : toutes les fonctions expliquées pas à pas, aussi en PDF.",
               stand='Pour RC-Hangar version {v} · État {d}', dl="⬇ Télécharger le mode d'emploi en PDF", top='↑ Haut de page',
               pdf_title="RC-Hangar Mode d'emploi", date='décembre 2026', lang='fr-CH'),
    'it': dict(kicker="MANUALE D'USO", sub='Il tuo hangar digitale per aerei, elicotteri, alianti e multicotteri RC',
               meta="Versione dell'app {v} · Edizione {d}", toc='Indice', page='Pagina', label="RC-Hangar · Manuale d'uso",
               pdf='RC-Hangar-Handbuch-it.pdf', title="Manuale d'uso", html_title="Manuale d'uso – RC-Hangar",
               desc="Manuale d'uso dell'app RC-Hangar: tutte le funzioni spiegate passo dopo passo, anche in PDF.",
               stand='Per RC-Hangar versione {v} · Aggiornato a {d}', dl='⬇ Scarica il manuale in PDF', top="↑ Torna all'inizio",
               pdf_title="RC-Hangar Manuale d'uso", date='dicembre 2026', lang='it-CH'),
    'en': dict(kicker='USER GUIDE', sub='Your digital hangar for RC airplanes, helicopters, gliders and multicopters',
               meta='App version {v} · Edition {d}', toc='Contents', page='Page', label='RC-Hangar · User guide',
               pdf='RC-Hangar-Handbuch-en.pdf', title='User guide', html_title='User guide – RC-Hangar',
               desc='User guide for the RC-Hangar app: every feature explained step by step, also as a PDF.',
               stand='For RC-Hangar version {v} · Updated {d}', dl='⬇ Download the user guide as PDF', top='↑ Back to top',
               pdf_title='RC-Hangar User guide', date='December 2026', lang='en'),
}
VERSION = '1.9'
COMPANY = 'Modellflug Kompetenzcenter Schweiz GmbH · rc-hangar.ch'


# Bilder je Sprache aus handbuch-quelle/bilder/<lang>/ (reine App-Bildschirme 720 px breit)
# sN: (Datei, Ausschnitt oben/unten als Anteil der Höhe)
SHOTS = {
    1: ('01_hangar', 0, 1), 2: ('03_logbuch', 0, .68), 3: ('02_komponenten', 0, 1),
    4: ('03_logbuch', .3, 1), 5: ('04_ki_scan', 0, 1), 6: ('06_pilot', 0, 1),
    7: ('09_qr', 0, 1), 8: ('07_inserat', 0, 1), 9: ('05_todo', 0, 1), 10: ('08_cloud', 0, 1),
}


def crops(tmp, lang):
    d = os.path.join(tmp, lang, 'img'); os.makedirs(d, exist_ok=True)
    web = os.path.join(ROOT, 'media', 'handbuch', lang); os.makedirs(web, exist_ok=True)
    for i, (name, top, bot) in SHOTS.items():
        im = Image.open(os.path.join(SRC, 'bilder', lang, name + '.jpg')).convert('RGB')
        c = im.crop((0, round(im.height * top), im.width, round(im.height * bot)))
        c.save(os.path.join(d, f's{i}.jpg'), quality=88)
        w = c.copy(); w.thumbnail((420, 1000)); w.save(os.path.join(web, f's{i}.jpg'), quality=82)
    with open(os.path.join(ROOT, 'logo.svg'), 'rb') as f, open(os.path.join(d, 'logo.svg'), 'wb') as g:
        g.write(f.read())


REF_WORD = {'de': 'Kapitel', 'fr': 'chapitre', 'it': 'capitolo', 'en': 'chapter'}


def number_refs(lang, content):
    """Querverweise <a href="#id">Kapitel</a> mit der Kapitelnummer versehen."""
    num = {c: n for c, n, _ in chapters(content)}
    w = REF_WORD[lang]
    return re.sub(r'<a href="#([a-z]+)">' + w + r'( \d+)?</a>', lambda m: f'<a href="#{m.group(1)}">{w} {num[m.group(1)]}</a>', content)


def chapters(content):
    return re.findall(r'<section class="chapter" id="([^"]+)">\s*<h2><span class="num">(\d+)</span>([^<]+)', content)


def render(tmp, html, pdf, t, footer=True):
    path = os.path.join(tmp, '_page.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run(['node', os.path.join(SRC, 'render.js'), path, pdf, '1' if footer else '0', t['label'], t['page']],
                   check=True, cwd=tmp)


def build_pdf(lang, content, tmp):
    t = T[lang]
    css = open(os.path.join(SRC, 'print.css'), encoding='utf-8').read()
    chs = chapters(content)

    def body(pages):
        rows = ''.join(f'<a class="toc-row" href="#{c}"><span class="tn">{n}</span><span class="tt">{x.strip()}</span>'
                       f'<span class="dots"></span><span class="tp">{pages.get(c, "")}</span></a>' for c, n, x in chs)
        return (f'<!DOCTYPE html><html lang="{t["lang"]}"><head><meta charset="utf-8"><style>{css}</style></head><body>'
                f'<section class="toc"><h1>{t["toc"]}</h1>{rows}</section><main>{content}</main></body></html>')

    cover = (f'<!DOCTYPE html><html lang="{t["lang"]}"><head><meta charset="utf-8"><style>{css}</style></head><body class="coverbody">'
             f'<div class="cover"><div class="stripe"></div><div class="cv-inner"><img class="cv-logo" src="img/logo.svg">'
             f'<div class="cv-kicker">{t["kicker"]}</div><div class="cv-title">RC-<span>HANGAR</span></div>'
             f'<div class="cv-sub">{t["sub"]}</div><div class="cv-shots"><img src="img/s1.jpg"><img src="img/s2.jpg"><img src="img/s4.jpg"></div>'
             f'<div class="cv-meta">{t["meta"].format(v=VERSION, d=t["date"])}</div></div>'
             f'<div class="cv-foot">{COMPANY}</div><div class="stripe bottom"></div></div></body></html>')

    b1 = os.path.join(tmp, 'b1.pdf'); b2 = os.path.join(tmp, 'b2.pdf'); cv = os.path.join(tmp, 'cv.pdf')
    render(tmp, body({}), b1, t)
    r = PdfReader(b1)
    pages = {k.lstrip('/'): r.get_destination_page_number(d) + 1 for k, d in r.named_destinations.items()}
    render(tmp, body(pages), b2, t)
    render(tmp, cover, cv, t, footer=False)
    w = PdfWriter(); w.append(cv); w.append(b2)
    w.add_metadata({'/Title': t['pdf_title'], '/Author': 'Modellflug Kompetenzcenter Schweiz GmbH'})
    out = os.path.join(ROOT, 'media', t['pdf'])
    w.write(out)
    print(lang, 'PDF', out, len(PdfReader(out).pages), 'Seiten')


def build_web(lang, content):
    t = T[lang]
    target = os.path.join(ROOT, 'handbuch.html' if lang == 'de' else f'{lang}/handbuch.html')
    os.makedirs(os.path.dirname(target), exist_ok=True)
    # Kopf und Fuss von einer bestehenden Seite übernehmen (tools/build.py setzt sie ohnehin neu)
    for cand in [target, os.path.join(ROOT, f'{lang}/index.html'), os.path.join(ROOT, 'handbuch.html')]:
        if os.path.exists(cand):
            ref = open(cand, encoding='utf-8').read(); break
    header = ref[ref.index('<header'):ref.index('</header>') + 9]
    footer = ref[ref.index('<footer'):ref.index('</footer>') + 9]
    web = content.replace('src="img/', f'loading="lazy" src="/media/handbuch/{lang}/')
    toc = ''.join(f'<li><a href="#{c}">{x.strip()}</a></li>' for c, n, x in chapters(content))
    html = f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["html_title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
{header}
<main class="doc hb">

<h1>{t["title"]}</h1>
<p class="stand">{t["stand"].format(v=VERSION, d=t["date"])}</p>
<p><a class="dl" href="/media/{t["pdf"]}" download>{t["dl"]}</a></p>
<div class="hbtoc" role="navigation" aria-label="{t["toc"]}"><h2>{t["toc"]}</h2><ol>{toc}</ol></div>
{web}
<p class="totop"><a href="#">{t["top"]}</a></p>
</main>
{footer}
</body>
</html>
'''
    open(target, 'w', encoding='utf-8').write(html)
    print(lang, 'Web', target)


if __name__ == '__main__':
    langs = sys.argv[1:] or ['de']
    with tempfile.TemporaryDirectory() as tmp:
        for lang in langs:
            crops(tmp, lang)
            content = number_refs(lang, open(os.path.join(SRC, f'{lang}.html'), encoding='utf-8').read())
            build_pdf(lang, content, os.path.join(tmp, lang))
            build_web(lang, content)
