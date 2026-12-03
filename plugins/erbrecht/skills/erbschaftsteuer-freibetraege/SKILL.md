---
name: erbschaftsteuer-freibetraege
description: "Berechnet Erbschaft- und Schenkungsteuer: Steuerklassen § 15, Freibeträge §§ 16, 17, Familienheim § 13, Zehnjahreszusammenrechnung § 14, Tarif und Härteausgleich § 19, Anzeige § 30 ErbStG. Use when die Steuerlast eines Erbfalls oder einer Schenkung geschätzt oder geplant werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:erbschaftsteuer-freibetraege

## Zweck

Die meisten Erbfälle bleiben steuerfrei, aber nicht wegen der Höhe, sondern wegen richtig genutzter Freibeträge und Befreiungen. Wer das Familienheim falsch überträgt, Schenkungen der letzten zehn Jahre vergisst oder die Anzeigefrist versäumt, zahlt. Der Skill berechnet die Steuer deterministisch, prüft Befreiungen und zeigt Gestaltungsspielräume für Schenkungen zu Lebzeiten.

> **Rechtsstand: Dezember 2026.** ErbStG in der geltenden Fassung; Freibeträge (§ 16) seit 2009 unverändert. **Anhängig, nicht entschieden:** Verfassungsbeschwerde 1 BvR 804/22 (mündliche Verhandlung BVerfG 13.10.2026) und Normenkontrollantrag Bayerns 1 BvF 1/23 zur Begünstigung des Betriebsvermögens und zu den Freibeträgen `[unverifiziert – prüfen]` (Verfahrensstand aus Sekundärquellen); ein Urteil kann Übergangsregeln auslösen, große Übertragungen vorher prüfen. Ein Gesetz v. 22.06.2026 (BGBl. 2026 I Nr. 192) digitalisiert Anzeigepflichten der Notare und Gerichte, Inkrafttreten gestaffelt `[unverifiziert – prüfen]`.

## Zuerst klären

Am stärksten bestimmen das Verwandtschaftsverhältnis, die Zusammensetzung des Erwerbs und frühere Schenkungen derselben Person das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Verhältnis zum Erblasser oder Schenker:** Ehegatte, Kind, Enkel (Elternteil lebt?), Eltern, Geschwister, Nichten, Lebensgefährte.
- **Erwerb:** Erbteil, Vermächtnis, Pflichtteil (nur geltend gemachter), Lebensversicherung, Familienheim, vermietete Immobilien, Betriebsvermögen; Bewertung nach BewG.
- **Vorschenkungen** derselben Person in den letzten zehn Jahren (§ 14).
- **Abzüge:** Nachlassverbindlichkeiten, Erbfallkosten, Zugewinnausgleich (§ 5), Pflichtteile und Vermächtnisse an Dritte.

Hilfreich, aber nicht entscheidend: Verkehrswertgutachten (§ 198 BewG), Wohnfläche des Familienheims, Versorgungsbezüge des Ehegatten oder der Kinder, Auslandsvermögen (Doppelbesteuerung, § 21).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Steuerklasse ([§ 15 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__15.html)) und Freibetrag ([§ 16 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__16.html))

| Erwerber | Klasse | Freibetrag |
|---|---|---|
| Ehegatte, eingetragener Lebenspartner | I | **500.000 EUR** |
| Kinder, Stiefkinder, Kinder verstorbener Kinder | I | **400.000 EUR** |
| Enkel (Elternteil lebt) | I | 200.000 EUR |
| Urenkel; Eltern und Großeltern bei Erwerb von Todes wegen | I | 100.000 EUR |
| Eltern bei Schenkung, Geschwister, Nichten/Neffen, Stiefeltern, Schwiegerkinder, Schwiegereltern, geschiedener Ehegatte | II | 20.000 EUR |
| Alle übrigen, auch **nichteheliche Lebensgefährten** | III | 20.000 EUR |

**Versorgungsfreibetrag** ([§ 17 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__17.html)): Ehegatte 256.000 EUR, Kinder nach Alter 52.000 bis 10.300 EUR (bis 27 Jahre); gekürzt um den Kapitalwert nicht steuerbarer Versorgungsbezüge (z. B. Hinterbliebenenrente).

### 2. Befreiungen und Abzüge

- **Familienheim** ([§ 13 Abs. 1 Nr. 4b, 4c ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__13.html)): Ehegatte ohne Flächengrenze, Kinder bis **200 qm** Wohnfläche; Selbstnutzung durch den Erblasser (oder zwingende Hinderung), unverzügliche Selbstnutzung durch den Erwerber, **Nachversteuerung bei Aufgabe innerhalb von zehn Jahren** (außer aus zwingenden Gründen). Schenkung des Familienheims unter Ehegatten zu Lebzeiten: Nr. 4a, ohne Behaltensfrist.
- **Hausrat** und andere bewegliche Gegenstände (§ 13 Abs. 1 Nr. 1): Klasse I 41.000 EUR + 12.000 EUR, Klassen II/III 12.000 EUR.
- **Zugewinnausgleich**: fiktive Ausgleichsforderung bei erbrechtlicher Lösung steuerfrei ([§ 5 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__5.html)).
- **Vermietete Wohnimmobilien**: Ansatz mit 90 % ([§ 13d ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__13d.html)).
- **Betriebsvermögen**: Verschonung 85 % oder 100 % nach §§ 13a, 13b ErbStG mit Lohnsummen- und Behaltensregeln; über 26 Mio. EUR Verschonungsbedarfsprüfung (§ 28a); laufende BVerfG-Verfahren beachten.
- **Nachlassverbindlichkeiten** ([§ 10 Abs. 5 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__10.html)): Erblasserschulden, Vermächtnisse, geltend gemachte Pflichtteile; **Erbfallkostenpauschale 15.000 EUR** ohne Nachweis (Nr. 3), insgesamt je Erbfall, bei mehreren Erben anteilig.

### 3. Zehnjahreszusammenrechnung ([§ 14 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__14.html))

Erwerbe von derselben Person innerhalb von zehn Jahren werden zusammengerechnet; der Freibetrag steht in zehn Jahren nur einmal zur Verfügung. Die Steuer auf die Vorerwerbe wird angerechnet. Gestaltung: Schenkungen im Zehnjahresrhythmus, Kettenschenkung nur mit eigener Entscheidungsfreiheit des Zwischenerwerbers.

### 4. Deterministische Berechnung ([§ 19 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__19.html))

```
Steuerpflichtiger Erwerb =
    Bereicherung (Bewertung BewG; § 13d: 90 %; § 13a/b: Verschonung)
  − Befreiungen § 13 (Familienheim, Hausrat)
  − Nachlassverbindlichkeiten / Pauschale 15.000 EUR (§ 10 Abs. 5)
  + Vorerwerbe 10 Jahre (§ 14)
  − Freibetrag § 16 − Versorgungsfreibetrag § 17
  → auf volle 100 EUR abrunden (§ 10 Abs. 1)
Steuer = Erwerb × Satz der Stufe (ganzer Betrag, kein Stufentarif)
  − Steuer auf Vorerwerbe (§ 14)
```

| Erwerb bis einschließlich | Klasse I | Klasse II | Klasse III |
|---|---|---|---|
| 75.000 EUR | 7 % | 15 % | 30 % |
| 300.000 EUR | 11 % | 20 % | 30 % |
| 600.000 EUR | 15 % | 25 % | 30 % |
| 6.000.000 EUR | 19 % | 30 % | 30 % |
| 13.000.000 EUR | 23 % | 35 % | 50 % |
| 26.000.000 EUR | 27 % | 40 % | 50 % |
| darüber | 30 % | 43 % | 50 % |

**Härteausgleich** (§ 19 Abs. 3): Knapp über einer Wertgrenze wird die Mehrsteuer gegenüber der Steuer an der Grenze nur aus der Hälfte (Satz bis 30 %) bzw. drei Vierteln (Satz über 30 %) des übersteigenden Betrags erhoben. Immer prüfen, wenn der Erwerb nahe einer Grenze liegt.

Beispiel: Kind erbt als Alleinerbe 600.000 EUR Geldvermögen, keine Vorerwerbe: 600.000 − 15.000 (Pauschale) − 400.000 = 185.000 EUR × 11 % = **20.350 EUR**; Härteausgleich greift nicht (Steuer an der Grenze 75.000: 5.250 EUR + ½ × 110.000 = 60.250 EUR > 20.350 EUR).

### 5. Verfahren

- **Anzeige** binnen **drei Monaten** nach Kenntnis vom Anfall ([§ 30 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__30.html)); entbehrlich bei eröffneter Verfügung mit unzweifelhaftem Verwandtschaftsverhältnis, nicht aber bei Grundbesitz, Betriebsvermögen, Auslandsvermögen u. a. (Abs. 3).
- **Erklärung** nur auf Aufforderung des Finanzamts, Frist mindestens ein Monat ([§ 31 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__31.html)); bei Testamentsvollstreckung gibt der Vollstrecker ab (Abs. 5).
- **Stundung**: Betriebsvermögen bis sieben Jahre, zu Wohnzwecken genutzter Grundbesitz bis zehn Jahre, soweit die Steuer nur durch Veräußerung aufgebracht werden kann ([§ 28 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__28.html)).
- **Bewertung**: Grundbesitzwert nach BewG; Nachweis eines niedrigeren gemeinen Werts durch Gutachten ([§ 198 BewG](https://www.gesetze-im-internet.de/bewg/__198.html)).

### 6. Gestaltung (Überblick)

Schenkungen zu Lebzeiten im Zehnjahresabstand; Familienheim unter Ehegatten nach § 13 Abs. 1 Nr. 4a schenken; Güterstandsschaukel (Zugewinnausgleich steuerfrei, § 5 Abs. 2) `[unverifiziert – prüfen]` zur Gestaltungssicherheit; Freibetragsvermächtnis beim Berliner Testament (`/erbrecht:testamentsgestaltung-berliner-testament`); Nießbrauchsvorbehalt mindert die Bereicherung.

## Ausgabeformat

```
ERBSCHAFTSTEUER — <Erblasser/Schenker> → <Erwerber> — <Datum>
Rechtsstand: Dezember 2026 (BVerfG 1 BvR 804/22, 1 BvF 1/23 anhängig)

I.    Steuerklasse § 15              <I / II / III>
II.   Bereicherung                   <Position | Wert | Bewertungsnorm>
III.  Befreiungen                    Familienheim § 13 Nr. 4b/4c: <…> · Hausrat: <…> · § 13d: <…>
IV.   Abzüge                         Verbindlichkeiten <…> · Pauschale 15.000 · Pflichtteile <…>
V.    Vorerwerbe § 14                <Datum, Betrag>
VI.   Freibeträge                    § 16: <…> · § 17: <…>
VII.  Steuerpflichtiger Erwerb       <EUR, abgerundet>
VIII. Steuer § 19                    <Satz> → <EUR> · Härteausgleich: [ja / nein] · Anrechnung § 14: <…>
IX.   Fristen                        Anzeige § 30 bis <Datum> · Erklärung § 31 · Stundung § 28
X.    Gestaltungshinweise            <…>
```

## Risiken / typische Fehler

- **Vorschenkungen vergessen**: Freibetrag in zehn Jahren nur einmal (§ 14 ErbStG).
- **Familienheim** an Kinder über 200 qm voll befreit angenommen oder **Auszug innerhalb von zehn Jahren** nicht bedacht: Nachversteuerung.
- **Stufentarif angenommen**: Der Satz gilt für den ganzen Erwerb; nur der Härteausgleich mildert.
- **Anzeigepflicht übersehen** bei Grundbesitz trotz notariellem Testament.
- **Lebensgefährte wie Ehegatte behandelt**: Klasse III, 20.000 EUR Freibetrag.
- **Nicht geltend gemachter Pflichtteil** als Erwerb versteuert (erst mit Geltendmachung, § 3 Abs. 1 Nr. 1, § 9 Abs. 1 Nr. 1 b ErbStG).
- **BVerfG-Entscheidung als gefallen dargestellt**: am 03.12.2026 anhängig.
- **Versorgungsfreibetrag ungekürzt** angesetzt.

## Quellen

### Statute

- [§ 3 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__3.html), [§ 5 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__5.html), [§ 9 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__9.html), [§ 10 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__10.html), [§ 13 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__13.html), [§ 13d ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__13d.html), [§ 14 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__14.html)
- [§ 15 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__15.html), [§ 16 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__16.html), [§ 17 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__17.html), [§ 19 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__19.html), [§ 28 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__28.html), [§ 30 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__30.html), [§ 31 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__31.html)
- [§ 198 BewG](https://www.gesetze-im-internet.de/bewg/__198.html)

### Rechtsprechung (anhängig)

- BVerfG – 1 BvR 804/22 (Verfassungsbeschwerde, Erbschaftsteuer) `[unverifiziert – prüfen]` Verfahrensstand
- BVerfG – 1 BvF 1/23 (abstrakte Normenkontrolle Bayern) `[unverifiziert – prüfen]` Verfahrensstand

### Kommentare

- Troll / Gebel / Jülicher / Gottschalk, ErbStG
- Meincke / Hannes / Holtz, ErbStG
