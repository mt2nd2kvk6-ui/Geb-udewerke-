# SEO- und GEO-Bestandsaufnahme, 08.12.2026

Grundlage: OpenSEO (Search Console, Rank Tracker, Site Audit, Lighthouse, Local Grid, Unternehmensprofil, KI-Sichtbarkeit), eigene Prüfskripte im Repository, Lighthouse lokal gegen den Entwicklungsstand.
Search-Console-Zeitraum: 08.11. bis 05.12.2026 (28 Tage).

## Kurzfazit

Technisch steht die Seite gut da: Lighthouse mobil 99 bei der Leistung, 100 in allen anderen Bereichen, keine Linkfehler, Titel und Beschreibungen in der richtigen Länge. Das Problem liegt woanders. Die wichtigste Seite, der Hausmeisterservice, ist bei Google noch nicht im Index. Dazu kommen wenige Links von anderen Seiten (4 verweisende Domains) und ein Google-Profil mit nur 5 Fotos. Für die Markensuche „Gebäudewerke“ stehen wir auf Platz 1, bei den Leistungssuchen meist zwischen Platz 12 und 50.

## Was in diesem Durchgang geändert wurde

- Preisrahmen statt Preisliste: Spannen von „ab“ (alter Preis minus 40 %) bis „bis“ (alter Preis minus 15 %), netto und brutto, Mindestauftragswert 125 € netto bei einmaligen Leistungen, Anfahrt inklusive, Aktion bis 31.03.2027 (20 % unter einem schriftlichen Vergleichsangebot im ersten Vertragsjahr).
- Qualifikationen ohne Namen auf Preisrahmen und Über uns: Meisterbrief im Team, Weiterbildung „Grundlagen der Gebäudetechnik“ (IVD Bildungsinstitut, November 2026).
- Seitentitel ohne Preise. Preisseite neu: „Preise Hausmeisterservice Bruchsal 2026 | Gebäudewerke“, H1 „Preise für Hausmeisterservice, Reinigung und Gartenpflege in Bruchsal“. In der Navigation heißt die Seite weiter „Preisrahmen“.
- Strukturierte Daten: AggregateOffer mit offerCount (Befund aus dem Site Audit), priceRange „ab 67 € netto im Monat“.
- llms.txt mit den neuen Spannen, dem Mindestauftragswert und der Aktion.
- Neues Erscheinungsbild (siehe projekt/design/DESIGN.md).
- Prüfskript preise_pruefen.py versteht jetzt Spannen und meldet die alten Festpreise als Befund.

## Messwerte

### Lighthouse mobil (lokal, 08.12.2026)

| Seite | Leistung | Barrierefreiheit | Best Practices | SEO | LCP |
|---|---|---|---|---|---|
| Startseite | 99 | 100 | 100 | 100 | 2,2 s |
| Hausmeisterservice | 99 | 100 | 100 | 100 | 2,0 s |
| Preisrahmen | 99 | 100 | 100 | 100 | 2,3 s |
| Kontakt | 99 | 100 | 100 | 100 | 2,0 s |
| Ratgeber Laub | 99 | 100 | 100 | 100 | 2,3 s |

CLS überall 0. Kein seitliches Scrollen bei 390 px auf allen Seiten.

### Search Console, stärkste Seiten

| Seite | Klicks | Impressionen | Position |
|---|---|---|---|
| Startseite | 18 | 262 | 6,2 |
| Preise | 3 | 62 | 11,7 |
| Kleinreparaturen | 2 | 56 | 27,3 |
| Ratgeber Gartenpflege im Jahresvertrag | 2 | 34 | 10,8 |
| Gebäudereinigung | 0 | 358 | 20,5 |
| Ratgeber Hecke schneiden | 1 | 369 | 56,8 |
| Entrümpelung | 0 | 274 | 50,5 |
| Ratgeber Streugut entfernen | 0 | 145 | 35,8 |
| Über uns | 1 | 138 | 29,1 |
| Büroreinigung | 0 | 114 | 36,4 |

### Suchanfragen mit Potenzial

| Suchanfrage | Seite bei Google | Position | Impressionen |
|---|---|---|---|
| hausmeisterservice bruchsal | Ratgeber-Übersicht, Karriere | 12,0 / 20,9 | 39 |
| hausmeister bruchsal | Ratgeber-Übersicht, Karriere | 12,2 / 17,7 | 30 |
| gartenpflege bruchsal | Gartenpflege | 16,1 | 11 |
| jahresvertrag gartenpflege | Ratgeber Jahresvertrag | 7,6 | 23 |
| gebäudereinigung bruchsal | Gebäudereinigung | 22,1 | 77 |
| büroreinigung | Büroreinigung | 11,6 | 18 |
| entrümpelung bruchsal | Entrümpelung | 49,5 | 156 |
| haushaltsauflösung bruchsal | Entrümpelung | 50,8 | 78 |
| gebäudewerke | Startseite | 1,3 | 37 |

## Befunde

1. **Hausmeisterservice nicht im Index.** Die URL-Prüfung meldet die Seite als „Google unbekannt“, obwohl sie in der Sitemap steht, einen Canonical auf sich selbst hat und auf index steht. Deshalb zeigt Google für „hausmeisterservice bruchsal“ die Ratgeber-Übersicht und die Karriereseite.
2. **Entrümpelung und Haushaltsauflösung** haben viel Nachfrage (über 270 Impressionen), stehen aber um Platz 50. Hier fehlt es an Gewicht von außen und an Belegen (Fotos, Beispiele aus Bruchsal).
3. **Gebäudereinigung** steht für „gebäudereinigung bruchsal“ auf Platz 22. Die Büroreinigung und die Treppenhausreinigung tauchen für dieselbe Suche weit hinten auf. Das ist kein echtes Kannibalisierungsproblem, die Leistungsseite ist klar die stärkste.
4. **Ratgeber mit bundesweiten Themen** (Hecke schneiden, Streugut) bringen Impressionen, aber kaum Klicks, weil große Portale vorne stehen. Für den Betrieb zählen die lokalen Beiträge mehr.
5. **Google-Unternehmensprofil:** 17 Bewertungen mit 5,0, aber nur 5 Fotos. Im Local Grid liegt der Durchschnitt bei Platz 11,56, mit leicht steigender Tendenz.
6. **KI-Sichtbarkeit (GEO):** 2 Erwähnungen in den beobachteten Antworten. Bei Preisfragen wird Gebäudewerke nicht genannt. Die neuen Preisspannen in FAQ, JSON-LD und llms.txt geben KI-Systemen jetzt zitierbare Zahlen.
7. **Backlinks:** 4 verweisende Domains. Das ist zu wenig, um gegen etablierte Reinigungsfirmen in Bruchsal und Karlsruhe anzukommen.
8. **Google Analytics 4** ist in OpenSEO nicht verbunden, deshalb gibt es keine Zahlen zu Anfragen und Conversions.

## Maßnahmen nach Priorität

### Sofort nach dem Hochladen

- In der Search Console die URL-Prüfung für https://gebaeudewerke.de/hausmeisterservice.html öffnen und „Indexierung beantragen“ klicken. Danach dasselbe für preise.html, winterdienst.html und bueroreinigung.html (neue Titel und Preise).
- Sitemap in der Search Console neu einreichen.
- Geänderte Adressen per IndexNow melden (Bing, Yandex), geht über OpenSEO.

### In den nächsten zwei Wochen

- Unternehmensprofil: mindestens 20 echte Fotos von Einsätzen hochladen (Treppenhaus vorher und nachher, Winterdienst, Grünpflege, Team im Arbeitsoutfit). Keine Stockfotos.
- Im Profil unter „Leistungen“ die Preisrahmen eintragen und die Aktion bis 31.03.2027 als Angebots-Beitrag anlegen.
- Zufriedene Kunden bei der Bewertung bitten, die Leistung und den Ort zu nennen („Treppenhausreinigung in Bruchsal-Heidelsheim“). Das hilft im Local Grid und bei KI-Antworten.
- GA4 mit OpenSEO verbinden, damit Anrufe, WhatsApp-Klicks und Formularanfragen messbar werden.

### Im ersten Quartal 2027

- Lokale Links aufbauen: Branchenbuch der Stadt Bruchsal, Haus & Grund Bruchsal, Handwerkskammer Karlsruhe (falls der Betrieb in der Handwerksrolle steht), Vereine und Sponsoring vor Ort, Lieferanten und Partnerbetriebe.
- Entrümpelungsseite stärken: zwei bis drei echte Beispiele aus Bruchsal mit Fotos und Ablauf, eigener Abschnitt zur Haushaltsauflösung in den Stadtteilen.
- Ratgeber-Schwerpunkt auf lokale Themen legen (Satzungen und Fristen in Bruchsal, Kosten in der Region), weniger bundesweite Themen.
- Seobility-Crawl nach dem 17.12.2026 neu starten, wenn die Credits wieder da sind.

## Zum Meisterbrief

Den Meisterbrief aufzunehmen ergibt Sinn, er ist ein starkes Vertrauenssignal. Er steht jetzt als „Meisterbrief im Team“ auf Preisrahmen, Über uns und in der Beschreibung der Metallarbeiten. Das Wort „Meisterbetrieb“ sollte erst verwendet werden, wenn der Betrieb mit diesem Meister in der Handwerksrolle eingetragen ist. [PRÜFEN: Eintrag in der Handwerksrolle]

## Nachprüfung am Nachmittag (08.12.2026)

- **Hausmeisterservice:** URL-Prüfung weiter „URL ist Google nicht bekannt“. Maßnahme bleibt Priorität 1: Indexierung in der Search Console beantragen.
- **Preisseite:** indexiert, zuletzt gecrawlt am 03.11.2026. Google zeigt also noch die alten Festpreise. Nach dem Hochladen Indexierung beantragen, sonst stehen bis zum nächsten Crawl alte Preise in den Suchergebnissen.
- **Treppenhausreinigung, Entrümpelung:** indexiert (zuletzt gecrawlt 01.11.2026), Navigationspfade und Bewertungssterne als Rich Results erkannt.
- **Google Analytics 4:** In OpenSEO ist weiterhin kein Google-Konto für Analytics verbunden (keine Property sichtbar). Verbinden unter Projekt, Einstellungen, Integrationen.
- **PageSpeed Insights:** Die öffentliche Schnittstelle war am 08.12. ausgelastet (Tageslimit). Gemessen wurde lokal mit Lighthouse 12.8, Ergebnisse für die drei Entwürfe stehen in `projekt/entwuerfe/2026-12/LIESMICH.md`.
- **Entwürfe und SEO:** Alle drei Gestaltungsentwürfe übernehmen Titel, Beschreibungen, Überschriften, Texte und Strukturdaten unverändert aus `website/`. Die Wahl des Entwurfs ändert an der Suchmaschinenoptimierung nichts. Die Startseite hat je nach Entwurf 3.096 bis 3.148 Wörter (Minimum 1.000).

## Nicht erreichbare Quellen

- Seobility: Credits aufgebraucht bis 17.12.2026.
- Ahrefs: Verbindung nicht autorisiert, muss in den Connector-Einstellungen von claude.ai freigegeben werden.
- Windsor.ai: Free-Plan, Datenabruf pausiert (6 Konten verbunden, 1 erlaubt).
- Search Console direkt: Verbindung abgelehnt. Die Zahlen oben stammen aus der Search-Console-Anbindung von OpenSEO.
- Google Analytics 4: in OpenSEO nicht verbunden.
