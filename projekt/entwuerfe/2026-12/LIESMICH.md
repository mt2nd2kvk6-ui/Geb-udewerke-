# Drei Gestaltungsentwürfe, Dezember 2026

Auftrag: Die Seite wirkt zu generisch. Drei Entwürfe zum Durchklicken, danach entscheidet der Inhaber.
Grundlage ist die aktuelle Seite in `website/`. Inhalte, Preisrahmen, Titel, Beschreibungen und Strukturdaten
sind in allen drei Entwürfen gleich. Ein Entwurf ändert nur Schrift, Farbe, Bausteine und den Kopf der Startseite.

Klickbare Vorschau (privat, nur für den Inhaber): https://claude.ai/artifact/TW2vvAM29bFgiFUz4EzdnV

## Die drei Richtungen

Jeder Entwurf beantwortet eine andere Frage, die Besucher zuerst haben.

### A „Hausnummer“: Wie erreiche ich euch?

- **Bild:** das blaue Emailleschild mit weißem Rand, wie es an jedem Haus hängt. Auf der Startseite trägt es die
  Telefonnummer, darunter stehen alle zehn Leistungen in einer Leiste.
- **Schrift:** Signika (für Leitsysteme gezeichnet), 400 Text, 600 Bedienung, 700 Überschriften und Ziffern.
- **Farbe:** Emailleblau #1E4383, Werkblau #0E2C50, Fassadengrau #E4E7E6, Beton #EDEFEE, Gelb #FFC20E nur als Fokus auf dunklem Grund.
- **Bewegung:** einmal beim Laden wird das Schild angeschraubt, Seitenwechsel blenden über.
- **Charakter:** der ruhigste Entwurf, am nächsten an der jetzigen Seite.

### B „Ordner“: Was macht ihr für mein Objekt?

- **Bild:** das Ordnerregal der Hausverwaltung. Jede Leistung ist ein Ordnerrücken mit Rückenschild und Griffloch.
  Unterseiten wirken wie abgeheftete Blätter: weiß, liniert, gelocht.
- **Schrift:** Vollkorn 600 für Überschriften, Telefonnummern und Preise (Versalziffern),
  Atkinson Hyperlegible Next für Text und Bedienung.
- **Farbe:** Papierweiß, Tinte #1D2630, Werkblau #14305A, Ordnerfarben nur im Regal, heller Fuß.
- **Bewegung:** beim Laden wird der erste Ordner ein Stück herausgezogen, Seitenwechsel blättern kurz.
- **Schriftanpassung:** Atkinson Hyperlegible Next zeichnet die Null mit Schrägstrich. Das wirkt in Uhrzeiten und
  Preisen technisch, deshalb ist die Null in beiden Schnitten durch eine runde ersetzt
  (`werkzeuge/einmalig/null_ohne_schraegstrich.py`, Hinweis in `b-ordner/schriften/AENDERUNG-atkinson.txt`).

### C „Ortsschild“: Kommt ihr zu mir?

- **Bild:** das gelbe Ortsschild am Ortseingang. Man wählt seinen Ort, der Name klappt um und darunter steht,
  dass die Anfahrt im Preis ist. Wer weiter weg ist, fragt per WhatsApp kurz nach (Text ist vorbefüllt).
- **Schrift:** Archivo als variable Schrift: schmal (75 %) auf dem Schild, breit (112 bis 120 %) in Überschriften und Ziffern.
- **Farbe:** Ortsgelb #F6C500, Werkblau #0D2B4F, Weiß, Schwarz nur auf dem Schild. Kontaktblock in Ortsgelb.
- **Bewegung:** nur wenn jemand einen Ort wählt. Seitenwechsel blenden über.
- **Funktion:** Ortsauswahl in `assets/js/main.js` (Abschnitt „Ortsschild“), ohne JavaScript bleibt das Schild auf Bruchsal.

## Abgleich mit typischen KI-Mustern

Bewusst vermieden: Creme mit Serifenschrift und Terrakotta, Dunkelblau mit Bernstein als Akzent, Großbuchstaben-Etiketten
über jeder Überschrift, Mittelpunkt-Ketten, Monospace für kleine Angaben, Pfeile in Buttons, 01/02/03 ohne echte Reihenfolge,
farbig hervorgehobenes Einzelwort in der Überschrift, gleiche Karten mit gleichem Schatten.

Was dafür steht: Jede Form kommt aus dem Alltag am Objekt (Hausnummernschild, Ordnerregal, Ortsschild).
Pro Entwurf gibt es genau ein auffälliges Element auf der Startseite, der Rest bleibt ruhig.
Nummern stehen nur beim Ablauf (echte Reihenfolge). Alle Schriften liegen auf dem eigenen Server (OFL-Lizenz im Ordner `schriften/`),
keine externen Anfragen.

## Dateien

| Datei | Inhalt |
|---|---|
| `basis.css` | gemeinsame Bausteine aller Seiten (Tabellen, Formular, Menü, Fuß, Cookie-Hinweis) |
| `<entwurf>/variante.css` | Schrift, Farben, eigene Bausteine; die Zeile `/* @basis */` wird durch `basis.css` ersetzt |
| `<entwurf>/start.html` | Kopf der Startseite, ersetzt `<section class="hero">` in `index.html` |
| `<entwurf>/schriften/` | woff2-Dateien und Lizenzen |

Vorladen von Schriften steht als Kommentar im Kopf der CSS (`@preload`, `@preload-start` nur Startseite);
`werkzeuge/layout_anwenden.py` liest das aus.

## Bauen, prüfen, übernehmen

```bash
python3 werkzeuge/entwuerfe_bauen.py                 # alle drei nach ausgabe/entwuerfe/
GW_WEB=$PWD/ausgabe/entwuerfe/c-ortsschild python3 werkzeuge/seo_pruefen.py   # Prüfskripte gegen einen Entwurf
python3 werkzeuge/entwuerfe_bauen.py --uebernehmen c-ortsschild   # ERST NACH FREIGABE durch den Inhaber
```

Alle Prüfskripte (`preise_pruefen`, `seo_pruefen`, `links_pruefen`, `wortzahl`, `layout_anwenden --pruefen`) lesen
die Umgebungsvariable `GW_WEB`, ebenso `werkzeuge/dev_router.php`. Das Installationspaket wird erst nach Freigabe gebaut.

## Messwerte (08.12.2026, lokal)

Lighthouse 12.8, mobil, lokaler Testserver mit Komprimierung. Leistung / Barrierefreiheit / Best Practices / SEO.

| Seite | A Hausnummer | B Ordner | C Ortsschild |
|---|---|---|---|
| Startseite | 98 / 100 / 100 / 100 | 99 / 100 / 100 / 100 | 99 / 100 / 100 / 100 |
| Hausmeisterservice | 99 / 100 / 100 / 100 | 99 / 100 / 100 / 100 | 99 / 100 / 100 / 100 |
| Preisrahmen | 98 / 100 / 100 / 100 | 99 / 100 / 100 / 100 | 99 / 100 / 100 / 100 |
| Kontakt | 99 / 100 / 100 / 100 | 99 / 100 / 100 / 100 | 99 / 100 / 100 / 100 |

LCP 1,9 bis 2,3 s, CLS überall 0. Prüfskripte (`preise_pruefen`, `seo_pruefen`, `links_pruefen`, `layout_anwenden --pruefen`)
ohne Befunde für `website/` und alle drei Entwürfe. Startseite 3.096 bis 3.148 Wörter.
Screenshots (doppelte Auflösung) in `screenshots/`, Übersicht aller drei Startseiten: `screenshots/uebersicht-startseiten.webp`.

## Preistabellen auf dem Handy

Bis 640 px Breite werden Preistabellen gestapelt: oben der Zeilenkopf (zum Beispiel „Großes Objekt, über 20 Wohneinheiten“),
darunter je Spalte Beschriftung und Wert. Die Beschriftung setzt `werkzeuge/layout_anwenden.py` als `data-l` aus der
Kopfzeile der Tabelle. Vorher liefen bis zu sieben Tabellen auf der Preisseite seitlich aus dem Bild (auch auf der
jetzigen Seite). Gilt für `website/` und alle drei Entwürfe.

## Offene Punkte

- Entscheidung des Inhabers: A, B, C oder eine Mischung.
- Grünpflege im wöchentlichen Einsatz: Spalte heißt „pro Einsatz“ (wie bisher). Falls die Beträge Monatspreise sind, Kopfzeile ändern.
- Fotos sind Stockfotos. Mit echten Einsatzfotos würde jeder Entwurf deutlich gewinnen.
