---
name: beschaeftigtendatenschutz
description: "Prüft Verarbeitungen von Beschäftigtendaten nach Art. 6, 88 DSGVO, nachdem § 26 Abs. 1 S. 1 BDSG nicht mehr trägt: Betriebsvereinbarung, Einwilligung, Kontrolle, Verdachtsermittlung. Use when Arbeitgeber Mitarbeiterdaten erheben, überwachen, auswerten oder an KI-Tools geben."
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

# /datenschutzrecht:beschaeftigtendatenschutz

## Zweck

Seit dem EuGH-Urteil zum hessischen Beschäftigtendatenschutz trägt § 26 Abs. 1 S. 1 BDSG als Rechtsgrundlage nicht mehr; viele Datenschutzhinweise, Betriebsvereinbarungen und Verzeichnisse zitieren ihn trotzdem weiter. Der Skill ordnet jede Verarbeitung der richtigen Grundlage zu, prüft Betriebsvereinbarungen am vollen DSGVO-Maßstab und zeigt, wo Schadensersatz für Beschäftigte droht.

> **Rechtsstand: Dezember 2026.** [§ 26 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__26.html) steht unverändert im Gesetz, Abs. 1 S. 1 ist aber nach EuGH C-34/21 und BAG 1 ABR 14/22 unanwendbar. Ein eigenes Beschäftigtendatengesetz gibt es nicht: Der Referentenentwurf von BMAS und BMI vom 08.10.2024 wurde nicht weiterverfolgt; die Koalition hat einen neuen Anlauf angekündigt, ein Kabinettsentwurf ist nicht ermittelt `[unverifiziert – Stand prüfen]`.

## Zuerst klären

Am stärksten bestimmen Zweck und Eingriffstiefe der Verarbeitung das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zweck und Maßnahme (Personalverwaltung, Leistungskontrolle, Ortung, E-Mail-Auswertung, Verdachtsermittlung, KI-Tool):** bestimmt die Rechtsgrundlage und die Verhältnismäßigkeitsprüfung.
- **Betriebsrat und bestehende Betriebsvereinbarungen:** entscheidet über Mitbestimmung und ob eine Kollektivvereinbarung als Grundlage dienen kann.
- **Konkreter Verdacht mit dokumentierten Tatsachen (bei Kontrollen):** trennt anlasslose Kontrolle von zulässiger Aufklärung.

Hilfreich, aber nicht entscheidend: Verzeichnis der Verarbeitungstätigkeiten, Datenschutzhinweise für Beschäftigte, Dienstleisterverträge.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Rechtsgrundlage nach EuGH C-34/21 ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=30.03.2023&Aktenzeichen=C-34/21))

Nationale Vorschriften zum Beschäftigtendatenschutz müssen die Anforderungen von [Art. 88 Abs. 2 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) erfüllen; sonst sind sie unanwendbar, soweit sie nicht als Regelung nach Art. 6 Abs. 3 DSGVO tragen (EuGH, Urt. v. 30.03.2023 – C-34/21, *Hauptpersonalrat der Lehrerinnen und Lehrer*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=30.03.2023&Aktenzeichen=C-34/21)). Das BAG hat daraus gefolgert, dass § 26 Abs. 1 S. 1 BDSG mangels spezifischer Garantien unionsrechtswidrig ist (BAG, Beschl. v. 09.05.2023 – 1 ABR 14/22, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=09.05.2023&Aktenzeichen=1%20ABR%2014/22)).

Prüfung daher direkt an der DSGVO:

| Verarbeitung | Grundlage | Hinweis |
|---|---|---|
| Durchführung des Arbeitsvertrags (Lohn, Urlaub, Personalakte) | Art. 6 Abs. 1 lit. b | Erforderlichkeit eng auslegen |
| Gesetzliche Pflichten (Lohnsteuer, Sozialversicherung, Arbeitszeiterfassung) | Art. 6 Abs. 1 lit. c i. V. m. Fachgesetz | Norm konkret benennen |
| Kontrollen, IT-Sicherheit, Compliance | Art. 6 Abs. 1 lit. f | Interessenabwägung dokumentieren |
| Gesundheitsdaten, Schwerbehinderung, Religion (Kirchensteuer) | Art. 9 Abs. 2 lit. b i. V. m. [§ 26 Abs. 3 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__26.html) | Fortgeltung von Abs. 3 umstritten `[unverifiziert – prüfen]`; hilfsweise § 22 Abs. 1 Nr. 1 lit. b BDSG |
| Freiwillige Leistungen (Foto im Intranet, Geburtstagsliste) | Art. 6 Abs. 1 lit. a, Freiwilligkeit nach § 26 Abs. 2 BDSG als Auslegungshilfe | Widerruf jederzeit, Textform empfohlen |

Die Verdachtsregel des § 26 Abs. 1 S. 2 BDSG (Aufdeckung von Straftaten nur bei dokumentiertem Verdacht) ist als Maßstab weiter heranzuziehen; ob sie selbst anwendbar bleibt, ist offen – die Abwägung nach Art. 6 Abs. 1 lit. f führt praktisch zum selben Ergebnis.

### 2. Betriebsvereinbarung als Grundlage

- Kollektivvereinbarungen können nach Art. 88 Abs. 1 DSGVO Rechtsgrundlage sein, müssen aber **alle** Anforderungen der DSGVO einhalten, einschließlich Art. 5, 6 Abs. 1 und 9; die Gerichte prüfen das voll (EuGH, Urt. v. 19.12.2024 – C-65/23, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=19.12.2024&Aktenzeichen=C-65/23)).
- Folge im Fall: Die Übertragung echter Beschäftigtendaten in ein Testsystem (Workday) war weder von der Betriebsvereinbarung noch von der Erforderlichkeit gedeckt; der Kontrollverlust ist ein immaterieller Schaden, zugesprochen wurden 200 EUR (BAG, Urt. v. 08.05.2025 – 8 AZR 209/21, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=08.05.2025&Aktenzeichen=8%20AZR%20209/21)).
- Betriebsvereinbarung deshalb mit Zweck, Datenkategorien, Speicherfristen, Zugriffsrechten, Auswertungsverboten und Testdatenregel (Pseudonymisierung) formulieren.

### 3. Mitbestimmung

- Technische Einrichtungen, die zur Überwachung von Verhalten oder Leistung **geeignet** sind: [§ 87 Abs. 1 Nr. 6 BetrVG](https://www.gesetze-im-internet.de/betrvg/__87.html) – praktisch jede Software mit Protokollierung.
- Der Betriebsrat ist datenschutzrechtlich Teil des Verantwortlichen Arbeitgeber ([§ 79a BetrVG](https://www.gesetze-im-internet.de/betrvg/__79a.html)).
- Ohne Mitbestimmung eingeführte Systeme: Unterlassungsanspruch des Betriebsrats; Beweisverwertung im Kündigungsschutzprozess dennoch nicht automatisch ausgeschlossen `[unverifiziert – prüfen]`.

### 4. Typische Maßnahmen

| Maßnahme | Kernfrage |
|---|---|
| Private Nutzung von E-Mail und Internet erlaubt? | Bei Erlaubnis Zugriff auf Postfach nur mit Einwilligung oder dokumentiertem Verdacht; Richtlinie klar fassen |
| GPS-Ortung von Dienstfahrzeugen | Zweck (Disposition, Diebstahlschutz) vs. Dauerüberwachung; DSFA (Muss-Liste) |
| Videoüberwachung | offen: Art. 6 Abs. 1 lit. f, Kennzeichnung; verdeckt nur bei konkretem Verdacht, zeitlich begrenzt |
| KI-Tools (Bewerberauswahl, Leistungsanalyse) | Art. 22 DSGVO, DSFA; nach KI-VO Hochrisiko-System (Anhang III Nr. 4), Informationspflicht gegenüber Beschäftigten und Vertretung nach Art. 26 Abs. 7 KI-VO – Anwendungsbeginn nach KI-Omnibus prüfen |
| Bewerberdaten | Löschung nach Abschluss plus AGG-Frist (zwei Monate nach § 15 Abs. 4 AGG zuzüglich Klagefrist) |

### 5. Betroffenenrechte und Haftung

Auskunft nach Art. 15 DSGVO wird im Arbeitsrechtsstreit taktisch genutzt (siehe `/datenschutzrecht:auskunftsersuchen-art-15`). Schadensersatz nach Art. 82 DSGVO für Beschäftigte ist vor den Arbeitsgerichten geltend zu machen (siehe `/datenschutzrecht:schadensersatz-art-82`).

## Ausgabeformat

```
BESCHÄFTIGTENDATENSCHUTZ-PRÜFUNG — <Maßnahme> — <Datum>

I.    Maßnahme / Zweck                  <…>
II.   Rechtsgrundlage (nicht § 26 Abs. 1 S. 1 BDSG)
      Art. 6 Abs. 1 lit. <b/c/f/a>       Begründung: <…>
      Art. 9 Abs. 2 lit. <…> / § 22 BDSG <falls sensible Daten>
III.  Betriebsvereinbarung               [vorhanden / nötig] — DSGVO-konform? [✅ / ⚠️ <Lücke>]
IV.   Mitbestimmung § 87 Abs. 1 Nr. 6 BetrVG   [betroffen / nicht]
V.    Verhältnismäßigkeit / Kontrolle    anlasslos / Verdacht (dokumentiert: <…>)
VI.   DSFA / KI-VO                        [erforderlich / nicht – Begründung]
VII.  Transparenz (Art. 13)               Hinweise anpassen: <…>
VIII. Haftungsrisiko Art. 82              [🟢 / 🟡 / 🔴]

Empfehlung: <…>
```

## Risiken / typische Fehler

- **§ 26 Abs. 1 S. 1 BDSG als Rechtsgrundlage** in Hinweisen, Verzeichnis oder Betriebsvereinbarung → fehlerhafte Information nach Art. 13 und angreifbare Grundlage.
- **Betriebsvereinbarung als Freibrief** behandelt → sie muss selbst DSGVO-konform sein (C-65/23). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=19.12.2024&Aktenzeichen=C-65/23))
- **Echtdaten im Testsystem** → Kontrollverlust, Schadensersatz (BAG 8 AZR 209/21). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=08.05.2025&Aktenzeichen=8%20AZR%20209/21))
- **Einwilligung im Arbeitsverhältnis** ohne Freiwilligkeitsprüfung → unwirksam.
- **Mitbestimmung übersehen** → Unterlassungsanspruch des Betriebsrats, Stopp der Einführung.
- **Verdeckte Überwachung ohne dokumentierten Verdacht** → rechtswidrig, Schadensersatz.
- **Entwurf eines Beschäftigtendatengesetzes** als geltendes Recht zitiert.

## Quellen

### Statute

- [Art. 6 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 9 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 88 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- [§ 22 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__22.html), [§ 26 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__26.html)
- [§ 79a BetrVG](https://www.gesetze-im-internet.de/betrvg/__79a.html), [§ 87 BetrVG](https://www.gesetze-im-internet.de/betrvg/__87.html)
- [§ 15 AGG](https://www.gesetze-im-internet.de/agg/__15.html)

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- BAG, Urt. v. 08.05.2025 – 8 AZR 209/21 (Workday, Testdaten, 200 EUR) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=08.05.2025&Aktenzeichen=8%20AZR%20209/21))
- EuGH, Urt. v. 19.12.2024 – C-65/23 (Betriebsvereinbarung voll an DSGVO zu messen) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=19.12.2024&Aktenzeichen=C-65/23))
- BAG, Beschl. v. 09.05.2023 – 1 ABR 14/22 (§ 26 Abs. 1 S. 1 BDSG unanwendbar) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=09.05.2023&Aktenzeichen=1%20ABR%2014/22))
- EuGH, Urt. v. 30.03.2023 – C-34/21 (Art. 88 Abs. 2 DSGVO) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=30.03.2023&Aktenzeichen=C-34/21))
