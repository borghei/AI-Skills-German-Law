---
name: bussgeld-aufsichtsverfahren
description: "Begleitet Verfahren der Datenschutzaufsicht: Anhörung und Auskunftsverlangen nach Art. 58 DSGVO, Anordnungen, Bußgeld nach Art. 83 DSGVO und § 41 BDSG, Bemessung nach Konzernumsatz, Rechtsschutz. Use when eine Aufsichtsbehörde anfragt, prüft, anordnet oder ein Bußgeld androht."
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

# /datenschutzrecht:bussgeld-aufsichtsverfahren

## Zweck

Das erste Schreiben der Aufsichtsbehörde entscheidet oft den Ausgang: Wer unvorbereitet antwortet, liefert den Bußgeldsachverhalt selbst. Der Skill unterscheidet Verwaltungsverfahren (Anordnung) und Bußgeldverfahren, sichert die Rechte des Unternehmens, nutzt Kooperation als Milderungsgrund und rechnet das Bußgeldrisiko realistisch.

> **Rechtsstand: Dezember 2026.** Unternehmen haften für Bußgelder ohne Feststellung einer Leitungsperson, aber nur bei schuldhaftem Verstoß (EuGH C-807/21); Bemessungsgrundlage ist der Konzernumsatz (EuGH C-383/23). Die Verfahrensverordnung (EU) 2025/2518 für grenzüberschreitende Fälle ist seit 01.01.2026 in Kraft und **gilt ab 02.04.2027**. [§ 41 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__41.html) verweist weiter auf das OWiG; die Zurechnungsvoraussetzungen der §§ 30, 130 OWiG sind nach C-807/21 für DSGVO-Bußgelder nicht anzuwenden. ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=05.12.2023&Aktenzeichen=C-807/21), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=13.02.2025&Aktenzeichen=C-383/23))

## Zuerst klären

Am stärksten bestimmen die Art des Verfahrens und der Verfahrensstand das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Schreiben der Behörde (Anhörung im Verwaltungsverfahren, Auskunftsverlangen, Anhörung im Bußgeldverfahren, Bescheid) und Frist:** bestimmt Rechte (Aussageverweigerung), Rechtsbehelf und Frist.
- **Auslöser (Beschwerde, Datenpanne, Prüfung von Amts wegen, Medienbericht):** zeigt, worauf sich die Behörde stützt.
- **Konzernstruktur und Vorjahresumsatz:** trägt Bußgeldrahmen und Bemessung.

Hilfreich, aber nicht entscheidend: frühere Verfahren, Stand der Abhilfe, DSB-Bericht, Zuständigkeit bei grenzüberschreitender Verarbeitung (federführende Behörde).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Zuständigkeit

- Nicht-öffentliche Stellen: Landesdatenschutzbehörde am Sitz (§ 40 BDSG); grenzüberschreitende Verarbeitung: federführende Behörde der Hauptniederlassung (Art. 56 DSGVO), Kooperation nach Art. 60.
- Telekommunikationsanbieter und Bundesbehörden: BfDI.

### 2. Verfahrensart erkennen

| Verfahren | Ziel | Rechte des Unternehmens | Rechtsbehelf |
|---|---|---|---|
| Aufsichts-/Verwaltungsverfahren | Abhilfe nach [Art. 58 Abs. 2 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (Warnung, Anweisung, Verbot, Löschung, Aussetzung Drittlandtransfer) | Anhörung (§ 28 VwVfG bzw. Landesrecht); Mitwirkungspflicht nach Art. 31, 58 Abs. 1 | Klage zum Verwaltungsgericht (Art. 78 DSGVO, § 20 BDSG), kein Vorverfahren |
| Bußgeldverfahren | Geldbuße nach Art. 83 DSGVO | Schweigerecht, Akteneinsicht, Anhörung (§ 55 OWiG) | Einspruch binnen zwei Wochen (§ 67 OWiG) → Amtsgericht, bei Geldbuße über 100.000 EUR Landgericht (§ 41 Abs. 1 S. 3 BDSG) |

Ein Auskunftsverlangen nach Art. 58 Abs. 1 lit. a ist verpflichtend; Verstoß selbst bußgeldbewehrt (Art. 83 Abs. 5 lit. e). Das Recht, sich nicht selbst zu belasten, ist im Bußgeldverfahren zu beachten; Antworten deshalb sachlich, belegt und ohne Wertungen zum eigenen Verschulden.

### 3. Bußgeldtatbestand und Rahmen ([Art. 83 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

| Stufe | Beispiele | Höchstbetrag |
|---|---|---|
| Art. 83 Abs. 4 | Art. 8, 11, 25–39 (TOM, AVV, Verzeichnis, Meldung, DSFA, DSB) | 10 Mio. EUR oder 2 % des weltweiten Vorjahresumsatzes, höherer Betrag |
| Art. 83 Abs. 5 | Grundsätze, Rechtsgrundlage, Einwilligung, Betroffenenrechte, Drittland, Missachtung von Anordnungen | 20 Mio. EUR oder 4 % |
| Art. 83 Abs. 6 | Nichtbefolgung einer Anweisung nach Art. 58 Abs. 2 | 20 Mio. EUR oder 4 % |

### 4. Zurechnung und Verschulden

- Eine Geldbuße gegen eine juristische Person setzt einen **vorsätzlichen oder fahrlässigen** Verstoß voraus; sie verlangt aber nicht, dass zuvor ein Verstoß einer identifizierten Leitungsperson festgestellt wird (EuGH, Urt. v. 05.12.2023 – C-807/21, *Deutsche Wohnen*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=05.12.2023&Aktenzeichen=C-807/21)). §§ 30, 130 OWiG sind insoweit verdrängt.
- Fahrlässig handelt das Unternehmen, wenn es sich über die Rechtswidrigkeit seines Verhaltens nicht im Unklaren sein konnte.

### 5. Bemessung

- Kriterien des Art. 83 Abs. 2 (Art, Schwere, Dauer, Zahl der Betroffenen, Vorsatz/Fahrlässigkeit, Schadensminderung, Kooperation, Kategorien der Daten, Vorverstöße, Selbstmeldung).
- Methodik: EDPB-Leitlinien 04/2022 zur Bußgeldberechnung (Version 2.1, 2023): Einordnung der Schwere → Ausgangsbetrag nach Umsatzgröße → erschwerende und mildernde Umstände → Obergrenze → Wirksamkeit und Abschreckung.
- **Unternehmen** im Sinne des Art. 83 ist die wirtschaftliche Einheit nach Art. 101, 102 AEUV; der weltweite Konzernumsatz kann Bemessungs- und Obergrenzenbasis sein (EuGH, Urt. v. 13.02.2025 – C-383/23, *ILVA*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=13.02.2025&Aktenzeichen=C-383/23)).

### 6. Verteidigungsstrategie

1. Frist notieren, Akteneinsicht beantragen (§ 49 OWiG, § 147 StPO entsprechend über § 46 OWiG).
2. Sachverhalt intern aufklären, Privileg der Kommunikation mit Rechtsanwälten sichern.
3. Abhilfe dokumentieren (Art. 83 Abs. 2 lit. c, f): Maßnahmen mit Datum belegen.
4. Meldungen nach Art. 33/34 dürfen nur mit Zustimmung im Bußgeldverfahren verwendet werden ([§ 43 Abs. 4 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__43.html)).
5. Rechtsfragen (Verantwortlichkeit, Rechtsgrundlage) früh bestreiten; Bemessung hilfsweise angreifen.
6. Öffentlichkeitsarbeit abstimmen: Behörden veröffentlichen Bußgelder in Tätigkeitsberichten.

### 7. Ausblick: Verfahrensverordnung (EU) 2025/2518

Ab 02.04.2027 gelten für grenzüberschreitende Fälle einheitliche Regeln zu Beschwerdezulässigkeit, früher Beilegung, Anhörungsrecht und Akteneinsicht (vorläufige Feststellungen). Verfahren, die über den Jahreswechsel 2026/2027 laufen, auf Übergangsfragen prüfen `[unverifiziert – Übergangsregel prüfen]`.

## Ausgabeformat

```
AUFSICHTS-/BUSSGELDVERFAHREN — <Unternehmen> — <Behörde, Az.> — <Datum>

I.    Verfahrensart                 [Verwaltungsverfahren / Bußgeldverfahren / Auskunftsverlangen]
      Frist                         <Datum>  Rechtsbehelf: <…>
II.   Zuständigkeit                 <Behörde> | federführend nach Art. 56? [ja / nein]
III.  Vorwurf                       Norm: Art. <…> DSGVO  → Rahmen Art. 83 Abs. <4/5/6>
IV.   Verschulden / Zurechnung      <Befund nach C-807/21>
V.    Bemessung (Schätzung)         Konzernumsatz Vorjahr: <…>  Spanne: <…> EUR
      mildernd: <…>  erschwerend: <…>
VI.   Antwortstrategie              Punkte, Belege, was nicht gesagt wird
VII.  Abhilfe-Maßnahmenplan         <Maßnahme, Datum, Nachweis>
VIII. Risiko                        [🟢 / 🟡 / 🔴]

Entwurf Stellungnahme: <…>
```

## Risiken / typische Fehler

- **Verfahrensart verwechselt:** Im Bußgeldverfahren wie im Verwaltungsverfahren „voll kooperativ“ geantwortet und dabei Verschulden eingeräumt.
- **Einspruchsfrist** von zwei Wochen nach § 67 OWiG versäumt → Bescheid rechtskräftig.
- **Auskunftsverlangen ignoriert** → eigener Bußgeldtatbestand (Art. 83 Abs. 5 lit. e).
- **Konzernumsatz unterschätzt:** Obergrenze und Ausgangsbetrag nach C-383/23 auf Konzernebene. ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=13.02.2025&Aktenzeichen=C-383/23))
- **Keine Abhilfe dokumentiert** → Milderungsgründe gehen verloren.
- **Meldung nach Art. 33 als Selbstanzeige gefürchtet** → § 43 Abs. 4 BDSG übersehen.
- **Bußgeld** gegen Behörden ausgeschlossen (§ 43 Abs. 3 BDSG) – nicht auf private Tochtergesellschaften öffentlicher Träger übertragen.

## Quellen

### Statute

- [Art. 31 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 56 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 58 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 78 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 83 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- [§ 20 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__20.html), [§ 40 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__40.html), [§ 41 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__41.html), [§ 43 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__43.html)
- [§ 46 OWiG](https://www.gesetze-im-internet.de/owig_1968/__46.html), [§ 49 OWiG](https://www.gesetze-im-internet.de/owig_1968/__49.html), [§ 55 OWiG](https://www.gesetze-im-internet.de/owig_1968/__55.html), [§ 67 OWiG](https://www.gesetze-im-internet.de/owig_1968/__67.html)
- Verordnung (EU) 2025/2518 (Verfahrensregeln DSGVO), [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2025/2518/oj)

### Leitlinien

- EDPB, Guidelines 04/2022 on the calculation of administrative fines under the GDPR, Version 2.1 (2023)

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- EuGH, Urt. v. 13.02.2025 – C-383/23, *ILVA* (Unternehmensbegriff, Konzernumsatz) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=13.02.2025&Aktenzeichen=C-383/23))
- EuGH, Urt. v. 05.12.2023 – C-807/21, *Deutsche Wohnen* (Verschulden, keine Leitungsperson nötig) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=05.12.2023&Aktenzeichen=C-807/21))
