---
name: scheidung-zugewinnausgleich
description: "Scheidung im gesetzlichen Güterstand mit Berechnung des Zugewinnausgleichs §§ 1372 ff. BGB: Anfangs- und Endvermögen, illoyale Verfügungen § 1375 Abs. 2, Auskunft § 1379, vorzeitiger Ausgleich § 1385 BGB. Use when eine Scheidung mit Zugewinnausgleich vorbereitet, berechnet oder abgewehrt wird."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:scheidung-zugewinnausgleich

## Zweck

Der Zugewinnausgleich ist im gesetzlichen Güterstand der zentrale wirtschaftliche Effekt der Scheidung. Falsche Stichtage, übersehene illoyale Verfügungen, vergessene Indexierung des Anfangsvermögens oder die Höchstgrenze verschieben das Ergebnis schnell um fünfstellige Beträge. Der Skill ordnet das Scheidungsverfahren, rechnet den Ausgleich und zeigt Angriffs- und Verteidigungslinien.

> **Rechtsstand: Dezember 2026.** Keine Änderung der §§ 1363–1390 BGB anhängig. Versorgungsausgleich und Eheverträge: eigene Skills `/familienrecht:versorgungsausgleich` und `/familienrecht:ehevertrag-scheidungsfolgen`.

## Zuerst klären

Am stärksten bestimmen die Stichtage und die Vermögensaufstellungen beider Ehegatten das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Güterstand und Ehevertrag:** ohne Zugewinngemeinschaft kein Ausgleich; ein modifizierter Güterstand ändert die Rechnung.
- **Datum der Eheschließung, der Trennung und der Zustellung des Scheidungsantrags:** Anfangsvermögen, Trennungsvermögen (§ 1379 Abs. 1 Nr. 1) und Endvermögen (§ 1384 BGB).
- **Erbschaften und Schenkungen während der Ehe:** privilegiert nach § 1374 Abs. 2 BGB.
- **Vermögensabflüsse vor dem Stichtag:** Anlass für § 1375 Abs. 2 BGB und die Beweislastumkehr.

Hilfreich, aber nicht entscheidend: Belege zu Immobilien und Unternehmensbeteiligungen (Bewertung), gemeinsame Schulden, bereits geleistete Zahlungen.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Scheidungsvoraussetzungen und Verfahren

- Scheidung nur durch gerichtliche Entscheidung ([§ 1564 BGB](https://www.gesetze-im-internet.de/bgb/__1564.html)), wenn die Ehe gescheitert ist ([§ 1565 BGB](https://www.gesetze-im-internet.de/bgb/__1565.html)). Unwiderlegbare Vermutung nach einem Trennungsjahr bei Einvernehmen, nach drei Jahren ohne ([§ 1566 BGB](https://www.gesetze-im-internet.de/bgb/__1566.html)); Getrenntleben auch innerhalb der Wohnung möglich (§ 1567 BGB).
- Antragsschrift mit den Angaben nach [§ 133 FamFG](https://www.gesetze-im-internet.de/famfg/__133.html); Anwaltszwang für den Antragsteller ([§ 114 FamFG](https://www.gesetze-im-internet.de/famfg/__114.html)).
- Zugewinnausgleich ist Folgesache nur auf Antrag im **Verbund** ([§ 137 Abs. 2 FamFG](https://www.gesetze-im-internet.de/famfg/__137.html)), spätestens zwei Wochen vor der mündlichen Verhandlung; der Versorgungsausgleich läuft von Amts wegen mit.

### 2. Güterstand prüfen

- Default: **Zugewinngemeinschaft** (§ 1363 BGB).
- **Gütertrennung** (§ 1414 BGB): kein Zugewinnausgleich.
- **Modifizierte Zugewinngemeinschaft** (Ehevertrag): Inhalts- und Ausübungskontrolle nach BGH, Urt. v. 11.02.2004 – XII ZR 265/02, BGHZ 158, 81 = NJW 2004, 930 ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=11.02.2004&Aktenzeichen=XII%20ZR%20265/02)). Der Zugewinnausgleich gehört nicht zum Kernbereich und ist am ehesten abdingbar.

### 3. Stichtage

| Berechnung | Stichtag | Norm |
|---|---|---|
| Anfangsvermögen | Eintritt des Güterstands (Eheschließung) | § 1374 Abs. 1 BGB |
| Trennungsvermögen (Auskunft) | Trennungszeitpunkt | § 1379 Abs. 1 S. 1 Nr. 1 BGB |
| Endvermögen und Höchstgrenze | Rechtshängigkeit des Scheidungsantrags | [§ 1384 BGB](https://www.gesetze-im-internet.de/bgb/__1384.html) |
| Entstehung der Ausgleichsforderung | Beendigung des Güterstands (Rechtskraft der Scheidung) | § 1378 Abs. 3 S. 1 BGB |

### 4. Anfangsvermögen ([§ 1374 BGB](https://www.gesetze-im-internet.de/bgb/__1374.html))

Aktiva minus Passiva bei Eheschließung; Verbindlichkeiten über die Höhe des Vermögens hinaus, also auch **negatives Anfangsvermögen** (§ 1374 Abs. 3 BGB).

**Privilegierter Erwerb** (Abs. 2): Erwerb von Todes wegen, mit Rücksicht auf ein künftiges Erbrecht, durch Schenkung oder Ausstattung wird dem Anfangsvermögen hinzugerechnet. Wertsteigerungen dieses Vermögens bis zum Stichtag bleiben Zugewinn.

**Indexierung:** Anfangsvermögen und privilegierter Erwerb werden nach ständiger Rechtsprechung mit dem Verbraucherpreisindex auf den Endstichtag hochgerechnet (Bewertung zum jeweiligen Erwerbszeitpunkt, [§ 1376 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__1376.html)). Das Endvermögen wird nicht indexiert.

```
indexiertes AV = AV × VPI(Endstichtag) / VPI(Erwerbszeitpunkt)
```

### 5. Endvermögen ([§ 1375 BGB](https://www.gesetze-im-internet.de/bgb/__1375.html))

Aktiva minus Passiva am Stichtag; Verbindlichkeiten über die Höhe des Vermögens hinaus (Abs. 1 S. 2).

**Hinzurechnung illoyaler Verfügungen** (§ 1375 Abs. 2 S. 1 BGB): Vermögensminderungen nach Eintritt des Güterstands durch

1. unentgeltliche Zuwendungen ohne sittliche Pflicht oder Anstandsrücksicht,
2. Vermögensverschwendung,
3. Handlungen in Benachteiligungsabsicht.

**Beweislastumkehr** (§ 1375 Abs. 2 S. 2 BGB): Ist das Endvermögen geringer als das in der Auskunft zum Trennungszeitpunkt angegebene Vermögen, muss der Ehegatte darlegen und beweisen, dass die Minderung nicht illoyal war. **Ausschluss** (Abs. 3): Minderung mindestens zehn Jahre vor Beendigung des Güterstands oder mit Einverständnis des anderen Ehegatten.

Ein echtes **Darlehen** an Dritte ist keine Minderung (die Forderung steht im Endvermögen); bei Zweifeln an der Rückzahlungsabsicht liegt eine verdeckte unentgeltliche Zuwendung nahe.

### 6. Berechnung Zugewinn und Ausgleichsanspruch ([§ 1378 BGB](https://www.gesetze-im-internet.de/bgb/__1378.html))

```
Zugewinn je Ehegatte  = Endvermögen (+ Hinzurechnung § 1375 Abs. 2) − indexiertes Anfangsvermögen (mind. 0)
Ausgleichsanspruch    = (höherer Zugewinn − niedrigerer Zugewinn) / 2
```

**Höchstgrenze** (§ 1378 Abs. 2 BGB): Vermögen des Pflichtigen nach Abzug der Verbindlichkeiten am Stichtag (§ 1384 BGB); in den Fällen des § 1375 Abs. 2 erhöht um den hinzugerechneten Betrag. Gegen den Dritten, der die illoyale Zuwendung erhalten hat, hilft § 1390 BGB.

### 7. Auskunftsanspruch ([§ 1379 BGB](https://www.gesetze-im-internet.de/bgb/__1379.html))

Wechselseitig ab Scheidungsantrag: Auskunft über das Vermögen zum **Trennungszeitpunkt** und zum Endstichtag, Belege, auf Antrag Wertermittlung; über das Anfangsvermögen ebenfalls. Durchsetzung im Wege der Stufenklage ([§ 254 ZPO](https://www.gesetze-im-internet.de/zpo/__254.html)).

### 8. Vorzeitiger Ausgleich ([§ 1385 BGB](https://www.gesetze-im-internet.de/bgb/__1385.html))

Der ausgleichsberechtigte Ehegatte kann vorzeitigen Ausgleich verlangen, wenn **einer** dieser Gründe vorliegt:

1. Getrenntleben seit mindestens drei Jahren,
2. Handlungen nach § 1365 oder § 1375 Abs. 2 BGB sind zu befürchten und gefährden die Ausgleichsforderung erheblich,
3. schuldhafte Nichterfüllung der wirtschaftlichen Verpflichtungen aus der Ehe,
4. beharrliche Weigerung, über das Vermögen zu unterrichten.

### 9. Sicherung, Vereinbarung, Verjährung

- Vereinbarungen über den Zugewinn während des Scheidungsverfahrens: notarielle Beurkundung oder gerichtliches Protokoll (§ 1378 Abs. 3 S. 2 BGB, § 127a BGB).
- Verjährung der Ausgleichsforderung: drei Jahre ab Schluss des Jahres der Rechtskraft der Scheidung und Kenntnis (§§ 195, 199 BGB); rechnen mit `python -m scripts.legal_calc.cli verjaehrung --entstehung <Rechtskraft> --kenntnis <Datum>`.

## Ausgabeformat

```
ZUGEWINNAUSGLEICH-BERECHNUNG — <Mandat> — <Datum>
Rechtsstand: Dezember 2026

I.    Güterstand                     [Zugewinngemeinschaft / modifiziert / Gütertrennung]
II.   Stichtage
      Eheschließung:                  <Datum>
      Trennung:                       <Datum>
      Rechtshängigkeit Antrag (§ 1384): <Datum>
III.  Anfangsvermögen (indexiert, § 1376)
      Ehefrau:                        <EUR>
      Ehemann:                        <EUR>
      Privilegierter Erwerb § 1374 Abs. 2: <Art, Datum, Wert, indexiert>
IV.   Endvermögen
      Ehefrau:                        <EUR>
      Ehemann:                        <EUR>
      Hinzurechnung illoyaler Verfügungen § 1375 Abs. 2: <…> (Beweislast S. 2: <…>)
V.    Zugewinn
      Ehefrau:                        <EUR>
      Ehemann:                        <EUR>
VI.   Ausgleichsanspruch
      Höhe:                           <EUR>
      Höchstgrenze § 1378 Abs. 2:     <EUR>
VII.  Verfahren
      Auskunftsanspruch § 1379:       [erfüllt / Stufenklage erforderlich]
      Vorzeitiger Ausgleich § 1385:   [Nr. … / nicht]
      Verbund § 137 FamFG:            [beantragt bis … / isoliert]
      Verjährung:                     <Datum>

Verteidigung / Strategie:             <…>
```

## Risiken / typische Fehler

- **Stichtag falsch**: Rechtshängigkeit des Scheidungsantrags, nicht Trennung, ist Endvermögens-Stichtag (§ 1384 BGB).
- **Indexierung vergessen oder falsch angewandt**: nur Anfangsvermögen und privilegierter Erwerb werden indexiert, nicht das Endvermögen.
- **Erbschaften und Schenkungen als Zugewinn behandelt**: sie sind privilegiert (§ 1374 Abs. 2 BGB); ihre Wertsteigerung aber nicht.
- **Illoyaler Verfügungen nicht nachgegangen**: Trennungsauskunft verlangen, dann greift die Beweislastumkehr des § 1375 Abs. 2 S. 2 BGB.
- **Ehevertrag als „in jedem Fall wirksam" angesehen**: Inhalts- und Ausübungskontrolle nach BGH [XII ZR 265/02](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=11.02.2004&Aktenzeichen=XII%20ZR%20265/02).
- **Höchstgrenze § 1378 Abs. 2 vergessen**: der Anspruch ist auf das Nettovermögen am Stichtag begrenzt.
- **Verbundantrag verspätet**: Folgesache nur bis zwei Wochen vor der mündlichen Verhandlung (§ 137 Abs. 2 FamFG).
- **Versorgungsausgleich ignoriert**: er läuft im Verbund von Amts wegen und ist oft der größte Vermögenswert.

## Quellen

### Statute

- [§§ 1363, 1372 ff. BGB](https://www.gesetze-im-internet.de/bgb/__1363.html) (Zugewinngemeinschaft)
- [§ 1374](https://www.gesetze-im-internet.de/bgb/__1374.html), [§ 1375](https://www.gesetze-im-internet.de/bgb/__1375.html), [§ 1376](https://www.gesetze-im-internet.de/bgb/__1376.html), [§ 1378](https://www.gesetze-im-internet.de/bgb/__1378.html), [§ 1379](https://www.gesetze-im-internet.de/bgb/__1379.html), [§ 1384](https://www.gesetze-im-internet.de/bgb/__1384.html), [§ 1385 BGB](https://www.gesetze-im-internet.de/bgb/__1385.html)
- [§§ 1564–1567 BGB](https://www.gesetze-im-internet.de/bgb/__1564.html) (Scheidung, Scheitern, Getrenntleben)
- [§§ 114, 133, 137 FamFG](https://www.gesetze-im-internet.de/famfg/__137.html) (Anwaltszwang, Antragsschrift, Verbund)
- [§ 254 ZPO](https://www.gesetze-im-internet.de/zpo/__254.html) (Stufenklage)
- [VersAusglG](https://www.gesetze-im-internet.de/versausglg/) (Versorgungsausgleich, separat)

### Rechtsprechung

- BGH, Urt. v. 11.02.2004 – XII ZR 265/02, BGHZ 158, 81 = NJW 2004, 930 (Inhalts- und Ausübungskontrolle von Eheverträgen), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=11.02.2004&Aktenzeichen=XII%20ZR%20265/02)
- BGH, Urt. v. 15.11.2017 – XII ZB 503/16, NJW 2018, 384 (Illoyalität § 1375 Abs. 2) `[unverifiziert – prüfen]`

### Kommentare

- Koch, in: MüKoBGB, 9. Aufl. 2023, § 1378 Rn. 1 ff.
- Schwab, Familienrecht, 32. Aufl. 2024
- Wever, Vermögensauseinandersetzung der Ehegatten außerhalb des Güterrechts
