---
name: kindesunterhalt
description: "Berechnet Kindesunterhalt nach §§ 1601 ff. BGB: Mindestunterhalt § 1612a, Einstufung in die Düsseldorfer Tabelle, Kindergeldanrechnung § 1612b, Selbstbehalt § 1603, Mangelfall § 1609 BGB. Use when Unterhalt für ein minderjähriges oder privilegiert volljähriges Kind zu berechnen oder zu prüfen ist."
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

# /familienrecht:kindesunterhalt

## Zweck

Kindesunterhalt ist der wirtschaftlich folgenreichste Dauerstreit nach Trennung und Scheidung. Fehler bei der Einstufung in die Düsseldorfer Tabelle, bei der Kindergeldanrechnung oder beim Selbstbehalt summieren sich über Jahre zu vier- bis fünfstelligen Beträgen. Der Skill prüft den Anspruch dem Grunde nach, beziffert die Höhe und rechnet Mangelfall und Rangfolge durch.

> **Rechtsstand: Dezember 2026.** Mindestunterhalt ab 01.01.2026 nach § 1 MinUhV: **486 / 558 / 653 EUR** (1./2./3. Altersstufe). Kindergeld **259 EUR** (§ 66 Abs. 1 EStG). Düsseldorfer Tabelle 2026: 15 Einkommensgruppen, erste bis 2.100 EUR, letzte bis 11.200 EUR; Selbstbehalte unverändert. Die MinUhV nennt keine Beträge für 2027; Mindestunterhalt und Tabelle 2027 standen am 03.12.2026 noch nicht fest. Eine Unterhaltsreform zum (asymmetrischen) Wechselmodell liegt nicht als Gesetzentwurf vor.

## Zuerst klären

Am stärksten bestimmen das bereinigte Einkommen des Barpflichtigen und das Betreuungsmodell das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Alter des Kindes und Status:** bestimmt Altersstufe, Mindestunterhalt und ob der notwendige Selbstbehalt gilt (minderjährig oder privilegiert volljährig).
- **Betreuungsmodell:** Residenzmodell (einer betreut, einer zahlt) oder echtes Wechselmodell (beide barunterhaltspflichtig).
- **Bereinigtes Nettoeinkommen des Barpflichtigen:** Einstufung in die Einkommensgruppe; berufsbedingte Aufwendungen und berücksichtigungsfähige Schulden abziehen.
- **Weitere Unterhaltsberechtigte:** Höher- oder Herabstufung und Mangelfall (§ 1609 BGB).

Hilfreich, aber nicht entscheidend: wer das Kindergeld bezieht, Mehrbedarf (Kita, Krankheit), Sonderbedarf, Datum des ersten Auskunftsverlangens.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Unterhaltsanspruch dem Grunde nach (§§ 1601, 1602 BGB)

Verwandte in gerader Linie schulden einander Unterhalt ([§ 1601 BGB](https://www.gesetze-im-internet.de/bgb/__1601.html)). Das minderjährige Kind ist bedürftig, soweit es seinen Unterhalt nicht aus eigenen Einkünften oder Vermögenserträgen decken kann ([§ 1602 BGB](https://www.gesetze-im-internet.de/bgb/__1602.html)); den Stamm seines Vermögens muss es anders als ein volljähriges Kind nicht einsetzen (§ 1602 Abs. 2 BGB).

Privilegiert volljährige Kinder (bis 21 Jahre, im Haushalt eines Elternteils, allgemeine Schulausbildung, § 1603 Abs. 2 S. 2 BGB) stehen den minderjährigen weitgehend gleich.

### 2. Bar- vs. Betreuungsunterhalt (§ 1606 Abs. 3 BGB)

Im Residenzmodell erfüllt der betreuende Elternteil seine Unterhaltspflicht **in der Regel durch Pflege und Erziehung** (Betreuungsunterhalt, [§ 1606 Abs. 3 S. 2 BGB](https://www.gesetze-im-internet.de/bgb/__1606.html)). Der andere schuldet **Barunterhalt** in Geld. Bar- und Betreuungsunterhalt sind gleichwertig.

Im echten Wechselmodell (annähernd hälftige Betreuung) haften beide Eltern für den Barbedarf anteilig nach ihren Einkommen; der Bedarf richtet sich nach dem zusammengerechneten Einkommen, Mehrkosten des Wechselmodells kommen hinzu (BGH, Beschl. v. 11.01.2017 – XII ZB 565/15 `[unverifiziert – prüfen]`). Ein erweiterter Umgang unterhalb der Hälfte ändert nach geltendem Recht nichts an der alleinigen Barunterhaltspflicht; er kann allenfalls eine Herabstufung rechtfertigen.

### 3. Mindestunterhalt und Einstufung Düsseldorfer Tabelle (§ 1612a BGB)

Der Mindestunterhalt richtet sich nach dem steuerfrei zu stellenden sächlichen Existenzminimum ([§ 1612a BGB](https://www.gesetze-im-internet.de/bgb/__1612a.html)) und wird durch die Mindestunterhaltsverordnung festgesetzt:

| Altersstufe | Alter | Anteil | Mindestunterhalt ab 01.01.2026 | Zahlbetrag (− 129,50 EUR) |
|---|---|---|---|---|
| 1. Stufe | 0–5 Jahre | 87 % | 486 EUR | 356,50 EUR |
| 2. Stufe | 6–11 Jahre | 100 % | 558 EUR | 428,50 EUR |
| 3. Stufe | 12–17 Jahre | 117 % | 653 EUR | 523,50 EUR |

Quelle der Beträge: [§ 1 MinUhV](https://www.gesetze-im-internet.de/minuhv/__1.html). Die höhere Altersstufe gilt ab Beginn des Monats, in dem das Kind das maßgebliche Alter vollendet (§ 1612a Abs. 3 BGB).

Die **Düsseldorfer Tabelle** ist eine **Leitlinie der Oberlandesgerichte (kein Gesetz)**, aber ein allgemein anerkanntes Hilfsmittel zur Bemessung des angemessenen Unterhalts nach § 1610 BGB (BGH, Beschl. v. 20.09.2023 – [XII ZB 177/22](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=20.09.2023&Aktenzeichen=XII%20ZB%20177/22), Rn. 33, zitiert in der Pressemitteilung des OLG Düsseldorf, [justiz.nrw](https://www.justiz.nrw/node/6822)). Einstufung:

1. **Einkommensgruppe** nach bereinigtem Netto des Barpflichtigen. Gruppe 1 reicht bis 2.100 EUR und entspricht dem Mindestunterhalt; bis zur 5. Gruppe steigt der Bedarf um je 5 %, danach um je 8 % des Mindestunterhalts. Über 11.200 EUR konkrete Bedarfsdarlegung.
2. Die Tabelle unterstellt **zwei Unterhaltsberechtigte**; bei nur einem Berechtigten kommt eine Höherstufung, bei mehr eine Herabstufung in Betracht.
3. **Volljährige** im Haushalt eines Elternteils: Gruppe 1 = 125 % des Mindestbedarfs der 2. Altersstufe; Studierende mit eigenem Haushalt: 990 EUR einschließlich 440 EUR Warmmiete.

### 4. Kindergeldanrechnung (§ 1612b BGB)

Das Kindergeld mindert den Barbedarf ([§ 1612b BGB](https://www.gesetze-im-internet.de/bgb/__1612b.html)):

- **Halbes Kindergeld** (2026: 129,50 EUR), wenn ein Elternteil durch Betreuung leistet (§ 1606 Abs. 3 S. 2 BGB), also beim minderjährigen Kind im Residenzmodell.
- **Volles Kindergeld** (2026: 259 EUR) in allen übrigen Fällen, vor allem beim volljährigen Kind.

```
Zahlbetrag = Tabellenbetrag − (halbes bzw. volles Kindergeld)
```

### 5. Leistungsfähigkeit, gesteigerte Erwerbsobliegenheit, Selbstbehalt (§ 1603 BGB)

Unterhalt schuldet nur, wer ohne Gefährdung seines eigenen angemessenen Unterhalts leisten kann ([§ 1603 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__1603.html)).

Gegenüber **minderjährigen und privilegiert volljährigen Kindern** gilt die **gesteigerte Verpflichtung** (§ 1603 Abs. 2 BGB): alle verfügbaren Mittel gleichmäßig für sich und das Kind einsetzen, **gesteigerte Erwerbsobliegenheit** (Vollzeit, ggf. Nebentätigkeit oder Ortswechsel; sonst fiktives Einkommen).

Selbstbehalte nach Düsseldorfer Tabelle 2026 (unverändert seit 2025):

| Gegenüber | erwerbstätig | nicht erwerbstätig |
|---|---|---|
| minderjährigen / privilegiert volljährigen Kindern (notwendiger Selbstbehalt) | 1.450 EUR | 1.200 EUR |
| sonstigen volljährigen Kindern (angemessener Selbstbehalt) | mind. 1.750 EUR | mind. 1.750 EUR |

Im notwendigen Selbstbehalt sind bis 520 EUR Warmmiete enthalten; höhere, nicht unangemessene Wohnkosten erhöhen ihn.

### 6. Rangfolge und Mangelfall (§ 1609 BGB)

Reicht das Einkommen nicht für alle, gilt [§ 1609 BGB](https://www.gesetze-im-internet.de/bgb/__1609.html):

1. minderjährige und privilegiert volljährige Kinder
2. betreuende Elternteile, Ehegatten bei langer Ehe
3. sonstige (geschiedene) Ehegatten
4. übrige volljährige Kinder
5. Enkel, 6. Eltern, 7. weitere Verwandte

Im **Mangelfall** wird die Masse oberhalb des notwendigen Selbstbehalts im Verhältnis der Einsatzbeträge (Zahlbeträge nach Kindergeldabzug) auf die Erstrangigen verteilt; Nachrangige gehen leer aus (Düsseldorfer Tabelle, Teil C).

### 7. Rückstand und Titel

Unterhalt für die Vergangenheit nur ab Auskunftsverlangen, Verzug oder Rechtshängigkeit ([§ 1613 BGB](https://www.gesetze-im-internet.de/bgb/__1613.html)). Den Titel **dynamisch** als Prozentsatz des Mindestunterhalts der jeweiligen Altersstufe fassen (§ 1612a BGB), damit er Altersstufen- und Verordnungsänderungen automatisch folgt. Für minderjährige Kinder steht das vereinfachte Verfahren (§§ 249 ff. FamFG) bis zum 1,2-fachen Mindestunterhalt zur Verfügung.

### 8. Ergebnis

Zahlbetrag beziffern (Tabellenbetrag minus Kindergeldanteil), Selbstbehalt gegenrechnen, Rang und Mangelfall berücksichtigen, Mehr- und Sonderbedarf gesondert ausweisen.

## Ausgabeformat

```
KINDESUNTERHALT-BERECHNUNG — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 · Düsseldorfer Tabelle 2026 · MinUhV

I.    Anspruch dem Grunde nach
      Verwandtschaft gerade Linie:    § 1601 BGB  [ja]
      Bedürftigkeit Kind:             § 1602 BGB  [ja / minderjährig]
      Status:                         [minderjährig / privilegiert volljährig / volljährig]
II.   Bar- vs. Betreuungsunterhalt
      Betreuungsunterhalt (§ 1606 Abs. 3): <Elternteil>
      Barunterhalt schuldet:          <Elternteil>
      Modell:                         [Residenz / Wechsel]
III.  Einstufung Düsseldorfer Tabelle  [Leitlinie, kein Gesetz]
      Bereinigtes Netto:              <EUR>
      Einkommensgruppe:               <1–15> (Höher-/Herabstufung: <…>)
      Altersstufe (§ 1612a):          <1 / 2 / 3 / volljährig>
      Mindestunterhalt der Stufe:     <486 / 558 / 653 EUR>
      Tabellenbetrag:                 <EUR>
IV.   Kindergeldanrechnung § 1612b
      Kindergeld 259 EUR, Anrechnung: [halb 129,50 / voll 259]
      Zahlbetrag:                     <EUR>
V.    Leistungsfähigkeit § 1603
      Selbstbehalt:                   [1.450 / 1.200 / 1.750 EUR]
      Gesteigerte Erwerbsobliegenheit: [geprüft]
      Leistungsfähig:                 [ja / Mangelfall]
VI.   Rang / Mangelfall § 1609
      Weitere Berechtigte:            <…>
      Verteilung:                     [voll / quotal]
VII.  Ergebnis
      Monatlicher Barunterhalt:       <EUR>
      Titel:                          <…> % des Mindestunterhalts, dynamisch
      Sonder-/Mehrbedarf:             <…>
```

## Risiken / typische Fehler

- **Falsche Altersstufe**: der Stufenwechsel tritt mit Beginn des Geburtstagsmonats ein (§ 1612a Abs. 3 BGB).
- **Kindergeldanrechnung falsch**: beim minderjährigen Kind im Residenzmodell nur das **halbe** Kindergeld (§ 1612b BGB).
- **Selbstbehalt verwechselt**: gegenüber Minderjährigen gilt der **notwendige** Selbstbehalt (§ 1603 Abs. 2 BGB), nicht der angemessene.
- **Mindestunterhalt unterschritten** ohne Prüfung fiktiven Einkommens: die gesteigerte Erwerbsobliegenheit trifft den Pflichtigen voll.
- **Düsseldorfer Tabelle als Gesetz behandelt**: sie ist OLG-Leitlinie; die Beträge 2027 standen am 03.12.2026 noch nicht fest.
- **Mangelfall / Rangfolge nicht geprüft**: Erstrangige Kinder gehen vor (§ 1609 BGB).
- **Statischer Titel**: ohne Dynamisierung muss bei jedem Stufenwechsel abgeändert werden.
- **Wechselmodell-Reform als geltendes Recht dargestellt**: es gibt keinen Gesetzentwurf.

## Quellen

### Statute

- [§ 1601 BGB](https://www.gesetze-im-internet.de/bgb/__1601.html) (Unterhaltsverpflichtete)
- [§ 1602 BGB](https://www.gesetze-im-internet.de/bgb/__1602.html) (Bedürftigkeit)
- [§ 1603 BGB](https://www.gesetze-im-internet.de/bgb/__1603.html) (Leistungsfähigkeit, gesteigerte Verpflichtung)
- [§ 1606 BGB](https://www.gesetze-im-internet.de/bgb/__1606.html) (Rangverhältnisse; Betreuungsunterhalt Abs. 3 S. 2)
- [§ 1609 BGB](https://www.gesetze-im-internet.de/bgb/__1609.html) (Rangfolge, Mangelfall)
- [§ 1612a BGB](https://www.gesetze-im-internet.de/bgb/__1612a.html) (Mindestunterhalt, Altersstufen)
- [§ 1612b BGB](https://www.gesetze-im-internet.de/bgb/__1612b.html) (Deckung des Barbedarfs durch Kindergeld)
- [§ 1613 BGB](https://www.gesetze-im-internet.de/bgb/__1613.html) (Unterhalt für die Vergangenheit)
- [§ 1 MinUhV](https://www.gesetze-im-internet.de/minuhv/__1.html) (Mindestunterhalt 2025/2026)
- [§ 66 EStG](https://www.gesetze-im-internet.de/estg/__66.html) (Kindergeld 259 EUR)
- [§§ 249 ff. FamFG](https://www.gesetze-im-internet.de/famfg/__249.html) (vereinfachtes Verfahren)

### Leitlinien (kein Gesetz)

- Düsseldorfer Tabelle, Stand 01.01.2026, mit Pressemitteilung des OLG Düsseldorf v. 02.12.2025, [justiz.nrw](https://www.justiz.nrw/node/6822)
- Unterhaltsrechtliche Leitlinien der jeweiligen OLG

### Rechtsprechung

- BGH, Beschl. v. 20.09.2023 – [XII ZB 177/22](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=20.09.2023&Aktenzeichen=XII%20ZB%20177/22), Rn. 33 (Düsseldorfer Tabelle als Hilfsmittel), zitiert nach [justiz.nrw](https://www.justiz.nrw/node/6822)
- BGH, Beschl. v. 11.01.2017 – XII ZB 565/15 (Barunterhalt im Wechselmodell) `[unverifiziert – prüfen]`

### Kommentare

- Born, in: MüKoBGB, 9. Aufl. 2024, §§ 1601 ff.
- Wendl / Dose, Das Unterhaltsrecht in der familienrichterlichen Praxis
