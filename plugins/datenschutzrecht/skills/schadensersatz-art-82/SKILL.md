---
name: schadensersatz-art-82
description: "Prüft Schadensersatz nach Art. 82 DSGVO: Verstoß, immaterieller Schaden durch Kontrollverlust, Kausalität, Entlastung nach Abs. 3, Höhe, Missbrauch. Use when jemand nach Datenpanne, verspäteter Auskunft oder Tracking Geld verlangt oder ein Unternehmen eine solche Klage abwehrt."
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

# /datenschutzrecht:schadensersatz-art-82

## Zweck

Art. 82 DSGVO ist zum Massengeschäft geworden: Scraping, Datenlecks, verspätete Auskünfte. Seit EuGH und BGH die Erheblichkeitsschwelle verworfen und den bloßen Kontrollverlust als Schaden anerkannt haben, entscheidet sich der Fall meist an Darlegung, Kausalität und Höhe. Der Skill prüft den Anspruch Schritt für Schritt aus Kläger- wie Beklagtensicht und gibt eine begründete Größenordnung.

> **Rechtsstand: Dezember 2026.** Maßgeblich sind EuGH C-300/21, C-340/21, C-741/21, C-655/23 und C-526/24 sowie die Leitentscheidung BGH VI ZR 10/24. Die Digital-Omnibus-Vorschläge ändern Art. 82 DSGVO nicht und sind ohnehin nicht beschlossen. ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.05.2023&Aktenzeichen=C-300/21), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=14.12.2023&Aktenzeichen=C-340/21), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=11.04.2024&Aktenzeichen=C-741/21), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.09.2025&Aktenzeichen=C-655/23), [curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=18.11.2024&Aktenzeichen=VI%20ZR%2010/24))

## Zuerst klären

Am stärksten bestimmen der konkrete Verstoß und das, was die Person tatsächlich erlebt hat, das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Behaupteter Verstoß (Datenpanne, unzulässige Weitergabe, verspätete oder unvollständige Auskunft, Tracking):** trägt Haftungsgrund und Entlastungsmöglichkeit.
- **Schadensvortrag (Kontrollverlust, Spam, Betrugsversuche, Ängste, Vermögensschaden) mit Belegen:** entscheidet, ob überhaupt ein Schaden und in welcher Höhe vorliegt.
- **Rolle des Mandanten (Kläger oder Verantwortlicher) und Prozessstand:** steuert Strategie, Fristen und Beweisangebote.

Hilfreich, aber nicht entscheidend: Meldung an die Aufsichtsbehörde, Benachrichtigung nach Art. 34, Korrespondenz, Vergleichsangebote, Zahl paralleler Verfahren.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Anspruchsvoraussetzungen ([Art. 82 Abs. 1 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

1. **Verstoß gegen die DSGVO** durch Verantwortlichen oder Auftragsverarbeiter (für Letzteren nur bei Verstoß gegen eigene Pflichten oder Weisungen, Art. 82 Abs. 2).
2. **Schaden**, materiell oder immateriell.
3. **Kausalität** zwischen Verstoß und Schaden.
4. **Verschulden** wird vermutet; Entlastung nach Art. 82 Abs. 3.

Der Verstoß allein ist kein Schaden; der Kläger muss einen Schaden nachweisen, eine Erheblichkeitsschwelle gibt es aber nicht (EuGH, Urt. v. 04.05.2023 – C-300/21, *Österreichische Post*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.05.2023&Aktenzeichen=C-300/21)).

### 2. Schaden

- **Kontrollverlust:** Schon der kurzzeitige Verlust der Kontrolle über eigene Daten ist ein immaterieller Schaden; weitere Folgen müssen nicht hinzukommen. Für den bloßen Kontrollverlust ist eine Größenordnung von **100 EUR** nicht zu beanstanden (BGH, Urt. v. 18.11.2024 – VI ZR 10/24, Leitentscheidung Scraping, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=18.11.2024&Aktenzeichen=VI%20ZR%2010/24)).
- **Befürchtung des Missbrauchs:** Eine begründete Angst vor missbräuchlicher Verwendung kann selbst ein Schaden sein; das Gericht prüft, ob sie unter den Umständen begründet ist (EuGH, Urt. v. 14.12.2023 – C-340/21, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=14.12.2023&Aktenzeichen=C-340/21)).
- **Negative Gefühle** (Ärger, Sorge) können Schaden sein, wenn sie nachgewiesen werden (EuGH, Urt. v. 04.09.2025 – C-655/23, *Quirin Privatbank*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.09.2025&Aktenzeichen=C-655/23)).
- **Materiell:** Kosten für Kartensperre, Identitätsschutz, Verdienstausfall, Anwaltskosten der Vorkorrespondenz.

### 3. Kausalität und Entlastung

- Der Schaden muss **auf dem Verstoß** beruhen; bei Datenlecks prüfen, ob die Daten ohnehin öffentlich waren (bei Scraping: Telefonnummer vs. öffentliches Profil).
- Ein unbefugter Zugriff Dritter beweist für sich allein nicht, dass die TOM unzureichend waren (C-340/21); der Verantwortliche trägt aber die Beweislast für die Geeignetheit seiner Maßnahmen. ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=14.12.2023&Aktenzeichen=C-340/21))
- **Art. 82 Abs. 3:** Entlastung nur, wenn der Verantwortliche beweist, dass er in keinerlei Hinsicht verantwortlich ist; der Hinweis, ein Mitarbeiter habe Weisungen missachtet, genügt nicht (EuGH, Urt. v. 11.04.2024 – C-741/21, *juris*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=11.04.2024&Aktenzeichen=C-741/21)).
- **Eigenes Verhalten:** Ist das Verhalten der betroffenen Person die maßgebliche Ursache, entfällt der Anspruch (EuGH, Urt. v. 19.03.2026 – C-526/24, *Brillen Rottler*, Pressemitteilung Nr. 38/26). ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24))

### 4. Höhe

- Funktion: Ausgleich, **keine Strafe**; Schwere des Verstoßes und Verschuldensgrad erhöhen den Betrag nicht als solche (EuGH, Urt. v. 21.12.2023 – C-667/21, *Krankenversicherung Nordrhein* `[unverifiziert – prüfen]`).
- Orientierung: bloßer Kontrollverlust ~100 EUR (BGH VI ZR 10/24); Kontrollverlust bei sensiblen Beschäftigtendaten 200 EUR (BAG, Urt. v. 08.05.2025 – 8 AZR 209/21, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=08.05.2025&Aktenzeichen=8%20AZR%20209/21)); höhere Beträge nur bei nachgewiesenen Folgen (Missbrauch, Bloßstellung, Gesundheitsdaten).
- Schätzung nach § 287 ZPO; mehrere Verstöße nicht schematisch addieren.

### 5. Missbrauchseinwand

Wer Anspruchsgrundlagen künstlich herbeiführt (Massenanfragen mit Klageankündigung, gezieltes Provozieren von Verstößen), dem kann Rechtsmissbrauch entgegengehalten werden; der Verantwortliche muss die missbräuchliche Absicht beweisen (C-526/24). Indizien sammeln: Serienkläger, Musterschreiben, Zeitpunkt. ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24))

### 6. Prozessuales

- **Gerichtsstand:** auch am gewöhnlichen Aufenthaltsort der betroffenen Person ([§ 44 Abs. 1 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__44.html)); für Beschäftigte die Arbeitsgerichte.
- **Feststellungsantrag** für künftige Schäden nur bei Möglichkeit eines Schadenseintritts (BGH VI ZR 10/24). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=18.11.2024&Aktenzeichen=VI%20ZR%2010/24))
- **Unterlassung:** Die DSGVO selbst gewährt keinen Unterlassungsanspruch; nationales Recht (§§ 823, 1004 BGB analog) kann ihn vorsehen (C-655/23). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.09.2025&Aktenzeichen=C-655/23))
- **Massenverfahren:** Abhilfeklage nach VDuG durch qualifizierte Verbände möglich.
- **Verjährung:** regelmäßig drei Jahre (§§ 195, 199 BGB) `[unverifiziert – Anwendbarkeit prüfen]`.

## Ausgabeformat

```
ART.-82-PRÜFUNG — <Mandat> — <Kläger- / Beklagtensicht> — <Datum>

I.    Verstoß                      Norm: <Art. …> | Beleg: <…>
II.   Schaden
      Kontrollverlust              [dargelegt / nicht]
      Befürchtung Missbrauch       [begründet / unbegründet]
      materiell                    <Posten, Betrag>
III.  Kausalität                   [✅ / ⚠️ Daten ohnehin öffentlich / ❌]
IV.   Entlastung Art. 82 Abs. 3    [möglich / nicht]  Begründung: <…>
V.    Missbrauchseinwand           [kein Anhalt / Indizien: <…>]
VI.   Höhe                         Spanne: <…> EUR  Begründung (Vergleichsfälle): <…>
VII.  Prozess                      Gerichtsstand § 44 BDSG: <…> | Feststellung | Unterlassung
VIII. Empfehlung                   [Klage / Vergleich bis <…> EUR / Abwehr]
```

## Risiken / typische Fehler

- **Schaden nicht dargelegt:** Nur der Verstoß wird vorgetragen; ohne individuellen Vortrag zum Kontrollverlust oder zu Ängsten scheitert die Klage.
- **Strafschadensersatz** gefordert oder zugesprochen → Art. 82 hat Ausgleichsfunktion.
- **Entlastung über Mitarbeiterverschulden** versucht → reicht nach C-741/21 nicht. ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=11.04.2024&Aktenzeichen=C-741/21))
- **Kausalität** bei ohnehin öffentlichen Daten nicht geprüft.
- **Missbrauchseinwand ohne Belege** erhoben → Beweislast liegt beim Verantwortlichen.
- **Massenschaden unterschätzt:** 100 EUR je Person × Zahl der Betroffenen, plus Verfahrenskosten; frühzeitige Vergleichsstrategie und Rückstellung prüfen.
- **Gerichtsstand** am Wohnsitz des Klägers (§ 44 BDSG) übersehen.

## Quellen

### Statute

- [Art. 82 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 80 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- [§ 44 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__44.html)
- [§ 287 ZPO](https://www.gesetze-im-internet.de/zpo/__287.html), [§ 195 BGB](https://www.gesetze-im-internet.de/bgb/__195.html), [§ 199 BGB](https://www.gesetze-im-internet.de/bgb/__199.html)

### Rechtsprechung (verifiziert über dejure.org bzw. EuGH-Pressemitteilung, Stand 12/2026)

- EuGH, Urt. v. 19.03.2026 – C-526/24, *Brillen Rottler* (Missbrauch, eigenes Verhalten) ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24))
- EuGH, Urt. v. 04.09.2025 – C-655/23, *Quirin Privatbank* (negative Gefühle, Unterlassung) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.09.2025&Aktenzeichen=C-655/23))
- BAG, Urt. v. 08.05.2025 – 8 AZR 209/21 (200 EUR) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=08.05.2025&Aktenzeichen=8%20AZR%20209/21))
- BGH, Urt. v. 18.11.2024 – VI ZR 10/24 (Kontrollverlust, 100 EUR) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=18.11.2024&Aktenzeichen=VI%20ZR%2010/24))
- EuGH, Urt. v. 11.04.2024 – C-741/21, *juris* (Entlastung Art. 82 Abs. 3) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=11.04.2024&Aktenzeichen=C-741/21))
- EuGH, Urt. v. 14.12.2023 – C-340/21 (Befürchtung als Schaden) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=14.12.2023&Aktenzeichen=C-340/21))
- EuGH, Urt. v. 04.05.2023 – C-300/21, *Österreichische Post* (keine Erheblichkeitsschwelle) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.05.2023&Aktenzeichen=C-300/21))
