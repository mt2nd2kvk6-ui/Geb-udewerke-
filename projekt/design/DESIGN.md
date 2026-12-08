# Gestaltung Gebäudewerke, Stand 08.12.2026

Arbeitsnotiz für die Überarbeitung „weniger generisch“. Gilt für alle Seiten in `website/`.

## Worum es geht

Vier Mann aus Hambrücken betreuen Häuser, Büros und Hallen in Bruchsal und im Landkreis Karlsruhe.
Wer die Seite öffnet, ist meist Hausverwalter am Schreibtisch, Eigentümer oder Praxisinhaber.
Die Seite hat eine Aufgabe: Man soll anrufen oder per WhatsApp schreiben.

## Woher die Formen kommen

Aus dem, was im Treppenhaus hängt und was die Kunden von uns in der Hand haben:

- der **Aushang** hinter Glas mit der Nummer des Hausmeisters,
- der **Abreißzettel** am Schwarzen Brett,
- der **Reinigungsplan** mit Datum und Kürzel,
- das **Protokoll** mit Uhrzeit und Befund.

Das Aushangblatt ist das eine auffällige Element. Alles andere bleibt ruhig.

## Farben

| Name | Wert | Einsatz |
|---|---|---|
| Werkblau | #0D2B4F | Schrift der Überschriften, Kontaktblock, Fuß |
| Putzweiß | #FFFFFF | Grundfläche, Aushangblatt |
| Beton | #ECEFF2 | Wechselabschnitte, Seitenkopf der Unterseiten |
| Schiefer | #46505C | Nebentext |
| Signalgelb | #FFC20E | nur als Fläche oder Markierung, immer mit Werkblau als Schrift |
| WhatsApp-Grün | #1C7C47 | nur der WhatsApp-Knopf |

Kein Nachtblau-Verlauf, kein Leuchten, keine Schatten als Dekoration.

## Schrift

- **Fira Sans** 400 und 600 für alles. Fließtext 18 px, Zeilenhöhe 1,6, höchstens 68 Zeichen pro Zeile.
- **Fira Sans Condensed** 600 nur für Ziffern zum Wählen und Ablesen: die große Telefonnummer, die Abreißzettel, Uhrzeiten.
- Ziffern in Preisen und Zeiten tabellarisch.
- Keine Versalien-Beschriftungen, keine Schreibmaschinenschrift, kein einzelnes Wort in Akzentfarbe.
- Lizenz: SIL Open Font License 1.1, Dateien liegen in `website/assets/fonts/`.

## Aufbau

Linksbündig, Inhalt höchstens 1240 px breit.

```
Startseite oben (Desktop)
+-------------------------------------------------------------+
| Logo   Leistungen  Preisrahmen  ...     0163 7221790  [WA]  |
+-------------------------------------------------------------+
| H1 (Ortszeile)                 +-----------------------+    |
| Vom Keller bis zum Gartentor.  | Aushang               |    |
| Ein Satz, was wir tun.         | Ihr Hausmeister ...   |    |
| [Anrufen] [WhatsApp]           | 0163 7221790          |    |
| 5,0 Sterne auf Google          | Mo bis Fr 7 bis 17 Uhr|    |
|                                | |0|0|0|0|0|0|0| Zettel|    |
+-------------------------------------------------------------+
```

- **Kopf** weiß mit Logo, Navigation, Nummer als Text und WhatsApp-Knopf.
- **Unterseiten**: Seitenkopf auf Beton, links H1, Satz und Knöpfe, rechts der Steckbrief „Auf einen Blick“ als Aushangblatt.
- **Leistungen** als Liste mit Zeilen, keine Kacheln.
- **Ablauf** mit Nummern 1 bis 3, weil es eine echte Reihenfolge ist.
- **Kontaktblock** einmal pro Seite, Werkblau, große Nummer.

## Bewegung

- Ein Moment beim Laden der Startseite: Das Aushangblatt legt sich an die Wand.
- Seitenwechsel blenden über (View Transitions), ohne Skript.
- Sonst nur Rückmeldung auf Handlungen: Menü, Fragen aufklappen, Knöpfe, Zettel abreißen.
- Keine Einblendungen beim Scrollen, kein Laufband im Selbstlauf, kein Glanz auf Siegeln.
- `prefers-reduced-motion` schaltet alles ab.

## Formen

Knöpfe und Felder 6 px Radius, Aushangblatt 2 px, Fotos ohne Radius. Linien statt Kästen.

## Gegenprüfung

- Erster Entwurf: schmale fette Schrift für alle Überschriften. Das macht jede Handwerkerseite so.
  Geändert: Condensed nur für Ziffern, Überschriften in normaler Breite, halbfett.
- Erster Entwurf: dunkler Seitenkopf mit Gelb. Sieht aus wie der jetzige Stand und wie jede zweite Vorlage.
  Geändert: heller Kopf, Werkblau nur für Kontaktblock und Fuß.
- Gelb als Hintergrund ganzer Abschnitte wirkt laut. Gelb bleibt Markierung, Abreißzettel und Fokusrahmen.
