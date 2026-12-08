#!/usr/bin/env python3
"""Gebäudewerke: gemeinsames Layout auf alle Seiten anwenden.

Aufruf (beliebig oft wiederholbar):   python3 werkzeuge/layout_anwenden.py
Nur prüfen, nichts schreiben:          python3 werkzeuge/layout_anwenden.py --pruefen

Was das Skript macht (seitenspezifische Inhalte bleiben unangetastet):
  1. <head>: ersetzt Icons, Font-Preload, CSS und Skript-Einbindung durch den Block
     <!-- layout:kopf-start --> … <!-- layout:kopf-ende -->. Titel, Meta-Tags,
     Canonical, Artikel-Metas und JSON-LD bleiben erhalten.
     CSS-Quelle ist website/assets/css/style.css. Sie wird verkleinert und inline
     geschrieben (keine render-blockierende CSS-Datei, ca. 8 KB gzip pro Seite).
  2. Alles zwischen <body> und <main id="inhalt"> (Infoleiste, Kopf, Navigation)
     und alles zwischen </main> und </body> (Fuß, Schnellkontakt, mobile Leiste)
     wird neu erzeugt. aria-current wird pro Seite gesetzt.
  3. In <main>: Google-Bewertungen zwischen <!-- bewertungen:start --> und
     <!-- bewertungen:ende --> werden neu erzeugt (Startseite, Leistungsseiten,
     Kontakt). Fehlt der Block, wird er an der vorgesehenen Stelle eingefügt.
     Ratgeber-Links in <ul class="weitere"> und <div class="weiterlesen"> werden
     zu Bildkarten (<li><a class="teaser" href="…">…</a></li>, kompatibel mit
     auslieferung.php, das Links auf geplante Beiträge entfernt).
     Vertrauensstreifen (<!-- vertrauen:start -->) unter dem ersten Abschnitt der
     Startseite und der Leistungsseiten; Autorenbox (<!-- autorenbox:start -->) am
     Ende jedes Ratgeberartikels (Autor aus "von NAME" in .beitrag-meta, Daten aus
     artikel-datum / artikel-aktualisiert, Zuständigkeit aus TEAM unten).
  4. JSON-LD: aggregateRating auf jeder Seite, Startseite zusätzlich review[] (Entscheidung Inhaber). Alter Google-Link wird
     überall durch den aktuellen ersetzt (auch llms.txt).

BEWERTUNGEN PFLEGEN (Inhaber):
  Alle Zahlen und Texte kommen aus projekt/google-profil.json:
  bewertung_schnitt, bewertung_anzahl, bewertungen[] (name, sterne, datum, text,
  optional thema), profil_link, bewertung_schreiben, abgerufen (= "Stand").
  Neue Bewertung: Eintrag oben in "bewertungen" ergänzen, Anzahl/Schnitt und
  "abgerufen" anpassen, dann dieses Skript ausführen. Schema, Badge in Kopf/Fuß
  und Laufband werden dabei überall aktualisiert. Nichts in den HTML-Dateien
  von Hand ändern.
"""
import glob, hashlib, html, json, os, re, sys

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.environ.get('GW_WEB') or os.path.join(BASIS, 'website')
PROFIL = json.load(open(os.path.join(BASIS, 'projekt', 'google-profil.json'), encoding='utf-8'))
PRUEFEN = '--pruefen' in sys.argv

ALT_GOOGLE = 'https://share.google/dHbp6caGIhLZVhp4Y'  # wird überall durch GOOGLE ersetzt
GOOGLE = PROFIL['profil_link']
SCHREIBEN = PROFIL['bewertung_schreiben']
SCHNITT = float(PROFIL['bewertung_schnitt'])
ANZAHL = int(PROFIL['bewertung_anzahl'])
MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August',
          'September', 'Oktober', 'November', 'Dezember']


def monat(datum):
    j, m = datum[:4], int(datum[5:7])
    return f'{MONATE[m - 1]} {j}'


STAND = monat(PROFIL['abgerufen'])
SCHNITT_DE = f'{SCHNITT:.1f}'.replace('.', ',')
STAND_TAG = '.'.join(reversed(PROFIL['abgerufen'].split('-')))
HINWEIS = f'{ANZAHL} Bewertungen, Durchschnitt {SCHNITT_DE} bei Google (Stand {STAND_TAG})'
HINWEIS_MUSTER = re.compile(r'\d+ Bewertungen, Durchschnitt \d,\d bei Google \(Stand \d\d\.\d\d\.\d{4}\)')


def hinweis_kurz(klasse='google-hinweis'):
    """Kurzform für Kopfleiste und Kontaktblock (Wunsch Inhaber 02.11.2026)."""
    return f'<a class="{klasse}" href="{GOOGLE}" rel="noopener" target="_blank">{SCHNITT_DE} Sterne auf Google</a>'


def hinweis(klasse='google-hinweis'):
    """Einzige erlaubte sichtbare Form des Bewertungshinweises (Vorgabe Inhaber)."""
    return f'<a class="{klasse}" href="{GOOGLE}" rel="noopener" target="_blank">{HINWEIS}</a>'

LEISTUNGEN = [
    ('hausmeisterservice.html', 'Hausmeisterservice'),
    ('treppenhausreinigung.html', 'Treppenhausreinigung'),
    ('gebaeudereinigung.html', 'Gebäudereinigung'),
    ('bueroreinigung.html', 'Büroreinigung'),
    ('gartenpflege.html', 'Gartenpflege'),
    ('winterdienst.html', 'Winterdienst'),
    ('entruempelung.html', 'Entrümpelung und Haushaltsauflösung'),
    ('wohnungsuebergabe.html', 'Wohnungsübergabe'),
    ('kleinreparaturen.html', 'Kleinreparaturen'),
    ('metallarbeiten-schloesser.html', 'Metallarbeiten und Schlösser'),
]
FUSS_LEISTUNGEN = [
    ('hausmeisterservice.html', 'Hausmeisterservice Bruchsal'),
    ('treppenhausreinigung.html', 'Treppenhausreinigung'),
    ('gebaeudereinigung.html', 'Gebäudereinigung Bruchsal'),
    ('bueroreinigung.html', 'Büro- und Praxisreinigung'),
    ('gartenpflege.html', 'Gartenpflege Bruchsal'),
    ('winterdienst.html', 'Winterdienst Bruchsal'),
    ('entruempelung.html', 'Entrümpelung Bruchsal'),
    ('wohnungsuebergabe.html', 'Wohnungsübergabe mit Protokoll'),
    ('kleinreparaturen.html', 'Handwerkerservice'),
    ('metallarbeiten-schloesser.html', 'Schlösser und Metallarbeiten'),
]
HAUPT = [('preise.html', 'Preisrahmen'), ('einsatzgebiet.html', 'Einsatzgebiet'),
         ('ratgeber/', 'Ratgeber'), ('ueber-uns.html', 'Über uns'), ('kontakt.html', 'Kontakt')]

# Bewertungen: Seite -> (Variante, bevorzugtes Thema, Einfügen vor diesem Muster)
BEWERTUNG_SEITEN = {
    'index.html': ('voll', None, r'<section[^>]*aria-labelledby="zusagen-titel"'),
    'kontakt.html': ('kompakt', None, r'<section[^>]*aria-labelledby="anfahrt-titel"'),
    'gebaeudereinigung.html': ('kompakt', 'Gebäudereinigung', r'<section class="cta-band"'),
    'metallarbeiten-schloesser.html': ('kompakt', 'Schlösser', r'<section class="cta-band"'),
    'kleinreparaturen.html': ('kompakt', 'Schlösser', r'<section class="cta-band"'),
    'treppenhausreinigung.html': ('kompakt', 'Gebäudereinigung', r'<section class="cta-band"'),
    'bueroreinigung.html': ('kompakt', 'Gebäudereinigung', r'<section class="cta-band"'),
    'einsatzgebiet.html': ('kompakt', None, r'<section class="cta-band"'),
}
for _s, _ in LEISTUNGEN:
    BEWERTUNG_SEITEN.setdefault(_s, ('kompakt', None, r'<section class="cta-band"'))

TEL = 'tel:+491637221790'   # Anruf- und WhatsApp-Nummer seit 16.11.2026
WA = ('https://api.whatsapp.com/send?phone=491637221790&text=Hallo%20Geb%C3%A4udewerke%2C%20'
      'ich%20habe%20eine%20Anfrage%20zu%20einem%20Objekt.')


def svg(pfade, klasse=''):
    k = f' class="{klasse}"' if klasse else ''
    return ('<svg' + k + ' viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + pfade + '</svg>')


I_TEL = svg('<path d="M5 3.5h3.2l1.6 4.2-2 1.3a11 11 0 0 0 5.2 5.2l1.3-2 4.2 1.6V17a2 2 0 0 1-2.2 2A15.5 15.5 0 0 1 3 5.7 2 2 0 0 1 5 3.5z"/>')
I_WA = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>')   # simple-icons, CC0
I_FORM = svg('<path d="M4 4h16v16H4z"/><path d="M8 9h8M8 13h8M8 17h5"/>')
I_ZU = svg('<path d="M6 6l12 12M18 6L6 18"/>')
I_MENUE = svg('<path d="M4 7h16M4 12h16M4 17h16"/>')
I_RUNTER = svg('<path d="M5 9l7 7 7-7"/>')
I_PFEIL = svg('<path d="M5 12h14M13 6l6 6-6 6"/>')
I_PAUSE = svg('<path d="M9 5v14M15 5v14"/>', 'ik-pause')
I_PLAY = svg('<path d="M8 5v14l11-7z"/>', 'ik-play')
I_LINKS = svg('<path d="M15 5l-7 7 7 7"/>')
I_RECHTS = svg('<path d="M9 5l7 7-7 7"/>')
STERN = 'M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z'


def sterne(anzahl=5, beschriftet=False):
    pfad = ''.join(f'<path transform="translate({i * 25} 0)" d="{STERN}"/>' for i in range(anzahl))
    if beschriftet:
        return (f'<span class="sterne" role="img" aria-label="{anzahl} von 5 Sternen">'
                f'<svg viewBox="0 0 121 24" fill="currentColor" aria-hidden="true" focusable="false">{pfad}</svg></span>')
    return (f'<span class="sterne" aria-hidden="true"><svg viewBox="0 0 121 24" fill="currentColor" '
            f'focusable="false">{pfad}</svg></span>')


G_LOGO = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3z" opacity=".9"/>'
          '<path fill="currentColor" d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1a6 6 0 0 1-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22z" opacity=".75"/>'
          '<path fill="currentColor" d="M6.4 14a6 6 0 0 1 0-3.9V7.5H3.1a10 10 0 0 0 0 9z" opacity=".6"/>'
          '<path fill="currentColor" d="M12 6c1.5 0 2.8.5 3.9 1.5l2.9-2.9A10 10 0 0 0 3.1 7.5l3.3 2.6A6 6 0 0 1 12 6z" opacity=".45"/></svg>')


def badge(klasse='google-badge'):
    return (f'<a class="{klasse}" href="{GOOGLE}" rel="noopener" target="_blank">{sterne()}'
            f'<span><span class="visuell-versteckt">Bewertung </span><strong>{SCHNITT_DE}</strong>'
            f'<span class="visuell-versteckt"> von 5</span> · {ANZAHL} Google-Bewertungen</span></a>')


# ---------------------------------------------------------------- CSS / Kopf

def css_klein(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{};,>])\s*', r'\1', css)
    css = re.sub(r':\s+', ':', css)
    css = css.replace(';}', '}')
    # Leerzeichen in calc()/Selektoren mit + bleiben erhalten
    return css.strip()


CSS_QUELLE = open(os.path.join(WEB, 'assets', 'css', 'style.css'), encoding='utf-8').read()
CSS = css_klein(CSS_QUELLE)
# Schriften zum Vorladen stehen als Anweisung in style.css (Kommentar), damit ein Wechsel der Gestaltung
# nur die CSS-Datei betrifft:  @preload assets/fonts/x.woff2  (jede Seite)
#                              @preload-start assets/fonts/y.woff2  (nur Startseite)
PRELOAD = re.findall(r'@preload\s+(\S+\.woff2)', CSS_QUELLE)
PRELOAD_START = re.findall(r'@preload-start\s+(\S+\.woff2)', CSS_QUELLE)


def version(pfad):
    return hashlib.md5(open(os.path.join(WEB, pfad), 'rb').read()).hexdigest()[:8]


V_CONSENT = version('assets/js/consent.js')
V_MAIN = version('assets/js/main.js')
V_TRACKING = version('assets/js/tracking.js')
# Kennzeichnung „JavaScript aktiv“ vor dem ersten Zeichnen: Ohne JavaScript bleiben alle Inhalte
# sichtbar (Karteikarten untereinander, alle Aufgaben, Leistungsliste statt Modell-Punkte).
JS_KLASSE = "<script>document.documentElement.classList.add('js')</script>"


def kopf_block(b, seite=''):
    # Vorzuladende Schriften aus style.css (@preload / @preload-start), siehe oben
    liste = PRELOAD + (PRELOAD_START if seite == 'index.html' else [])
    vorladen = ''.join(f'<link rel="preload" href="{b}{f}" as="font" type="font/woff2" crossorigin>\n' for f in liste)
    return ('<!-- layout:kopf-start (automatisch: werkzeuge/layout_anwenden.py, nicht von Hand ändern) -->\n'
            f'<link rel="icon" href="{b}favicon.ico" sizes="48x48">\n'
            f'<link rel="icon" href="{b}favicon.svg" type="image/svg+xml">\n'
            f'<link rel="icon" type="image/png" sizes="32x32" href="{b}favicon-32.png">\n'
            f'<link rel="apple-touch-icon" href="{b}apple-touch-icon.png">\n'
            f'<link rel="manifest" href="{b}site.webmanifest">\n'
            f'{vorladen}'
            f'{JS_KLASSE}\n'
            f'<style>{CSS.replace("{{BASIS}}", b)}</style>\n'
            f'<script src="{b}assets/js/consent.js?v={V_CONSENT}" defer></script>\n'
            f'<script src="{b}assets/js/main.js?v={V_MAIN}" defer></script>\n'
            f'<script src="{b}assets/js/tracking.js?v={V_TRACKING}" defer></script>\n'
            '<!-- layout:kopf-ende -->')


ALTE_KOPF_TEILE = [
    r'<link rel="icon"[^>]*>\n?', r'<link rel="apple-touch-icon"[^>]*>\n?', r'<link rel="manifest"[^>]*>\n?',
    r'(?:<link rel="preload"[^>]*\.woff2[^>]*>\n?)+', r'<style>.*?</style>\n?',
    r'<script src="[^"]*assets/js/(?:consent|main|tracking)\.js[^"]*"[^>]*></script>\n?',
    r"<script>document\.documentElement\.classList\.add\('js'\)</script>\n?",
]


def kopf_anwenden(s, b, seite=''):
    block = kopf_block(b, seite)
    m = re.search(r'<!-- layout:kopf-start.*?<!-- layout:kopf-ende -->', s, re.S)
    if m:
        return s[:m.start()] + block + s[m.end():]
    k_ende = s.index('</head>')
    kopf = s[:k_ende]
    pos = None
    for muster in ALTE_KOPF_TEILE:
        t = re.search(muster, kopf, re.S)
        if t and (pos is None or t.start() < pos):
            pos = t.start()
    for muster in ALTE_KOPF_TEILE:
        kopf = re.sub(muster, '\x00' if pos is not None else '', kopf, flags=re.S)
    if pos is None:
        kopf = kopf + block + '\n'
    else:
        kopf = kopf.replace('\x00', block + '\n', 1).replace('\x00', '')
    return kopf + s[k_ende:]


# ---------------------------------------------------------------- Kopf/Fuß im body

def aktuell(seite):
    """Liefert (aktiver Hauptpunkt, aktive Leistungsseite, Wert für aria-current)."""
    if seite in [l[0] for l in LEISTUNGEN]:
        return 'leistungen', seite
    if seite.startswith('ratgeber/'):
        return 'ratgeber/', None
    return seite, None


def header(seite, b):
    haupt, leistung = aktuell(seite)
    unter = ''.join(
        f'<li><a href="{b}{h}"' + (' aria-current="page"' if h == leistung else '') + f'>{t}</a></li>'
        for h, t in LEISTUNGEN)
    knopf_cur = ' aria-current="true"' if haupt == 'leistungen' else ''
    punkte = ''
    for h, t in HAUPT:
        cur = ''
        if h == haupt:
            cur = ' aria-current="page"' if (h != 'ratgeber/' or seite == 'ratgeber/index.php') else ' aria-current="true"'
        punkte += f'<li><a class="nav__link" href="{b}{h}"{cur}>{t}</a></li>\n'
    return f'''
<a class="sprunglink" href="#inhalt">Zum Inhalt springen</a>
<header class="kopf"><div class="wrap">
<a class="kopf__logo" href="/"><img src="{b}assets/img/logo-quer.svg" width="1716" height="442" alt="Gebäudewerke Logo, zur Startseite"></a>
<nav id="hauptnavigation" class="nav" aria-label="Hauptnavigation">
<button class="menue-knopf nav__schliessen" type="button" aria-label="Menü schließen">{I_ZU}</button>
<ul class="nav__liste">
<li><button class="nav__link" type="button" data-untermenue aria-expanded="false" aria-controls="unter-leistungen"{knopf_cur}>Leistungen {I_RUNTER}</button>
<ul class="nav__unter" id="unter-leistungen">{unter}</ul></li>
{punkte}</ul>
<div class="nav__mobil"><a class="btn btn--voll" href="{TEL}" data-pos="kopf">{I_TEL}Anrufen: 0163 7221790</a><a class="btn btn--wa" href="{WA}" rel="noopener" target="_blank" data-pos="kopf">{I_WA}WhatsApp schreiben</a></div>
</nav>
<div class="kopf__aktionen">
<a class="kopf__tel" href="{TEL}" data-pos="kopf">{I_TEL}<span><span class="visuell-versteckt">Anrufen: </span>0163 7221790</span></a>
<a class="btn btn--wa kopf__wa" href="{WA}" rel="noopener" target="_blank" data-pos="kopf">{I_WA}<span class="kopf__btntext">WhatsApp</span></a>
<button class="menue-knopf" id="menue-oeffnen" type="button" aria-controls="hauptnavigation" aria-expanded="false" aria-label="Menü öffnen">{I_MENUE}</button>
</div>
</div></header>
'''


def q(t):
    from urllib.parse import quote
    return quote(t, safe='')


# Branchenverzeichnisse und Presse (Stand 16.11.2026). Klicks zählt tracking.js als verzeichnis_klick.
VERZEICHNISSE = [
    ('google', 'Google', 'https://search.google.com/local/writereview?placeid=ChIJ8fCoWaS74ocR_hR77gqjGFA'),
    ('geolokal.de', 'geolokal', 'https://geolokal.de/firmen/gebaeudewerke-hausmeisterservice-gebaeudereinigung-hambruecken'),
    ('bundes-telefonbuch.de', 'Bundes-Telefonbuch', 'https://www.bundes-telefonbuch.de/hambruecken/hausmeisterdienste/gebaeudewerke-hausmeisterservice-gebaeudereinigung-y2096304706'),
    ('ortsdienst.de', 'Ortsdienst', 'https://www.ortsdienst.de/baden-wuerttemberg/landkreis-karlsruhe/hambruecken/branchenbuch-bueroservice/gebaeudewerke-hausmeisterservice-und-gebaeudereinigung-bid534129/'),
    ('gebaeudereiniger-liste.de', 'Gebäudereiniger-Liste', 'https://gebaeudereiniger-liste.de/firma/gebaeudewerke/'),
    ('firmen-in-deutschland.de', 'Firmen in Deutschland', 'https://www.firmen-in-deutschland.de/firma/gebaeudewerke-hausmeisterservice-gebaeudereinigung-2523'),
    ('branchenmeile.com', 'Branchenmeile', 'https://branchenmeile.com/betrieb/gebaeudewerke-hausmeisterservice-gebaeudereinigung'),
    ('openpr.de', 'Presse: openPR', 'https://www.openpr.de/news/1329410/Wer-im-Januar-stuerzt-klagt-im-Juni-Winterdienst-mit-Einsatzprotokoll-fuer-Bruchsal-und-Umgebung.html'),
]
I_STERN = f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{STERN}"/></svg>'


def fuss_siegel():
    punkte = ''
    for k, t, u in VERZEICHNISSE:
        klasse = ' class="fuss__siegel--google"' if k == 'google' else ''
        punkte += f'<li><a{klasse} href="{u}" rel="noopener" target="_blank" data-verzeichnis="{k}">{t}</a></li>'
    return f'<div class="fuss__siegel"><p class="fuss__siegel-titel">Hier finden und bewerten Sie uns:</p><ul>{punkte}</ul></div>'


def footer(seite, b, url, titel):
    leist = ''.join(f'<li><a href="{b}{h}">{t}</a></li>' for h, t in FUSS_LEISTUNGEN)
    teilen = (f'<ul class="teilen"><li><a href="https://wa.me/?text={q(url)}" rel="noopener" target="_blank" data-teilen="whatsapp">Seite per WhatsApp teilen</a></li>'
              f'<li><a href="mailto:?subject={q(titel)}&amp;body={q(url)}" data-teilen="email">Per E-Mail teilen</a></li>'
              '<li><a href="https://www.instagram.com/gebaeudewerke" rel="noopener" target="_blank">Instagram</a></li></ul>')
    return f'''
<footer class="fuss"><div class="wrap">
<div class="fuss__raster">
<div><a class="fuss__logo" href="/"><img src="{b}assets/img/logo-quer-weiss.svg" width="1716" height="442" alt="Gebäudewerke Logo, zur Startseite" loading="lazy"></a>
<p class="fuss__text">Hausmeisterservice, Gebäudereinigung, Gartenpflege und Winterdienst für Wohnanlagen, Eigentümergemeinschaften und Gewerbe in Bruchsal und im Landkreis Karlsruhe.</p>
<address>Gebäudewerke GbR<br>Allmend 2<br>76707 Hambrücken<br>Telefon und WhatsApp: <a href="{TEL}" data-pos="fuss">0163 7221790</a><br><a href="mailto:info@gebaeudewerke.de" data-pos="fuss">E-Mail an info@gebaeudewerke.de</a></address>
<a class="fuss__google google-hinweis" href="{GOOGLE}" rel="noopener" target="_blank">{sterne()}<span>{SCHNITT_DE} Sterne aus {ANZAHL} Bewertungen auf Google</span></a></div>
<div><p class="fuss__titel">Leistungen</p><ul>{leist}</ul></div>
<div><p class="fuss__titel">Unternehmen</p><ul><li><a href="{b}preise.html">Preisrahmen</a></li><li><a href="{b}einsatzgebiet.html">Einsatzgebiet</a></li><li><a href="{b}ueber-uns.html">Team und Unternehmen</a></li><li><a href="{b}ratgeber/">Ratgeber</a></li><li><a href="{b}karriere.html">Jobs bei Gebäudewerke</a></li><li><a href="{b}kontakt.html">Kontakt und Anfahrt</a></li></ul></div>
<div><p class="fuss__titel">Erreichbarkeit</p><ul><li>Büro: Mo bis Fr 7 bis 17 Uhr</li><li>Notdienst: täglich 17 bis 24 Uhr</li><li><a href="{b}einsatzgebiet.html">Einsatzgebiet: Bruchsal und Landkreis Karlsruhe</a></li><li><a href="{WA}" rel="noopener" target="_blank" data-pos="fuss">Nachricht per WhatsApp</a></li></ul></div>
</div>
{fuss_siegel()}
<div class="fuss__unten"><span>© 2026 Gebäudewerke GbR</span>{teilen}<ul><li><a href="{b}impressum.html">Impressum</a></li><li><a href="{b}datenschutz.html">Datenschutz</a></li><li><a href="{b}datenschutz.html#google-analytics" data-cookie-einstellungen>Cookie-Einstellungen</a></li></ul></div>
</div></footer>
<nav class="mobilleiste" aria-label="Schnellkontakt mobil">
<a class="btn btn--voll" href="{TEL}" data-pos="mobilleiste">{I_TEL}<span>Anrufen</span></a>
<a class="btn btn--wa" href="{WA}" rel="noopener" target="_blank" data-pos="mobilleiste">{I_WA}<span>WhatsApp</span></a>
</nav>
'''


# ---------------------------------------------------------------- Bewertungen

def bewertungen_html(variante, thema, hintergrund, ohne=None):
    liste = [r for r in PROFIL['bewertungen'] if r.get('text') and r['name'] != ohne]
    liste.sort(key=lambda r: r['datum'], reverse=True)
    if thema:
        liste.sort(key=lambda r: 0 if r.get('thema') == thema else 1)
    karten = ''
    for r in liste:
        name = html.escape(r['name'])
        text = html.escape(r['text'].strip()).replace('\n', ' ')
        karten += (f'<li class="bewertung"><figure>{sterne(int(r["sterne"]), True)}'
                   f'<blockquote><p>{text}</p></blockquote>'
                   f'<figcaption><span class="bewertung__initial" aria-hidden="true">{html.escape(r["name"][:1].upper())}</span>'
                   f'<span><strong>{name}</strong><span>auf Google, {monat(r["datum"])}</span></span></figcaption></figure></li>')
    klasse = 'abschnitt bewertungen' + (' abschnitt--kalk' if hintergrund == 'kalk' else '') + (' bewertungen--kompakt' if variante == 'kompakt' else '')
    titel = 'Was Kunden über uns sagen' if variante == 'voll' else 'Kundenstimmen auf Google'
    return f'''<!-- bewertungen:start
PFLEGE-HINWEIS: Dieser Block wird automatisch erzeugt. Nicht hier bearbeiten.
Neue Google-Bewertung: in projekt/google-profil.json unter "bewertungen" ergänzen
(name, sterne, datum JJJJ-MM-TT, text, optional thema), "bewertung_anzahl",
"bewertung_schnitt" und "abgerufen" anpassen, dann python3 werkzeuge/layout_anwenden.py
ausführen. Bewertungen ohne Text erscheinen nur in der Anzahl, nicht im Laufband.
-->
<section class="{klasse}" aria-labelledby="bewertungen-titel"><div class="wrap">
<div class="bewertungen__kopf">
<div><h2 id="bewertungen-titel">{titel}</h2>
<p class="bewertungen__schnitt">{hinweis()}</p></div>
<div class="btn-reihe"><a class="btn btn--rand" href="{SCHREIBEN}" rel="noopener" target="_blank">Bewertung schreiben</a></div>
</div>
<div class="laufband" data-laufband tabindex="0" role="region" aria-label="Kundenstimmen, horizontal scrollbar">
<div class="laufband__spur">
<ul class="laufband__gruppe">{karten}</ul>
</div>
</div>
<div class="bewertungen__fuss laufband__steuerung" hidden><button class="laufband__pfeil" type="button" data-richtung="-1" aria-label="Vorherige Bewertungen">{I_LINKS}</button><button class="laufband__pfeil" type="button" data-richtung="1" aria-label="Weitere Bewertungen">{I_RECHTS}</button></div>
</div></section>
<!-- bewertungen:ende -->'''


def bewertungen_anwenden(main, seite):
    if seite not in BEWERTUNG_SEITEN:
        return main
    variante, thema, vor = BEWERTUNG_SEITEN[seite]
    m = re.search(r'<!-- bewertungen:start.*?<!-- bewertungen:ende -->', main, re.S)
    if m:
        davor, danach = main[:m.start()], main[m.end():]
    else:
        t = re.search(vor, main)
        pos = t.start() if t else len(main)
        davor, danach = main[:pos], '\n' + main[pos:]
    sektionen = re.findall(r'<section class="([^"]*)"', davor)
    hg = 'weiss' if (sektionen and 'abschnitt--kalk' in sektionen[-1]) else 'kalk'
    if seite == 'index.html':
        hg = 'kalk'
    return davor + bewertungen_html(variante, thema, hg, STIMME.get(seite)) + danach


# ---------------------------------------------------------------- Ratgeber-Teaser

ARTIKEL = {}
for _p in glob.glob(os.path.join(WEB, 'ratgeber', '*.html')):
    _s = open(_p, encoding='utf-8').read(20000)
    _m = lambda n: (re.search(r'<meta name="' + n + r'" content="([^"]*)"', _s) or [None, ''])[1]
    ARTIKEL[os.path.basename(_p)[:-5]] = {'bild': _m('artikel-bild'), 'thema': _m('artikel-thema'), 'bildtext': _m('artikel-bildtext')}

TEASER = re.compile(r'<li><a (?:class="teaser" )?href="((?:https://gebaeudewerke\.de)?/?ratgeber/([a-z0-9-]+)\.html)">(.*?)</a></li>', re.S)


def teaser_karte(m, b):
    href, slug, inhalt = m.group(1), m.group(2), m.group(3)
    t = re.search(r'<span class="teaser__titel">(.*?)</span>', inhalt, re.S)
    titel = t.group(1) if t else inhalt
    if '<' in titel or slug not in ARTIKEL or not ARTIKEL[slug]['bild']:
        return m.group(0)
    a = ARTIKEL[slug]
    bild = b + a['bild'].lstrip('/')
    thema = f'<span class="teaser__thema">{a["thema"]}</span>' if a['thema'] else ''
    return (f'<li><a class="teaser" href="{href}"><span class="teaser__bild"><img src="{bild}" width="800" height="600" alt="{html.escape(html.unescape(a['bildtext'] or ''), quote=True)}" loading="lazy" decoding="async"></span>'
            f'<span class="teaser__text">{thema}<span class="teaser__titel">{titel}</span>'
            '</span></a></li>')


def teaser_anwenden(main, b):
    def bereich(m):
        return TEASER.sub(lambda t: teaser_karte(t, b), m.group(0))
    main = re.sub(r'<ul class="weitere">.*?</ul>', bereich, main, flags=re.S)
    main = re.sub(r'<div class="weiterlesen">.*?</ul>', bereich, main, flags=re.S)
    return main


# ---------------------------------------------------------------- Vertrauensstreifen

VERTRAUEN_SEITEN = {'einsatzgebiet.html'} | {l[0] for l in LEISTUNGEN}
I_SCHILD = svg('<path d="M12 3l7 3v5.5c0 4.4-3 8-7 9.5-4-1.5-7-5.1-7-9.5V6z"/><path d="M9 12l2 2 4-4"/>')
I_TEAM = svg('<circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><path d="M16 5.5a3 3 0 0 1 0 5.5M17.5 14.5a5.5 5.5 0 0 1 3 4.5"/>')
I_PREIS = svg('<rect x="5" y="4" width="14" height="17" rx="1"/><path d="M9 4V2.8h6V4"/><path d="M8.5 11.5l2 2 4.5-4.5"/><path d="M8.5 17h7"/>')


def vertrauen_html():
    return ('<!-- vertrauen:start (automatisch: werkzeuge/layout_anwenden.py) -->\n'
            '<div class="vertrauen"><div class="wrap"><ul class="vertrauen__liste">'
            f'<li class="vertrauen__google">{hinweis_kurz()}</li>'
            '<li><strong>Betriebshaftpflicht</strong> bis 5 Mio. Euro</li>'
            '<li><strong>Eigenes Personal</strong>, keine Subunternehmer</li>'
            '<li><strong>Festpreis</strong> nach dem Ortstermin</li>'
            '</ul></div></div>\n<!-- vertrauen:ende -->')


def vertrauen_anwenden(main, seite):
    m = re.search(r'<!-- vertrauen:start.*?<!-- vertrauen:ende -->', main, re.S)
    if m:
        return main[:m.start()] + vertrauen_html() + main[m.end():] if seite in VERTRAUEN_SEITEN else main[:m.start()] + main[m.end():]
    if seite not in VERTRAUEN_SEITEN or '</section>' not in main:
        return main
    pos = main.index('</section>') + len('</section>')
    return main[:pos] + '\n' + vertrauen_html() + main[pos:]


# ---------------------------------------------------------------- Kontaktband

def kontaktband_anwenden(main):
    """Jede <section class="cta-band"> bekommt denselben Aufbau: seitenspezifische Überschrift und Satz bleiben,
    darunter die große Telefonnummer, WhatsApp und der Weg zum Formular. Pro Seite genau ein Kontaktblock."""
    def neu(m):
        teil = m.group(0)
        h2 = re.search(r'<h2[^>]*>.*?</h2>', teil, re.S)
        satz = re.search(r'<p(?: class="cta-band__satz")?>(.*?)</p>', teil, re.S)
        if not h2:
            return teil
        p = f'<p class="cta-band__satz">{satz.group(1)}</p>' if satz else ''
        hid = re.search(r'\sid="([^"]+)"', h2.group(0))
        lab = f' aria-labelledby="{hid.group(1)}"' if hid else ''
        return (f'<section class="cta-band"{lab} data-abschnitt="kontaktblock"><div class="wrap">\n'
                f'<div class="cta-band__text">{h2.group(0)}{p}</div>\n'
                f'<a class="riesennummer" href="{TEL}" data-pos="kontaktblock">0163 7221790</a>\n'
                f'<div class="cta-band__knoepfe"><a class="btn btn--wa btn--gross" href="{WA}" rel="noopener" target="_blank" data-pos="kontaktblock">{I_WA}'
                'WhatsApp schreiben</a>'
                f'<a class="btn btn--hellrand" href="/kontakt.html" data-pos="kontaktblock">Anfrage per Formular</a></div>\n'
                f'<p class="cta-sterne">Büro Montag bis Freitag 7 bis 17 Uhr, Notdienst täglich 17 bis 24 Uhr. Fotos gern per WhatsApp. {hinweis_kurz()}</p>\n'
                '</div></section>')
    return re.sub(r'<section class="cta-band"[^>]*>.*?</section>', neu, main, flags=re.S)


# ---------------------------------------------------------------- Autorenbox (Ratgeber)

TEAM = {  # Name: (Anker auf ueber-uns.html, Zuständigkeit, Qualifikation laut Teamseite)
    'Fatih Altun': ('person-1', 'Metallarbeiten, Schlösser und Reparaturen', 'Meisterbrief'),
    # Relaunch 12/2026: Qualifikationen wie im Live-Stand 16.11. und auf ueber-uns.html (Konflikt K13)
    'Enes Yesildag': ('person-2', 'Vertrieb, Hausverwaltung und Wohnungsübergaben', 'Kaufmann, Vertrieb und Vermarktung'),
    'Burak Kartal': ('person-3', 'Qualität, Reinigung und Gartenpflege', 'Gelernter Metallbauer, Erfahrung im Stahl- und Gerüstbau'),
    'Julian Bender': ('person-4', 'Hausmeisterservice und Winterdienst', 'Gelernter Industriemechaniker'),
}


def datum_de(d):
    return f'{d[8:10]}.{d[5:7]}.{d[:4]}'


def geprueft_anwenden(s, main):
    """Zeile „Zuletzt geprüft am …“ unter der Datumszeile eines Ratgebers (Wunsch Inhaber 25.11.2026).
    Quelle: <meta name="artikel-geprueft" content="JJJJ-MM-TT">. Die Zeile „veröffentlicht am“ bleibt unverändert.
    Nur für erschienene Beiträge: Liegt artikel-datum nach dem Prüfdatum, entfällt die Zeile."""
    main = re.sub(r'\n?<p class="beitrag-geprueft">.*?</p>', '', main)
    g = re.search(r'<meta name="artikel-geprueft" content="(\d{4}-\d{2}-\d{2})">', s)
    d = re.search(r'<meta name="artikel-datum" content="(\d{4}-\d{2}-\d{2})">', s)
    m = re.search(r'<p class="beitrag-meta">.*?</p>', main, re.S)
    if not m:
        return main
    teile = []
    if g and not (d and d.group(1) > g.group(1)):
        teile.append(f'Zuletzt geprüft am {datum_de(g.group(1))}')
    art = re.search(r'<article\b.*?</article>', main, re.S)
    text = re.sub(r'<!-- (autorenbox|bewertungen):start.*?:ende -->', ' ', art.group(0) if art else main, flags=re.S)
    text = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', text, flags=re.S)
    woerter = len(re.findall(r'[0-9A-Za-zÄÖÜäöüß]+', html.unescape(re.sub(r'<[^>]+>', ' ', text))))
    teile.append(f'{max(1, round(woerter / 200))} Min. Lesezeit')
    zeile = f'\n<p class="beitrag-geprueft">{", ".join(teile)}</p>'
    return main[:m.end()] + zeile + main[m.end():]


def autorenbox_anwenden(s, main):
    """Autorenbox am Ende des Artikeltextes. Autor aus <p class="beitrag-meta">… von NAME, …</p>,
    Daten aus meta artikel-datum / artikel-aktualisiert. Zuständigkeit siehe TEAM."""
    m = re.search(r'<!-- autorenbox:start.*?<!-- autorenbox:ende -->\n?', main, re.S)
    if m:
        main = main[:m.start()] + main[m.end():]
    a = re.search(r'class="beitrag-meta">[^<]*?von ([^,<]+)', main)
    if not a or a.group(1).strip() not in TEAM:
        return main
    name = a.group(1).strip()
    anker, rolle, quali = TEAM[name]
    d1 = re.search(r'<meta name="artikel-datum" content="([\d-]+)"', s)
    d2 = re.search(r'<meta name="artikel-aktualisiert" content="([\d-]+)"', s)
    daten = f'Veröffentlicht am {datum_de(d1.group(1))}' if d1 else ''
    initial = ''.join(t[0] for t in name.split()[:2]).upper()
    # Link auf den Hausmeisterservice, wenn der Artikeltext noch keinen hat (Wunsch Inhaber 02.11.2026)
    hm = '' if re.search(r'<p>(?:(?!</p>).)*href="/hausmeisterservice\.html"', main, re.S) else \
        '<p class="autorenbox__mehr">Laufende Betreuung für Ihr Haus: <a href="/hausmeisterservice.html">Hausmeisterservice in Bruchsal</a></p>'
    box = ('<!-- autorenbox:start (automatisch: werkzeuge/layout_anwenden.py) -->\n'
           f'<aside class="autorenbox" aria-label="Über den Autor"><span class="autorenbox__initial" aria-hidden="true">{initial}</span>'
           f'<div><p class="autorenbox__titel">Geschrieben von <a href="/ueber-uns.html#{anker}">{name}</a></p>'
           f'<p class="autorenbox__rolle">Bei Gebäudewerke zuständig für {rolle}</p>'
           + (f'<p class="autorenbox__rolle">{quali}</p>' if quali else '') +
           f'<p class="autorenbox__daten">{daten}</p>{hm}</div></aside>\n'
           '<!-- autorenbox:ende -->\n')
    z = re.search(r'\n</div>\n<aside class="datenblatt"', main)
    if z:
        return main[:z.start() + 1] + box + main[z.start() + 1:]
    z = re.search(r'<div class="hinweisbox">', main)
    pos = z.start() if z else len(main)
    return main[:pos] + box + main[pos:]


# ---------------------------------------------------------------- JSON-LD

def rating():
    return {'@type': 'AggregateRating', 'ratingValue': f'{SCHNITT:.1f}', 'bestRating': '5', 'worstRating': '1',
            'ratingCount': str(ANZAHL), 'reviewCount': str(ANZAHL)}


def reviews():
    return [{'@type': 'Review', 'author': {'@type': 'Person', 'name': r['name']}, 'datePublished': r['datum'],
             'reviewBody': r['text'].strip(),
             'reviewRating': {'@type': 'Rating', 'ratingValue': str(r['sterne']), 'bestRating': '5', 'worstRating': '1'}}
            for r in PROFIL['bewertungen'] if r.get('text')]


ORG_VORLAGE = None


def org_vorlage():
    global ORG_VORLAGE
    if ORG_VORLAGE is None:
        s = open(os.path.join(WEB, 'index.html'), encoding='utf-8').read()
        j = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
        ORG_VORLAGE = next(o for o in j['@graph'] if o.get('@id') == 'https://gebaeudewerke.de/#organisation')
    o = dict(ORG_VORLAGE)
    o.pop('review', None)
    o.pop('aggregateRating', None)
    return o


# ---------------------------------------------------------------- Relaunch 12/2026: Bewertung und Preis im Seitenkopf, Kundenstimme

# Preisangabe je Leistungsseite, Werte aus dem Preisrahmen auf preise.html (Stand 12/2026)
KOPF_PREIS = {
    'hausmeisterservice.html': 'Preisrahmen 67 bis 94 € netto im Monat (bis 6 Einheiten)',
    'bueroreinigung.html': 'Preisrahmen 229 bis 325 € netto im Monat (50 m², dreimal pro Woche)',
    'gebaeudereinigung.html': 'Fensterreinigung 125 bis 170 € netto (bis 30 m²)',
    'gartenpflege.html': 'Grünpflege bis 250 m² einmalig 125 € netto',
    'winterdienst.html': 'Saison 732 bis 1.037 € netto (bis 120 m²)',
}
# Kundenstimme je Leistungsseite: echte Google-Bewertung aus projekt/google-profil.json, passend zum Thema
STIMME = {
    'hausmeisterservice.html': 'Adil Akdeniz', 'treppenhausreinigung.html': 'Nicolas Bender',
    'gebaeudereinigung.html': 'Daniela Azevedo', 'bueroreinigung.html': 'Asad Nazari',
    'gartenpflege.html': 'Luca Fritscher', 'winterdienst.html': 'Andrew Brusl',
    'entruempelung.html': 'Ali Demir', 'wohnungsuebergabe.html': 'MonKey',
    'kleinreparaturen.html': 'Dönerie', 'metallarbeiten-schloesser.html': 'Safi',
}


def kopfbeleg_html(seite):
    preis = KOPF_PREIS.get(seite, 'Festpreis nach kostenlosem Ortstermin')
    return ('<!-- kopfbeleg:start (automatisch: werkzeuge/layout_anwenden.py) -->'
            f'<p class="kopfbeleg" data-pos="hero"><a class="kopfbeleg__sterne" href="{GOOGLE}" rel="noopener" target="_blank">{sterne()}'
            f'<span><b>{SCHNITT_DE}</b> von 5 Sternen, {ANZAHL} Bewertungen auf Google</span></a><span class="kopfbeleg__preis">{preis}</span></p>'
            '<!-- kopfbeleg:ende -->')


def kopfbeleg_anwenden(main, seite):
    main = re.sub(r'<!-- kopfbeleg:start.*?<!-- kopfbeleg:ende -->', '', main, flags=re.S)
    if seite not in STIMME:
        return main
    m = re.search(r'<section class="seitenkopf">.*?<div class="cta">.*?</div>', main, re.S)
    return main[:m.end()] + kopfbeleg_html(seite) + main[m.end():] if m else main


def stimme_anwenden(main, seite):
    main = re.sub(r'\n?<!-- stimme:start.*?<!-- stimme:ende -->', '', main, flags=re.S)
    r = next((x for x in PROFIL['bewertungen'] if x['name'] == STIMME.get(seite) and x.get('text')), None)
    m = re.search(r'<!-- vertrauen:ende -->.*?</section>', main, re.S)
    if not r or not m:
        return main
    text = html.escape(r['text'].strip()).replace('\n', ' ')
    block = ('\n<!-- stimme:start (automatisch: werkzeuge/layout_anwenden.py, Text aus projekt/google-profil.json) -->\n'
             f'<section class="stimme" aria-label="Kundenstimme" data-pos="kundenstimme"><div class="wrap"><figure class="stimme__karte">{sterne(int(r["sterne"]), True)}'
             f'<blockquote><p>{text}</p></blockquote>'
             f'<figcaption><span class="stimme__initial" aria-hidden="true">{html.escape(r["name"][:1].upper())}</span>'
             f'<span><strong>{html.escape(r["name"])}</strong><span>Google-Bewertung, {monat(r["datum"])}</span></span></figcaption></figure>'
             f'<a class="stimme__mehr" href="{GOOGLE}" rel="noopener" target="_blank">Alle {ANZAHL} Bewertungen auf Google, Schnitt {SCHNITT_DE}</a></div></section>\n'
             '<!-- stimme:ende -->')
    return main[:m.end()] + block + main[m.end():]


# Produktbewertung je indexierbarer URL (Wunsch Inhaber 25.11.2026: Sterne unter jeder URL).
# Werte aus projekt/google-profil.json, sichtbar im Fuß jeder Seite.
KW = json.load(open(os.path.join(BASIS, 'projekt', 'seo', 'hauptkeywords.json'), encoding='utf-8'))
ANGEBOT_ALLGEMEIN = {'@type': 'AggregateOffer', 'priceCurrency': 'EUR', 'lowPrice': '46', 'highPrice': '1517', 'offerCount': '27',
                     'description': 'Preisrahmen netto, Anfahrt inklusive, verbindlicher Festpreis nach kostenlosem Ortstermin. Mindestauftragswert 125 € netto bei einmaligen Leistungen.',
                     'url': 'https://gebaeudewerke.de/preise.html'}


def produkt(graph, seite, s):
    kan = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not kan or re.search(r'<meta name="robots" content="[^"]*noindex', s):
        return None
    url = kan.group(1)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    # Leistungsseiten und Startseite: Hauptkeyword der Seite, sonst allgemeiner Name
    if seite in LEISTUNGEN_SEITEN or seite == 'index.html':
        name = KW.get(seite, 'Objekt- und Gebäudeservice Bruchsal')
    else:
        name = 'Objekt- und Gebäudeservice Bruchsal'
    dienst = next((o for o in graph if o.get('@type') == 'Service' and o.get('offers')), None)
    p = {'@type': 'Product', '@id': url + '#bewertung', 'name': name,
         'description': re.sub(r'\s*★.*$', '', html.unescape(d.group(1))) if d else name,
         'image': 'https://gebaeudewerke.de/assets/img/social-vorschau.jpg',
         'brand': {'@type': 'Brand', 'name': 'Gebäudewerke'},
         'aggregateRating': rating(),
         'offers': dict(dienst['offers']) if dienst else dict(ANGEBOT_ALLGEMEIN)}
    # Google-Produkt-Snippets verlangen offerCount bei AggregateOffer (Hinweis Search Console, 12/2026)
    if p['offers'].get('@type') == 'AggregateOffer' and 'offerCount' not in p['offers']:
        p['offers']['offerCount'] = ANGEBOTE_ANZAHL.get(seite, '1')
    return p


# Anzahl der Preiszeilen je Leistung auf preise.html
ANGEBOTE_ANZAHL = {'hausmeisterservice.html': '3', 'winterdienst.html': '2', 'bueroreinigung.html': '4'}


LEISTUNGEN_SEITEN = {x[0] for x in LEISTUNGEN}


def jsonld_anwenden(s, seite):
    def ersetzen(m):
        roh = m.group(1)
        j = json.loads(roh)
        graph = j['@graph'] if isinstance(j, dict) and '@graph' in j else None
        if graph is None:
            return m.group(0)
        org = next((o for o in graph if o.get('@id') == 'https://gebaeudewerke.de/#organisation'), None)
        if org is None:
            org = org_vorlage()
            graph.insert(0, org)
        elif 'address' in org and seite != 'index.html':
            # volle Firmen-Entität überall gleich halten (Quelle: index.html)
            i = graph.index(org)
            org = org_vorlage()
            graph[i] = org
        # Entscheidung Inhaber 01.11.2026: Sterne-Markup auf jeder Seite, Werte aus projekt/google-profil.json
        org['aggregateRating'] = rating()
        if seite == 'index.html':
            org['review'] = reviews()
        else:
            org.pop('review', None)
        graph[:] = [o for o in graph if not (o.get('@type') == 'Product' and str(o.get('@id', '')).endswith('#bewertung'))]
        p = produkt(graph, seite, s)
        if p:
            graph.append(p)
        neu = json.dumps(j, ensure_ascii=False, separators=(',', ':'))
        return '<script type="application/ld+json">' + neu + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', ersetzen, s, count=1, flags=re.S)


# ---------------------------------------------------------------- Seiten

def seiten():
    liste = sorted(glob.glob(os.path.join(WEB, '*.html'))) + sorted(glob.glob(os.path.join(WEB, 'ratgeber', '*.html')))
    liste.append(os.path.join(WEB, 'ratgeber', 'index.php'))
    return [os.path.relpath(p, WEB).replace(os.sep, '/') for p in liste if not os.path.basename(p).startswith('_')]


def tabellen_beschriften(main):
    """Preistabellen: jede Zelle bekommt die Spaltenüberschrift als data-l.
    Auf dem Handy (≤ 640 px) stapelt die CSS die Zeilen und zeigt data-l als Beschriftung vor dem Wert."""
    def tabelle(m):
        t = m.group(0)
        kopf = re.search(r'<thead>(.*?)</thead>', t, re.S)
        if not kopf:
            return t
        spalten = [html.unescape(re.sub(r'<[^>]+>', '', c)).strip()
                   for c in re.findall(r'<th[^>]*>(.*?)</th>', kopf.group(1), re.S)]

        def zeile(z):
            i = -1

            def zelle(c):
                nonlocal i
                i += 1
                if c.group(1) != 'td' or 'data-l=' in c.group(2) or i >= len(spalten):
                    return c.group(0)
                return f'<td{c.group(2)} data-l="{html.escape(spalten[i], quote=True)}">'
            return re.sub(r'<(t[hd])(\b[^>]*)>', zelle, z.group(0))
        return t[:kopf.end()] + re.sub(r'<tr\b.*?</tr>', zeile, t[kopf.end():], flags=re.S)
    return re.sub(r'<table class="preistabelle[^"]*".*?</table>', tabelle, main, flags=re.S)


def anwenden(seite):
    pfad = os.path.join(WEB, seite)
    alt = open(pfad, encoding='utf-8').read()
    s = alt.replace(ALT_GOOGLE, GOOGLE)
    s = HINWEIS_MUSTER.sub(HINWEIS, s)   # Bewertungsangaben überall auf dem Stand von google-profil.json
    b = '/' if (seite.startswith('ratgeber/') or seite == '404.html') else ''
    s = kopf_anwenden(s, b, seite)
    s = jsonld_anwenden(s, seite)

    titel = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1).strip())
    kan = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    url = kan.group(1) if kan else 'https://gebaeudewerke.de/' + seite

    m_body = re.search(r'<body[^>]*>', s)
    m_main = re.search(r'<main id="inhalt">', s)
    m_mainende = s.index('</main>')
    m_bodyende = s.rindex('</body>')
    main = s[m_main.end():m_mainende]
    main = bewertungen_anwenden(main, seite)
    main = teaser_anwenden(main, b)
    main = vertrauen_anwenden(main, seite)
    main = kontaktband_anwenden(main)
    main = kopfbeleg_anwenden(main, seite)
    main = stimme_anwenden(main, seite)
    main = tabellen_beschriften(main)
    if seite.startswith('ratgeber/') and seite != 'ratgeber/index.php':
        main = autorenbox_anwenden(s, main)
        main = geprueft_anwenden(s, main)
    s = (s[:m_body.end()] + header(seite, b) + s[m_main.start():m_main.end()] + main + '</main>'
         + footer(seite, b, url, titel) + s[m_bodyende:])
    if s != alt:
        if not PRUEFEN:
            open(pfad, 'w', encoding='utf-8', newline='\n').write(s)
        return True
    return False


def llms():
    p = os.path.join(WEB, 'llms.txt')
    s = open(p, encoding='utf-8').read()
    n = HINWEIS_MUSTER.sub(HINWEIS, s.replace(ALT_GOOGLE, GOOGLE))
    if n != s and not PRUEFEN:
        open(p, 'w', encoding='utf-8', newline='\n').write(n)
    return n != s


if __name__ == '__main__':
    geaendert = [x for x in seiten() if anwenden(x)]
    if llms():
        geaendert.append('llms.txt')
    print(('Würde ändern' if PRUEFEN else 'Geändert') + f': {len(geaendert)} Dateien')
    for g in geaendert:
        print('  ' + g)
    print(f'CSS inline: {len(CSS)} Zeichen; Bewertungen: {SCHNITT_DE} / {ANZAHL}, Stand {STAND}')
