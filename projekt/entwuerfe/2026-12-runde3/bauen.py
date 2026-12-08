#!/usr/bin/env python3
"""Baut die fünf Startseiten der dritten Runde nach ausgabe/startseiten-3/ (Vorschau mit Umschalter).
   python3 projekt/entwuerfe/2026-12-runde3/bauen.py"""
import os, re, shutil, glob
HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HIER)))
WEB = os.path.join(REPO, 'website')
AUS = os.path.join(REPO, 'ausgabe', 'startseiten-3')
seiten = sorted(os.path.basename(p) for p in glob.glob(os.path.join(HIER, '[1-9]-*.html')))
namen = {'1-laufband.html': 'Laufband', '2-das-ganze-jahr.html': 'Das ganze Jahr', '3-sticker.html': 'Sticker',
         '4-ihr-haus.html': 'Ihr Haus', '5-auf-einen-blick.html': 'Auf einen Blick',
         '6-mischung.html': 'Mischung aus 1, 3 und 4'}
unter_html = open(os.path.join(HIER, 'unterbau.html'), encoding='utf-8').read()
unter_css = open(os.path.join(HIER, 'unterbau.css'), encoding='utf-8').read()
VS_CSS = ('.vs{position:sticky;top:0;z-index:100;display:flex;align-items:center;gap:6px 18px;flex-wrap:wrap;padding:7px max(5vw,20px);'
          'background:#E9EDF2;color:#17212C;font:14px/1.3 system-ui,sans-serif}.vs b{font-weight:700}.vs a{color:#0D2B4F}'
          '.vs span{margin-right:auto}.vs-hinweis{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:101;'
          'padding:12px 18px;border-radius:10px;background:#17212C;color:#fff;font:15px system-ui,sans-serif;opacity:0;transition:opacity .2s;pointer-events:none}'
          '.vs-hinweis.an{opacity:1}')
VS_JS = ('<script>document.addEventListener("click",function(e){var a=e.target.closest("a[href$=\'.html\'],a[href=\'./\']");'
         'if(!a||a.closest(".vs"))return;e.preventDefault();var h=document.querySelector(".vs-hinweis");'
         'h.classList.add("an");clearTimeout(h.t);h.t=setTimeout(function(){h.classList.remove("an")},2200)});</script>')

def vorschau(i, s):
    vor = seiten[i - 1] if i > 0 else None
    nach = seiten[i + 1] if i + 1 < len(seiten) else None
    links = ''.join([f'<a href="{vor}">Zurück</a>' if vor else '', f'<a href="{nach}">Weiter</a>' if nach else '', '<a href="index.html">Übersicht</a>'])
    return (f'<div class="vs"><span>Startseite {i + 1} von {len(seiten)}: <b>{namen.get(s, s)}</b></span>{links}</div>'
            '<div class="vs-hinweis" role="status">Im Entwurf gibt es nur die Startseite.</div>')

if os.path.isdir(AUS):
    shutil.rmtree(AUS)
os.makedirs(AUS)
alles = ''
for i, s in enumerate(seiten):
    t = open(os.path.join(HIER, s), encoding='utf-8').read()
    ohne = re.sub(r'<section class="u-ab" id="leistungen".*?</section>\s*', '', unter_html, count=1, flags=re.S)
    t = t.replace('/*@unterbau*/', unter_css + VS_CSS).replace('<!--@unterbau-->', unter_html + VS_JS)
    t = t.replace('<!--@unterbau:ohne-leistungen-->', ohne + VS_JS)
    t = t.replace('<!--@vorschau-->', vorschau(i, s))
    t = t.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
    open(os.path.join(AUS, s), 'w', encoding='utf-8').write(t)
    alles += t
shutil.copytree(os.path.join(HIER, 'schriften'), os.path.join(AUS, 'schriften'))
os.makedirs(os.path.join(AUS, 'fotos')); os.makedirs(os.path.join(AUS, 'logo'))
for p in glob.glob(os.path.join(WEB, 'assets', 'img', 'fotos', '*.webp')):
    stamm = os.path.basename(p)[:-5]
    if re.search(r'[\'"/]' + re.escape(stamm) + r'(\.webp)?[\'"]', alles):
        shutil.copy(p, os.path.join(AUS, 'fotos'))
for l in ('logo-quer.svg', 'logo-quer-weiss.svg'):
    shutil.copy(os.path.join(WEB, 'assets', 'img', l), os.path.join(AUS, 'logo'))
if os.path.exists(os.path.join(HIER, 'auswahl.html')):
    shutil.copy(os.path.join(HIER, 'auswahl.html'), os.path.join(AUS, 'index.html'))
if os.path.isdir(os.path.join(HIER, 'bilder')):
    shutil.copytree(os.path.join(HIER, 'bilder'), os.path.join(AUS, 'bilder'))
print('gebaut:', AUS, len(seiten), 'Seiten,', len(os.listdir(os.path.join(AUS, 'fotos'))), 'Fotos')
