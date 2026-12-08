#!/usr/bin/env python3
"""Gestaltungsentwürfe 12/2026 als vollständige Websites bauen.

Quellen (projekt/entwuerfe/2026-12/):
  basis.css                   gemeinsame Bausteine aller Seiten (Tabellen, Formular, Menü, Fuß ...)
  <entwurf>/variante.css      Schrift, Farben und eigene Bausteine; die Zeile /* @basis */ wird durch basis.css ersetzt
  <entwurf>/start.html        Kopf der Startseite (ersetzt <section class="hero" ...>...</section> in index.html)
  <entwurf>/schriften/        woff2-Dateien und Lizenzen

Aufruf:
  python3 werkzeuge/entwuerfe_bauen.py                         alle Entwürfe nach ausgabe/entwuerfe/<entwurf>/
  python3 werkzeuge/entwuerfe_bauen.py a-hausnummer             nur einen
  python3 werkzeuge/entwuerfe_bauen.py --uebernehmen b-ordner   NACH FREIGABE: Entwurf in website/ übernehmen

Inhalte, Preise, Titel und Strukturdaten kommen immer aus website/. Ein Entwurf ändert nur Gestaltung und
den Kopf der Startseite. Danach läuft werkzeuge/layout_anwenden.py über die Kopie (Umgebungsvariable GW_WEB).
"""
import glob, os, re, shutil, subprocess, sys

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(BASIS, 'website')
QUELLE = os.path.join(BASIS, 'projekt', 'entwuerfe', '2026-12')
ZIEL = os.path.join(BASIS, 'ausgabe', 'entwuerfe')
ENTWUERFE = sorted(d for d in os.listdir(QUELLE) if os.path.isfile(os.path.join(QUELLE, d, 'variante.css')))
HERO = re.compile(r'<section class="hero[^"]*"[^>]*>.*?</section>', re.S)


def css(entwurf):
    v = open(os.path.join(QUELLE, entwurf, 'variante.css'), encoding='utf-8').read()
    b = open(os.path.join(QUELLE, 'basis.css'), encoding='utf-8').read()
    if '/* @basis */' not in v:
        sys.exit(f'{entwurf}/variante.css: Zeile /* @basis */ fehlt')
    return v.replace('/* @basis */', b, 1)


def start(entwurf, index_html):
    hero = open(os.path.join(QUELLE, entwurf, 'start.html'), encoding='utf-8').read().strip()
    neu, n = HERO.subn(lambda m: hero, index_html, count=1)
    if n != 1:
        sys.exit('index.html: <section class="hero"> nicht gefunden')
    return neu


def schriften(entwurf, web):
    ordner = os.path.join(web, 'assets', 'fonts')
    for f in glob.glob(os.path.join(ordner, '*')):
        os.remove(f)
    for f in glob.glob(os.path.join(QUELLE, entwurf, 'schriften', '*')):
        shutil.copy(f, ordner)


def layout(web):
    r = subprocess.run([sys.executable, os.path.join(BASIS, 'werkzeuge', 'layout_anwenden.py')],
                       env=dict(os.environ, GW_WEB=web), capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout.strip().splitlines()[-1]


def bauen(entwurf):
    web = os.path.join(ZIEL, entwurf)
    shutil.rmtree(web, ignore_errors=True)
    shutil.copytree(WEB, web, ignore=shutil.ignore_patterns('.htaccess'))
    schriften(entwurf, web)
    open(os.path.join(web, 'assets', 'css', 'style.css'), 'w', encoding='utf-8').write(css(entwurf))
    p = os.path.join(web, 'index.html')
    neu = start(entwurf, open(p, encoding='utf-8').read())
    open(p, 'w', encoding='utf-8').write(neu)
    print(f'{entwurf}: {layout(web)}')


def uebernehmen(entwurf):
    """Nach Freigabe des Inhabers: gewählten Entwurf in website/ schreiben."""
    schriften(entwurf, WEB)
    open(os.path.join(WEB, 'assets', 'css', 'style.css'), 'w', encoding='utf-8').write(css(entwurf))
    p = os.path.join(WEB, 'index.html')
    neu = start(entwurf, open(p, encoding='utf-8').read())
    open(p, 'w', encoding='utf-8').write(neu)
    print(f'{entwurf} übernommen: {layout(WEB)}')


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--uebernehmen']:
        if len(args) != 2 or args[1] not in ENTWUERFE:
            sys.exit('Aufruf: --uebernehmen ' + '|'.join(ENTWUERFE))
        uebernehmen(args[1])
    else:
        for e in (args or ENTWUERFE):
            if e not in ENTWUERFE:
                sys.exit(f'Unbekannter Entwurf {e}. Vorhanden: {", ".join(ENTWUERFE)}')
            bauen(e)
