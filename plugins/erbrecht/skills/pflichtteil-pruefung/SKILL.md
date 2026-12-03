---
name: pflichtteil-pruefung
description: "Prüft und berechnet Pflichtteil und Pflichtteilsergänzung: Berechtigung und Quote § 2303, Nachlasswert § 2311, Ergänzung mit Abschmelzung § 2325, Auskunft § 2314 BGB. Use when ein Enterbter seinen Pflichtteil geltend macht oder ein Erbe ein Pflichtteilsverlangen abwehren oder beziffern will."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants:
  - claude
  - gemini
  - openai
test: ./test.md
---

# /erbrecht:pflichtteil-pruefung

## Zweck

Der Pflichtteil sichert den nächsten Angehörigen eine Mindestbeteiligung am Nachlass. Er ist kein Erbteil, sondern ein **Geldanspruch** gegen den oder die Erben. Streit entsteht über die Bewertung, über lebzeitige Schenkungen und über die Verjährung. Der Skill prüft Berechtigung, Quote und Berechnung und deckt die oft übersehenen Zusatz- und Ergänzungsansprüche ab.

> **Rechtsstand: Dezember 2026.** §§ 2303–2338 BGB unverändert seit der Erbrechtsreform 2010; keine Änderung anhängig.

## Zuerst klären

Am stärksten bestimmen das Verwandtschaftsverhältnis, der Güterstand und die lebzeitigen Schenkungen das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Stellung des Anspruchstellers:** Abkömmling, Elternteil oder Ehegatte; enterbt, zu gering bedacht oder beschwert (§§ 2305–2307 BGB).
- **Güterstand und Ehegatte:** ändern über § 1371 BGB alle Quoten, auch die der Kinder.
- **Schenkungen der letzten zehn Jahre:** Datum der Leistung, Wert, Empfänger, vorbehaltene Nutzungen.
- **Kenntnisdatum:** Erbfall und beeinträchtigende Verfügung, Beginn der Verjährung.

Hilfreich, aber nicht entscheidend: Nachlassverzeichnis, Verkehrswertgutachten, Verzichtsverträge, Anrechnungsbestimmungen (§ 2315 BGB).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Pflichtteilsberechtigung ([§ 2303 BGB](https://www.gesetze-im-internet.de/bgb/__2303.html))

Pflichtteilsberechtigte sind abschließend:

- **Abkömmlinge** des Erblassers (entferntere nur, soweit nähere weggefallen sind, § 2309 BGB),
- die **Eltern** (nur ohne pflichtteilsberechtigte Abkömmlinge),
- der **Ehegatte** bzw. eingetragene Lebenspartner.

Voraussetzung: Ausschluss von der Erbfolge durch Verfügung von Todes wegen. Geschwister und Lebensgefährten sind **nicht** pflichtteilsberechtigt. Kein Pflichtteil nach Erb- oder Pflichtteilsverzicht (§ 2346 BGB).

### 2. Pflichtteilsquote = halber gesetzlicher Erbteil

Die **Pflichtteilsquote** ist die Hälfte des gesetzlichen Erbteils (§ 2303 Abs. 1 S. 2 BGB):

1. Gesetzlichen Erbteil nach §§ 1924 ff., 1931 BGB bestimmen; Enterbte zählen dabei mit (§ 2310 BGB).
2. Diesen Erbteil halbieren.

**Ehegatte in Zugewinngemeinschaft:**

- Wird er **weder Erbe noch Vermächtnisnehmer**, erhält er den konkreten Zugewinnausgleich und den **kleinen Pflichtteil** aus dem nicht erhöhten Erbteil (§ 1371 Abs. 2 BGB): neben Kindern 1/8.
- Ist er Erbe oder Vermächtnisnehmer, gilt für Zusatzansprüche (§§ 2305, 2307 BGB) der **große Pflichtteil** aus dem erhöhten Erbteil: neben Kindern 1/4.
- Die Pflichtteilsquote der Kinder hängt davon ab, welche Lösung beim Ehegatten greift.

> Beispiel: einziger Sohn, kein Ehegatte. Gesetzlicher Erbteil 1/1, Pflichtteilsquote 1/2.

### 3. Nachlasswert und Bewertungsstichtag ([§ 2311 BGB](https://www.gesetze-im-internet.de/bgb/__2311.html))

- Maßgeblich sind **Bestand und Wert zur Zeit des Erbfalls**, nicht der Wert bei späterer Auseinandersetzung oder Veräußerung (ein zeitnaher Verkaufserlös ist aber starkes Indiz).
- Anzusetzen ist der **Verkehrswert**; Wertbestimmungen des Erblassers sind unbeachtlich (§ 2311 Abs. 2 S. 2 BGB).
- Abzuziehen sind Erblasserschulden und Erbfallschulden wie Beerdigungskosten; nicht abzuziehen sind Vermächtnisse und Auflagen.
- Pflichtteil = **Pflichtteilsquote × bereinigter Nachlasswert**.

### 4. Pflichtteilsergänzung bei Schenkungen ([§ 2325 BGB](https://www.gesetze-im-internet.de/bgb/__2325.html))

Lebzeitige Schenkungen werden dem Nachlass fiktiv hinzugerechnet; der Berechtigte verlangt den Betrag, um den sich sein Pflichtteil dadurch erhöht (**Pflichtteilsergänzung**).

**Abschmelzung** (§ 2325 Abs. 3 BGB): im ersten Jahr vor dem Erbfall voll, in jedem weiteren Jahr um **1/10 weniger**; nach **zehn Jahren** seit Leistung bleibt die Schenkung unberücksichtigt.

| Leistung vor dem Erbfall | berücksichtigter Anteil |
|---|---|
| innerhalb des 1. Jahres | 10/10 |
| innerhalb des 2. Jahres | 9/10 |
| innerhalb des 3. Jahres | 8/10 |
| … | … |
| innerhalb des 10. Jahres | 1/10 |
| mehr als 10 Jahre | 0 |

- **Fristbeginn erst mit Leistung**: Die Frist läuft erst, wenn der Erblasser den Gegenstand wirtschaftlich aus seinem Vermögen ausgegliedert hat. Behält er sich einen umfassenden Nießbrauch vor, beginnt sie nach der Rechtsprechung nicht (BGH, Urt. v. 27.04.1994 – IV ZR 132/93 `[unverifiziert – prüfen]`).
- **Ehegatten-Schenkung**: Frist beginnt nicht vor Auflösung der Ehe (§ 2325 Abs. 3 S. 3 BGB).
- **Bewertung** (§ 2325 Abs. 2 BGB): verbrauchbare Sachen mit dem Wert zur Zeit der Schenkung; sonst **Niederstwertprinzip** zwischen Schenkungs- und Erbfallwert (Schenkungswert inflationsbereinigt).
- Reicht der Nachlass nicht, haftet der **Beschenkte** nach Bereicherungsrecht (§ 2329 BGB).

### 5. Zusatzpflichtteil, Beschränkungen, Vermächtnis ([§§ 2305–2307 BGB](https://www.gesetze-im-internet.de/bgb/__2305.html))

- **Zusatzpflichtteil** (§ 2305 BGB): Erbteil kleiner als die Hälfte des gesetzlichen Erbteils, also Anspruch auf die Differenz.
- **Beschränkter oder beschwerter Erbe** (§ 2306 BGB): Wahlrecht, den Erbteil auszuschlagen und den vollen Pflichtteil zu verlangen. Sechs-Wochen-Frist ab Kenntnis der Beschränkung (`/erbrecht:erbausschlagung`).
- **Vermächtnis** (§ 2307 BGB): ausschlagen und Pflichtteil verlangen oder annehmen und Anrechnung.

### 6. Auskunftsanspruch ([§ 2314 BGB](https://www.gesetze-im-internet.de/bgb/__2314.html))

Der nicht zum Erben berufene Pflichtteilsberechtigte verlangt vom Erben:

- **Auskunft über den Bestand des Nachlasses** durch Verzeichnis nach § 260 BGB, auf Verlangen unter seiner Zuziehung,
- ein **notarielles Nachlassverzeichnis**,
- **Wertermittlung** durch Sachverständige.

Die Auskunft umfasst ergänzungspflichtige Schenkungen. Kosten trägt der Nachlass (§ 2314 Abs. 2 BGB). Prozessual: **Stufenantrag** (Auskunft, eidesstattliche Versicherung, Wertermittlung, Zahlung) nach § 254 ZPO.

### 7. Verjährung ([§ 2332 BGB](https://www.gesetze-im-internet.de/bgb/__2332.html))

- Pflichtteils- und Ergänzungsansprüche gegen den Erben: **Regelverjährung** von drei Jahren ([§ 195 BGB](https://www.gesetze-im-internet.de/bgb/__195.html)) ab Schluss des Jahres, in dem der Berechtigte von Erbfall und beeinträchtigender Verfügung Kenntnis erlangt ([§ 199 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__199.html)); Höchstfrist 30 Jahre ab Erbfall (§ 199 Abs. 3a BGB).
- Anspruch gegen den **Beschenkten** (§ 2329 BGB): Verjährung beginnt mit dem Erbfall, ohne Rücksicht auf Kenntnis (§ 2332 Abs. 1 BGB).
- Deterministisch rechnen: `python -m scripts.legal_calc.cli verjaehrung --entstehung <Erbfall> --kenntnis <Kenntnisdatum>`.

### 8. Pflichtteilsentziehung ([§ 2333 BGB](https://www.gesetze-im-internet.de/bgb/__2333.html))

Der Erblasser kann einem Abkömmling den Pflichtteil **entziehen**, wenn dieser u. a. dem Erblasser oder einer ihm nahestehenden Person nach dem Leben trachtet, sich eines Verbrechens oder schweren vorsätzlichen Vergehens gegen diese Personen schuldig macht, die Unterhaltspflicht böswillig verletzt oder zu mindestens einem Jahr Freiheitsstrafe ohne Bewährung verurteilt wird und die Teilhabe unzumutbar ist. Der **Grund muss in der Verfügung angegeben** sein und bei Errichtung bestehen (§ 2336 BGB); beweispflichtig ist, wer sich auf die Entziehung beruft.

## Ausgabeformat

```
PFLICHTTEIL-PRÜFUNG — <Mandat / Erbfall> — <Datum>
Rechtsstand: Dezember 2026

I.    Pflichtteilsberechtigte § 2303    [Abkömmling / Eltern / Ehegatte — ja / nein]
II.   Gesetzlicher Erbteil               <Quote; Güterstand § 1371, großer/kleiner Pflichtteil>
      Pflichtteilsquote                   <= halber gesetzlicher Erbteil>
III.  Nachlasswert § 2311 (Stichtag Erbfall)
      Aktiva / Passiva:                   <…>
      Bereinigter Nachlasswert:           <EUR>
      Bewertungsstichtag:                 [Erbfall ✓]
IV.   Pflichtteil (Quote × Wert):         <EUR>
V.    Pflichtteilsergänzung § 2325
      Schenkungen < 10 Jahre:             <Liste: Datum der Leistung, Wert, Niederstwert>
      Abschmelzung:                       [n/10 je Schenkung]
      Ergänzungsbetrag:                   <EUR>  (subsidiär § 2329 gegen Beschenkten)
VI.   Zusatzpflichtteil §§ 2305–2307      [anwendbar / nicht]
VII.  Auskunftsanspruch § 2314            [Verzeichnis / notariell / Wertermittlung / Stufenantrag]
VIII. Verjährung § 2332 / §§ 195, 199     [läuft bis … / verjährt]
IX.   Pflichtteilsentziehung / Verzicht § 2333, § 2346  [Grund benannt? / kein Grund]

Gesamtanspruch:  <EUR>
Empfehlung: <Auskunftsstufe / Zahlungsverlangen / Verteidigung des Erben>
```

## Risiken / typische Fehler

- **Pflichtteilsergänzung § 2325 BGB übersehen**: lebzeitige Schenkungen der letzten zehn Jahre erhöhen den Anspruch; Abschmelzung beachten.
- **Fristbeginn trotz Nießbrauchvorbehalt angenommen**: ohne wirtschaftliche Ausgliederung läuft die Zehnjahresfrist nicht.
- **Ehegatten-Schenkung abgeschmolzen**: bei fortbestehender Ehe läuft die Frist nicht.
- **Falscher Bewertungsstichtag**: maßgeblich ist der Erbfall (§ 2311 BGB).
- **Verjährung verpasst**: drei Jahre ab Schluss des Kenntnisjahres; gegen den Beschenkten ab Erbfall.
- **Großer und kleiner Pflichtteil verwechselt**: der enterbte Ehegatte in Zugewinngemeinschaft erhält Zugewinnausgleich plus kleinen Pflichtteil.
- **Zusatzpflichtteil § 2305 BGB nicht geltend gemacht** oder Ausschlagungsfrist nach § 2306 BGB versäumt.
- **Pflichtteilsentziehung ohne Grundangabe** (§ 2336 BGB): unwirksam.

## Quellen

### Statute

- [§ 2303 BGB](https://www.gesetze-im-internet.de/bgb/__2303.html) (Pflichtteilsberechtigte; Höhe)
- [§ 2305 BGB](https://www.gesetze-im-internet.de/bgb/__2305.html), [§ 2306 BGB](https://www.gesetze-im-internet.de/bgb/__2306.html), [§ 2307 BGB](https://www.gesetze-im-internet.de/bgb/__2307.html) (Zusatzpflichtteil, Beschränkungen, Vermächtnis)
- [§ 2311 BGB](https://www.gesetze-im-internet.de/bgb/__2311.html) (Wert des Nachlasses)
- [§ 2314 BGB](https://www.gesetze-im-internet.de/bgb/__2314.html) (Auskunftspflicht des Erben)
- [§ 2325 BGB](https://www.gesetze-im-internet.de/bgb/__2325.html) (Pflichtteilsergänzung bei Schenkungen)
- [§ 2329 BGB](https://www.gesetze-im-internet.de/bgb/__2329.html) (Anspruch gegen den Beschenkten)
- [§ 2332 BGB](https://www.gesetze-im-internet.de/bgb/__2332.html) (Verjährung) i. V. m. [§§ 195, 199 BGB](https://www.gesetze-im-internet.de/bgb/__199.html)
- [§ 2333 BGB](https://www.gesetze-im-internet.de/bgb/__2333.html), [§ 2336 BGB](https://www.gesetze-im-internet.de/bgb/__2336.html) (Pflichtteilsentziehung)
- [§ 1371 BGB](https://www.gesetze-im-internet.de/bgb/__1371.html) (Zugewinnausgleich im Todesfall)

### Rechtsprechung

- BGH, Urt. v. 27.04.1994 – IV ZR 132/93 (kein Fristbeginn bei vorbehaltenem Nießbrauch) `[unverifiziert – prüfen]`
- BGH, Urt. v. 23.05.2012 – IV ZR 250/11, NJW 2012, 2730 (Pflichtteilsergänzung) `[unverifiziert – prüfen]`

### Kommentare

- Lange, in: MüKoBGB, 9. Aufl. 2022, § 2303 Rn. 1 ff.
- Müller-Engels, in: Burandt / Rojahn, Erbrecht, 4. Aufl. 2022, § 2325
- Damrau / Tanck, Praxiskommentar Erbrecht, § 2325 (Abschmelzung)
