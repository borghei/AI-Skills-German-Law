---
name: gmbh-gruendung-satzung
description: "Begleitet die Gründung einer GmbH oder UG: Musterprotokoll oder Satzung (§§ 2, 3 GmbHG), Online-Gründung per Video, Einlagen nach § 7 GmbHG, UG-Rücklage nach § 5a, Anmeldung und Folgepflichten. Use when jemand eine GmbH oder UG gründen oder eine Gründungssatzung entwerfen will."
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

# /gesellschaftsrecht:gmbh-gruendung-satzung

## Zweck

Gründungsfehler zeigen sich erst Jahre später: im Gesellschafterstreit ohne Einziehungs- und Abfindungsklausel, in der Insolvenz als nie getilgte Einlage, bei der UG als ausgeschüttete Pflichtrücklage. Der Skill wählt den passenden Gründungsweg, entwirft die Satzung mit den Klauseln, die später zählen, und führt sauber durch Einlage, Anmeldung und Folgepflichten.

> **Rechtsstand: Dezember 2026.** Online-Gründung per Videokommunikation nach [§ 2 Abs. 3 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__2.html) seit 01.08.2022, seit 01.08.2023 auch mit Sacheinlagen, soweit keine andere Formvorschrift entgegensteht (etwa bei Grundstücken). Der Gesetzentwurf zur Ausweitung der notariellen Online-Verfahren (BT-Drs. 21/4782; Beschlussempfehlung des Rechtsausschusses BT-Drs. 21/8596 vom 14.10.2026) erweitert das Verfahren u. a. auf Vollmachten zur Übernahme von Geschäftsanteilen und auf Anteilsabtretungen; Verkündung nicht nachgewiesen `[unverifiziert – BGBl. prüfen]`. Die Digitalisierungsrichtlinie II (RL (EU) 2025/25) ist bis 31.07.2027 umzusetzen.

## Zuerst klären

Am stärksten bestimmen Gesellschafterkreis und Kapitalausstattung das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Gesellschafter (Zahl, natürliche oder juristische Personen, Ausland) und Geschäftsführer:** entscheidet, ob das Musterprotokoll möglich ist (höchstens drei Gesellschafter, ein Geschäftsführer) und ob Inhabilitäten zu prüfen sind.
- **Stammkapital und Art der Einlage (bar oder Sacheinlage, Einbringung eines Unternehmens):** bestimmt GmbH oder UG, Einzahlungshöhe und Prüfung durch das Registergericht.
- **Konfliktvorsorge (Mehrpersonengesellschaft, Familie, Investor in Sicht):** entscheidet, ob eine individuelle Satzung mit Einziehung, Abfindung und Vinkulierung nötig ist.

Hilfreich, aber nicht entscheidend: Unternehmensgegenstand, Firmierungswunsch, Sitz, geplante Finanzierung, steuerliche Struktur (Holding).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Gründungsweg wählen

| Weg | Voraussetzung | Vorteil | Grenze |
|---|---|---|---|
| Musterprotokoll ([§ 2 Abs. 1a GmbHG](https://www.gesetze-im-internet.de/gmbhg/__2.html), Anlage 1) | ≤ 3 Gesellschafter, 1 Geschäftsführer, Bargründung, keine Abweichungen | günstig, schnell; gilt zugleich als Gesellschafterliste | keine Einziehung, keine Abfindungsregel, keine Vinkulierung |
| Individuelle Satzung (§ 2 Abs. 1 GmbHG) | notarielle Beurkundung, Unterzeichnung aller Gesellschafter | volle Gestaltung | Kosten, Verhandlung |
| Online-Gründung (§ 2 Abs. 3 GmbHG) | Videoverfahren des Notars (BNotK-System), qualifizierte elektronische Signatur | ohne Präsenztermin, auch für Auslandsgesellschafter | Sacheinlagen nur, wenn keine strengere Form nötig ist |

### 2. Mindestinhalt der Satzung ([§ 3 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__3.html))

Firma und Sitz, Unternehmensgegenstand, Betrag des Stammkapitals, Zahl und Nennbeträge der Geschäftsanteile je Gesellschafter. Nennbeträge in vollen Euro ([§ 5 Abs. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5.html)); Mindeststammkapital 25.000 EUR (§ 5 Abs. 1), darunter UG.

### 3. Gestaltungsklauseln, die später zählen

| Klausel | Zweck | Hinweis |
|---|---|---|
| Vinkulierung (§ 15 Abs. 5) | Kontrolle über neue Gesellschafter | Zustimmung durch Gesellschafterversammlung, nicht GF |
| Einziehung (§ 34) und Zwangsabtretung | Trennung bei Pfändung, Insolvenz, wichtigem Grund, Tod | muss vor Erwerb in der Satzung stehen (§ 34 Abs. 2) |
| Abfindung | Kalkulierbarkeit | Buchwert-Klauseln riskant (grobes Missverhältnis) |
| Beschlussmängel | Rechtssicherheit | feste Klagefrist (mind. ein Monat) |
| Gesellschafterversammlung | Form, Frist, virtuell | Video bei Einverständnis aller (§ 48 Abs. 1 S. 2) |
| Zustimmungskatalog GF | Kontrolle | Wirkung nur intern (§ 37 Abs. 2) |
| Wettbewerbsverbot Gesellschafter | Schutz | kartellrechtliche Grenzen |
| Nachfolge von Todes wegen | Familienstämme | Einziehung oder Abtretungspflicht an Nachfolgeklausel koppeln |

Einziehung, Ausschluss und Abfindung im Detail: `/gesellschaftsrecht:einziehung-ausschluss-abfindung`.

### 4. Einlagen ([§ 7 Abs. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__7.html), [§ 19 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__19.html))

- **GmbH:** vor Anmeldung auf jeden Anteil ein Viertel, insgesamt mindestens 12.500 EUR (bei Sacheinlagen anrechenbar).
- **UG:** volle Einzahlung, **keine Sacheinlagen** ([§ 5a Abs. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5a.html)).
- **Sacheinlage:** Festsetzung in der Satzung, Sachgründungsbericht, Werthaltigkeitsnachweis (§ 5 Abs. 4, § 8 Abs. 1 Nr. 4, 5).
- **Verdeckte Sacheinlage** (Bareinlage, die wirtschaftlich als Sacheinlage zurückfließt) und **Hin- und Herzahlen** (Einlage fließt als Darlehen zurück) nach § 19 Abs. 4, 5: Einlage nicht oder nur in Höhe des Werts getilgt; Hin- und Herzahlen nur mit vollwertigem, jederzeit fälligem Rückzahlungsanspruch und Offenlegung in der Anmeldung.

### 5. UG (haftungsbeschränkt): Thesaurierung

- Firma zwingend mit „Unternehmergesellschaft (haftungsbeschränkt)“ oder „UG (haftungsbeschränkt)“ (§ 5a Abs. 1); falscher Rechtsformzusatz kann eine Rechtsscheinhaftung der Handelnden auslösen `[unverifiziert – prüfen]`.
- **Gesetzliche Rücklage:** ein Viertel des um einen Verlustvortrag geminderten Jahresüberschusses (§ 5a Abs. 3), verwendbar nur für Kapitalerhöhung aus Gesellschaftsmitteln (§ 57c), Ausgleich von Jahresfehlbetrag oder Verlustvortrag.
- Verstoß (Ausschüttung trotz Rücklagepflicht): Gewinnverwendungsbeschluss und Feststellung des Jahresabschlusses angreifbar, Rückgewähr analog § 31 GmbHG `[unverifiziert – prüfen]`.
- Bei drohender Zahlungsunfähigkeit unverzüglich Gesellschafterversammlung (§ 5a Abs. 4).
- Ab 25.000 EUR Stammkapital (Kapitalerhöhung, auch aus der Rücklage) entfallen die Sonderregeln; Firma darf bleiben (§ 5a Abs. 5).

### 6. Geschäftsführer und Anmeldung

- Bestellung in der Satzung oder durch Beschluss (§ 6 Abs. 3). **Inhabilität** nach [§ 6 Abs. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__6.html) (u. a. Verurteilung wegen Insolvenzverschleppung, Insolvenzstraftaten, Betrug, Untreue zu mindestens einem Jahr; fünf Jahre) – Versicherung des GF in der Anmeldung (§ 8 Abs. 3), falsche Angaben strafbar (§ 82).
- Anmeldung durch alle Geschäftsführer, öffentlich beglaubigt (auch online), mit Gesellschafterliste, Nachweis der Einzahlung (Versicherung § 8 Abs. 2).
- Registergericht prüft (§ 9c), Eintragung → GmbH entsteht.

### 7. Vor-GmbH und Haftung bis zur Eintragung

- Vor Eintragung besteht die GmbH „als solche“ nicht ([§ 11 Abs. 1 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__11.html)); wer im Namen der Gesellschaft handelt, haftet persönlich (§ 11 Abs. 2).
- Gesellschafter haften für Verluste der Vorgesellschaft bis zur Eintragung (Verlustdeckungshaftung) und für eine Unterbilanz im Eintragungszeitpunkt (Vorbelastungs-/Unterbilanzhaftung) nach st. Rspr. des BGH `[unverifiziert – prüfen]`.

### 8. Folgepflichten

Transparenzregister (Mitteilung des wirtschaftlich Berechtigten, siehe `/gesellschaftsrecht:transparenzregister`), Gewerbeanmeldung, steuerliche Erfassung beim Finanzamt (Fragebogen), Bankkonto, IHK, ggf. Gesellschaftervereinbarung (nicht beurkundungspflichtig, soweit keine Abtretungspflichten).

## Ausgabeformat

```
GRÜNDUNGSFAHRPLAN GmbH/UG — <Firma> — <Datum>

I.    Rechtsform / Gründungsweg     [GmbH / UG] — [Musterprotokoll / Satzung / Online]
      Begründung: <…>
II.   Satzung
      Mindestinhalt § 3             Firma, Sitz, Gegenstand, Stammkapital, Anteile
      Gestaltungsklauseln           Vinkulierung | Einziehung | Abfindung | Klagefrist | Versammlung
III.  Einlagen                      Bar/Sach; Einzahlung vor Anmeldung: <…> EUR
      Risiko verdeckte Sacheinlage / Hin- und Herzahlen   [kein / prüfen: <…>]
IV.   UG-Thesaurierung              Rücklage 1/4 Jahresüberschuss — Beschlussvorlage
V.    Geschäftsführer               Bestellung, Inhabilitäts-Check § 6 Abs. 2, Versicherung § 8 Abs. 3
VI.   Anmeldung / Eintragung        Unterlagen, Zeitplan
VII.  Haftung bis Eintragung        Handelndenhaftung § 11 Abs. 2 — Maßnahmen
VIII. Folgepflichten                Transparenzregister, Finanzamt, Gewerbe, Bank
```

## Risiken / typische Fehler

- **Musterprotokoll bei Mehrpersonen-GmbH** → keine Einziehungs- und Abfindungsregeln; der Streit wird später teuer.
- **Einziehungsklausel nachträglich** eingeführt → wirkt gegen Altgesellschafter nur mit Zustimmung (§ 34 Abs. 2).
- **Verdeckte Sacheinlage / Hin- und Herzahlen** → Einlage nicht getilgt, der Insolvenzverwalter fordert sie Jahre später erneut ein.
- **UG-Rücklage ausgeschüttet** → Rückgewähr und Haftung der Geschäftsführer.
- **Geschäftsbeginn vor Eintragung** ohne Absicherung → Handelndenhaftung nach § 11 Abs. 2 GmbHG.
- **Inhabilität übersehen** → Bestellung nichtig, falsche Versicherung strafbar.
- **Online-Ausweitung als geltendes Recht** behandelt, bevor sie verkündet ist.

## Quellen

### Statute

- [§ 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__2.html), [§ 3 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__3.html), [§ 5 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5.html), [§ 5a GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5a.html), [§ 6 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__6.html), [§ 7 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__7.html), [§ 8 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__8.html), [§ 9c GmbHG](https://www.gesetze-im-internet.de/gmbhg/__9c.html), [§ 11 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__11.html), [§ 19 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__19.html), [§ 34 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__34.html), [§ 48 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__48.html), [§ 82 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__82.html)
- [§ 16a BeurkG](https://www.gesetze-im-internet.de/beurkg/__16a.html) (Beurkundung mittels Videokommunikation)

### Gesetzgebung (Entwurf)

- Entwurf eines Gesetzes zur Ausweitung der notariellen Online-Verfahren im Gesellschafts- und Registerrecht, BT-Drs. 21/4782; Beschlussempfehlung BT-Drs. 21/8596 (14.10.2026), [dserver.bundestag.de](https://dserver.bundestag.de/btd/21/085/2108596.pdf)
- Richtlinie (EU) 2025/25 (Digitalisierungsrichtlinie II), Umsetzungsfrist 31.07.2027
