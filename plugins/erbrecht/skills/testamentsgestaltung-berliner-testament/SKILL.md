---
name: testamentsgestaltung-berliner-testament
description: "Gestaltet Testamente und Erbverträge, vor allem das Berliner Testament: Einheits- oder Trennungslösung § 2269, Bindung §§ 2270, 2271, Pflichtteilsstraf- und Wiederverheiratungsklausel, Erbvertrag § 2276 BGB. Use when ein Testament entworfen oder ein bestehendes geändert werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:testamentsgestaltung-berliner-testament

## Zweck

Das Berliner Testament ist die häufigste Verfügung von Ehegatten und zugleich die häufigste Fehlerquelle: Es bindet den Überlebenden oft stärker als gewollt, verschenkt die Freibeträge der Kinder beim ersten Erbfall und provoziert Pflichtteilsforderungen. Der Skill führt von den Zielen der Mandanten zur passenden Gestaltung, formuliert die Kernklauseln und prüft Bindung, Pflichtteils- und Steuerfolgen. Prüfung bestehender Testamente: `/erbrecht:testament-pruefung`.

> **Rechtsstand: Dezember 2026.** §§ 2265 ff., 2274 ff. BGB unverändert. Erbschaftsteuer: Freibeträge nach § 16 ErbStG unverändert; Verfahren beim BVerfG zur Verschonung von Betriebsvermögen (1 BvR 804/22; 1 BvF 1/23) am 03.12.2026 nicht entschieden `[unverifiziert – prüfen]` (`/erbrecht:erbschaftsteuer-freibetraege`). Notarielle Testamente werden im Zentralen Testamentsregister registriert (§ 34a BeurkG).

## Zuerst klären

Am stärksten bestimmen Familienstand, Kinder (auch aus früheren Beziehungen), Vermögenshöhe und der gewünschte Spielraum des Überlebenden das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Familienstand und Güterstand:** gemeinschaftliches Testament nur für Ehegatten (§ 2265 BGB); nichteheliche Partner: Erbvertrag oder Einzeltestamente.
- **Kinder:** gemeinsame, einseitige, minderjährige, behinderte (Sozialhilferegress), verschuldete; Enkel.
- **Vermögen:** Höhe pro Ehegatte, Immobilien (Familienheim), Unternehmen, Auslandsvermögen; erwarteter Steuerbedarf.
- **Ziele:** Absicherung des Überlebenden, Gleichbehandlung der Kinder, Änderbarkeit nach dem ersten Erbfall, Wiederheirat.

Hilfreich, aber nicht entscheidend: bestehende Verfügungen und Erbverträge, lebzeitige Zuwendungen, Gesellschaftsverträge (Nachfolgeklauseln), Staatsangehörigkeit und gewöhnlicher Aufenthalt (EuErbVO).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Form wählen

| Form | Norm | Bindung | Kosten / Nachweis |
|---|---|---|---|
| Eigenhändiges Einzeltestament | § 2247 BGB | keine | kostenlos; Erbschein meist nötig |
| Gemeinschaftliches eigenhändiges Testament | [§ 2267 BGB](https://www.gesetze-im-internet.de/bgb/__2267.html): einer schreibt, beide unterschreiben | wechselbezügliche Verfügungen | Erbschein meist nötig |
| Notarielles Testament | §§ 2231 f. BGB | wie oben | Notarkosten; ersetzt oft den Erbschein (§ 35 GBO) |
| Erbvertrag | [§ 2276 BGB](https://www.gesetze-im-internet.de/bgb/__2276.html): notariell, gleichzeitige Anwesenheit | vertragsmäßige Verfügungen sofort bindend | auch für Nichtverheiratete |

Eigenhändige Testamente in **amtliche Verwahrung** geben (§ 2248 BGB), damit sie gefunden werden.

### 2. Einheits- oder Trennungslösung ([§ 2269 BGB](https://www.gesetze-im-internet.de/bgb/__2269.html))

| | Einheitslösung (Regel des § 2269) | Trennungslösung |
|---|---|---|
| Überlebender | Vollerbe | **Vorerbe** (befreit, §§ 2136, 2113 ff. BGB) |
| Kinder | Schlusserben des Überlebenden | Nacherben des Erstversterbenden, Erben des Überlebenden |
| Verfügungsfreiheit | frei unter Lebenden (Grenze § 2287 BGB analog) | durch Nacherbenrechte beschränkt |
| Pflichtteil Kinder beim 1. Erbfall | ja (enterbt) | Nacherbe kann nach § 2306 Abs. 2 BGB ausschlagen und Pflichtteil verlangen |
| Erbschaftsteuer | Vermögen des Erstversterbenden wird zweimal besteuert, Kinderfreibeträge beim 1. Erbfall ungenutzt | ebenfalls Doppelbesteuerung: Vorerbe gilt als Erbe, Nacherbe erwirbt vom Vorerben, auf Antrag Steuerklasse nach Verhältnis zum Erblasser (§ 6 ErbStG) |

Im Zweifel gilt die Einheitslösung. Formulierung eindeutig wählen.

### 3. Bindung ([§§ 2270, 2271 BGB](https://www.gesetze-im-internet.de/bgb/__2270.html))

- **Wechselbezüglich** sind Verfügungen, die der eine nicht ohne die des anderen getroffen hätte; im Zweifel bei gegenseitiger Einsetzung und bei Einsetzung von Verwandten des Erstversterbenden durch den Überlebenden (§ 2270 Abs. 2). Nur Erbeinsetzungen, Vermächtnisse, Auflagen, Rechtswahl (Abs. 3).
- **Widerruf zu Lebzeiten** beider nur durch notariell beurkundete Erklärung gegenüber dem anderen (§§ 2271 Abs. 1, 2296 BGB); Zugang der Ausfertigung nötig.
- **Nach dem ersten Erbfall** erlischt das Widerrufsrecht; der Überlebende ist gebunden, außer er schlägt das Zugewendete aus (§ 2271 Abs. 2).
- Lebzeitige Schenkungen des Überlebenden in Beeinträchtigungsabsicht: Herausgabeanspruch der Schlusserben nach § 2287 BGB analog; Verjährung ab Erbfall `[unverifiziert – prüfen]` für die Analogie.
- **Gestaltung**: Wechselbezüglichkeit ausdrücklich regeln; **Änderungsvorbehalt** (Freistellungsklausel) für den Überlebenden, z. B. Verteilung unter gemeinsamen Abkömmlingen.

### 4. Kernklauseln

- **Pflichtteilsstrafklausel**: Verlangt ein Kind nach dem ersten Erbfall den Pflichtteil gegen den Willen des Überlebenden, ist es auch Schlusserbe nicht (automatische Enterbung mit Erstreckung auf Abkömmlinge regeln). Variante **Jastrowsche Klausel**: zusätzlich Vermächtnis an die nicht fordernden Kinder aus dem Nachlass des Erstversterbenden, fällig beim Tod des Überlebenden.
- **Wiederverheiratungsklausel**: bei Wiederheirat Herausgabe an die Kinder oder Vermächtnis; macht den Überlebenden bei Einheitslösung zum auflösend bedingten Vollerben und aufschiebend bedingten Vorerben; Formulierung sorgfältig prüfen.
- **Freibetragsvermächtnis**: Geldvermächtnis an die Kinder in Höhe ihres Freibetrags (§ 16 ErbStG, 400.000 EUR je Kind und Elternteil), ggf. gestundet bis zum Tod des Überlebenden, um die Kinderfreibeträge beim ersten Erbfall zu nutzen `[unverifiziert – prüfen]` zur steuerlichen Abzugsfähigkeit gestundeter Vermächtnisse.
- **Ersatzerben** für vorverstorbene Schlusserben (sonst Auslegung nach § 2069 BGB) und für gleichzeitiges Versterben.
- **Testamentsvollstreckung** für minderjährige oder schutzbedürftige Erben (`/erbrecht:testamentsvollstreckung`).
- **Behindertentestament** (Vor- und Nacherbschaft plus Dauertestamentsvollstreckung) und **Bedürftigentestament** gegen Sozialhilfe- und Gläubigerzugriff.

### 5. Pflichtteil und Steuer mitdenken

- Pflichtteilsberechtigte (Kinder, Eltern, Ehegatte) können sich durch Gestaltung nicht entziehen lassen; Pflichtteilsverzicht nur notariell (§§ 2346, 2348 BGB). Pflichtteilsberechnung: `/erbrecht:pflichtteil-pruefung`.
- Steuer: Steuerklasse im Fall des § 2269 auf Antrag nach dem Verhältnis zum Erstversterbenden, soweit dessen Vermögen beim Tod des Überlebenden noch vorhanden ist ([§ 15 Abs. 3 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__15.html)).
- Familienheim: Steuerfreiheit nach § 13 Abs. 1 Nr. 4b/4c ErbStG nur bei zehnjähriger Selbstnutzung durch den Erwerber.

### 6. Scheidung und Auflösung

Ein gemeinschaftliches Testament wird mit Auflösung der Ehe unwirksam, auch schon bei Vorliegen der Scheidungsvoraussetzungen und gestelltem oder zugestimmtem Scheidungsantrag, soweit nicht anzunehmen ist, dass es auch für diesen Fall gelten soll ([§§ 2268, 2077 BGB](https://www.gesetze-im-internet.de/bgb/__2268.html)). Ausdrückliche Regelung empfohlen.

## Ausgabeformat

```
TESTAMENTSGESTALTUNG — <Mandanten> — <Datum>
Rechtsstand: Dezember 2026

I.    Ausgangslage                  Familienstand · Kinder · Vermögen je Ehegatte · Ziele
II.   Form                          [eigenhändig gemeinschaftlich / notariell / Erbvertrag] · Verwahrung
III.  Grundmodell                   [Einheitslösung / Trennungslösung / Einzeltestamente] — Begründung
IV.   Bindung                       wechselbezüglich: <…> · Änderungsvorbehalt: <…>
V.    Klauseln                      Pflichtteilsstraf- / Jastrow · Wiederheirat · Ersatzerben · TV · Freibetragsvermächtnis
VI.   Pflichtteilsrisiko            <Berechtigte, Quote, Wert>
VII.  Erbschaftsteuer               1. Erbfall: <…> · 2. Erbfall: <…> · Ersparnis durch Gestaltung: <…>
VIII. Entwurf                       <Klauseltext>

Hinweis: Entwurf ersetzt keine notarielle Beratung, wenn Bindung, Unternehmen oder Auslandsbezug betroffen sind.
```

## Risiken / typische Fehler

- **Ungewollte Bindung** des Überlebenden ohne Änderungsvorbehalt: nach dem ersten Erbfall keine Anpassung mehr.
- **Einheits- und Trennungslösung unklar** formuliert: Auslegungsstreit.
- **Kinderfreibeträge beim ersten Erbfall verschenkt**: vermeidbare Erbschaftsteuer bei großen Vermögen.
- **Pflichtteilsstrafklausel ohne Regelung für Abkömmlinge** des fordernden Kindes.
- **Gemeinschaftliches Testament nichtehelicher Partner**: als solches unwirksam (§ 2265 BGB); Erbvertrag wählen.
- **Widerruf per Einschreiben** statt notarieller Erklärung (§ 2296 BGB).
- **Scheidungsfall nicht geregelt** (§ 2268 BGB).
- **Behindertes oder überschuldetes Kind** ohne Schutzgestaltung: Sozialhilfe- oder Gläubigerzugriff.

## Quellen

### Statute

- [§ 2247 BGB](https://www.gesetze-im-internet.de/bgb/__2247.html), [§ 2248 BGB](https://www.gesetze-im-internet.de/bgb/__2248.html), [§ 2265 BGB](https://www.gesetze-im-internet.de/bgb/__2265.html), [§ 2267 BGB](https://www.gesetze-im-internet.de/bgb/__2267.html), [§ 2268 BGB](https://www.gesetze-im-internet.de/bgb/__2268.html), [§ 2269 BGB](https://www.gesetze-im-internet.de/bgb/__2269.html)
- [§ 2270 BGB](https://www.gesetze-im-internet.de/bgb/__2270.html), [§ 2271 BGB](https://www.gesetze-im-internet.de/bgb/__2271.html), [§ 2287 BGB](https://www.gesetze-im-internet.de/bgb/__2287.html), [§ 2296 BGB](https://www.gesetze-im-internet.de/bgb/__2296.html)
- [§ 2276 BGB](https://www.gesetze-im-internet.de/bgb/__2276.html), [§ 2278 BGB](https://www.gesetze-im-internet.de/bgb/__2278.html), [§ 2289 BGB](https://www.gesetze-im-internet.de/bgb/__2289.html) (Erbvertrag)
- [§ 2069 BGB](https://www.gesetze-im-internet.de/bgb/__2069.html), [§ 2077 BGB](https://www.gesetze-im-internet.de/bgb/__2077.html), [§ 2306 BGB](https://www.gesetze-im-internet.de/bgb/__2306.html), [§ 2346 BGB](https://www.gesetze-im-internet.de/bgb/__2346.html), [§ 2348 BGB](https://www.gesetze-im-internet.de/bgb/__2348.html)
- [§ 6 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__6.html), [§ 15 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__15.html), [§ 16 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__16.html)
- [§ 34a BeurkG](https://www.gesetze-im-internet.de/beurkg/__34a.html)

### Kommentare

- Musielak, in: MüKoBGB, §§ 2265 ff. `[unverifiziert – prüfen]`
- Nieder / Kössinger, Handbuch der Testamentsgestaltung
