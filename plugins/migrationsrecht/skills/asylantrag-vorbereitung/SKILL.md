---
name: asylantrag-vorbereitung
description: "Bereitet Asylantrag und BAMF-Anhörung (§ 25 AsylG) nach GEAS vor: Zuständigkeit (VO (EU) 2024/1351), internationaler Schutz (§ 3 AsylG, VO (EU) 2024/1347), Folgeantrag (§ 71 AsylG). Use when jemand Asyl beantragen will, eine BAMF-Anhörung ansteht oder ein Folgeantrag erwogen wird."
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

# /migrationsrecht:asylantrag-vorbereitung

## Zweck

Der Skill bereitet einen Asylantrag und die BAMF-Anhörung nach § 25 AsylG vor: Dublin-Vorprüfung der Zuständigkeit (VO (EU) 2024/1351; Altfälle VO (EU) Nr. 604/2013), Triage der Schutzformen (Flüchtlingseigenschaft → Asylberechtigung Art. 16a GG → subsidiärer Schutz → Abschiebungsverbote § 60 V/VII AufenthG; der internationale Schutz richtet sich nach § 3 AsylG iVm VO (EU) 2024/1347), Strukturierung der Verfolgungsgeschichte und Aufbereitung der Beweismittel. Er adressiert ferner den Folgeantrag § 71 AsylG bei neuer Sachlage. Er ersetzt **nicht** die persönliche Anhörung; er strukturiert sie.

> **Rechtsstand: Dezember 2026.** Seit 12.06.2026 gilt das reformierte GEAS: VO (EU) 2024/1351 (AMMR, Nachfolger von Dublin III), VO (EU) 2024/1348 (Asylverfahrens-VO), VO (EU) 2024/1347 (Anerkennungs-VO). Das GEAS-Anpassungsgesetz v. 23.04.2026 (BGBl. 2026 I Nr. 111) hat §§ 3a–3e und 4 AsylG gestrichen; § 3 AsylG nF verweist für den internationalen Schutz auf Kapitel III bis VI VO (EU) 2024/1347. Für vor dem 12.06.2026 registrierte Anträge gelten weiter VO (EU) Nr. 604/2013 (Art. 84 Abs. 2 VO (EU) 2024/1351) und RL 2013/32/EU (Art. 79 Abs. 3 VO (EU) 2024/1348); dort sind §§ 3a–3e, 4 AsylG aF und RL 2011/95/EU als Altrecht zu prüfen.

## Zuerst klären

Das Ergebnis hängt vor allem von der Verfolgungsgeschichte und vom Einreiseweg ab. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Verfolgungsgeschichte chronologisch (Wer? Wann? Wo? Was? Warum?) mit Staatsangehörigkeit, Herkunftsort, Volkszugehörigkeit und Religion:** entscheidet die Schutzform-Triage zwischen Flüchtlingseigenschaft und subsidiärem Schutz (§ 3 AsylG iVm VO (EU) 2024/1347), Art. 16a GG und § 60 V/VII AufenthG.
- **Datum der Antragsregistrierung, Einreisedatum, Einreiseweg (insb. EU-Mitgliedstaaten) und Eurodac-Treffer:** entscheiden, ob AMMR oder (Altfall vor 12.06.2026) Dublin III gilt und ob Deutschland überhaupt zuständig ist.
- **Verfahrensstand BAMF (Antragseinreichung § 14, Anhörungstermin, Bescheid) und bei Folgeantrag neue Sachlage mit Datum der Kenntnis:** bestimmen, ob Anhörung, Bescheidfolgen oder die Zulässigkeit des Folgeantrags (§ 71 AsylG iVm Art. 55, 56 VO (EU) 2024/1348) im Vordergrund stehen.

Hilfreich, aber nicht entscheidend: Geburtsdatum, Beweismittel (Atteste, Dokumente, Zeugenangaben, Länderberichte, Fotos), Gesundheitszustand mit psychischen oder körperlichen Erkrankungen und traumatherapeutischen Befunden.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Antragstellung und Zuständigkeit

- **Asylantrag § 13 AsylG**: schriftlich oder mündlich; gilt zugleich als Asylgesuch
- **Einreichung beim BAMF § 14 AsylG**: persönlich bei der Außenstelle des Bundesamts
- **Aufenthaltsgestattung § 55 AsylG** entsteht kraft Gesetz mit Asylgesuch
- Sprachmittler nach § 17 AsylG; Mandantenkommunikation idR über Dolmetscher

### 2. Dublin-Vorprüfung (VO (EU) 2024/1351; Altfälle VO (EU) Nr. 604/2013)

- **Regime bestimmen**: Registrierung ab 12.06.2026 → AMMR; vorher → Dublin III (Art. 84 Abs. 2 VO (EU) 2024/1351)
- **Zuständigkeitskriterien** (Familienkriterien, Visum/Aufenthaltstitel, irreguläre Einreise; Dublin III: Art. 7 ff.; AMMR: Art. 24–33 VO (EU) 2024/1351, u. a. Art. 25 unbegleitete Minderjährige, Art. 26–28 Familie, Art. 29 Aufenthaltstitel/Visum, Art. 33 Einreise; Überstellungsfrist 6 Monate, Art. 46)
- **Eurodac-Treffer** in anderem Mitgliedstaat? – Wiederaufnahmegesuch / Aufnahmegesuch
- **Selbsteintritt (Ermessensklausel Art. 35 Abs. 1 VO (EU) 2024/1351; Altfälle Art. 17 Dublin III)**: politische Souveränität DE; in Praxis bei systemischen Mängeln (EuGH, Urt. v. 21.12.2011 – verb. Rs. C-411/10, C-493/10, N.S. u.a., [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2011-12-21&Aktenzeichen=C-411/10); EuGH, Urt. v. 19.03.2019 – Rs. C-163/17, Jawo, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2019-03-19&Aktenzeichen=C-163/17)) oder bei Familieneinheit
- **Überstellungsfristen Art. 46 VO (EU) 2024/1351**: **6 Monate** ab Annahme des Gesuchs; bis **1 Jahr** bei Haft; bis **3 Jahre** bei Flucht. Fristablauf = Zuständigkeitsübergang auf DE. Altfälle Art. 29 Dublin III: 6 / 12 / 18 Monate.
- Überstellungsentscheidung (Art. 42 Abs. 1 VO (EU) 2024/1351) mit Abschiebungsanordnung § 34a Abs. 1 AsylG → **1 Woche** Eilantrag § 80 V VwGO iVm § 34a Abs. 3 AsylG

### 3. Schutzformen-Triage

**Vorrangig prüfen (Standardreihenfolge BAMF):**

- **a) Flüchtlingseigenschaft § 3 AsylG iVm VO (EU) 2024/1347** (Altfälle: §§ 3–3e AsylG aF, RL 2011/95/EU)
  - **Verfolgungsgründe Art. 10**: Rasse, Religion, Nationalität, politische Überzeugung, Zugehörigkeit zu sozialer Gruppe
  - **Verfolgungshandlungen Art. 9** (schwerwiegende Menschenrechtsverletzungen)
  - **Akteure Art. 6 / Schutzakteure Art. 7**: Staat, Parteien/Organisationen, nichtstaatliche Akteure (wenn Staat/internat. Org. nicht schutzfähig oder schutzwillig)
  - **Interne Schutzalternative Art. 8**: kein Schutz, wenn vernünftigerweise in anderen Landesteil ausweichbar
- **b) Asylberechtigung Art. 16a GG**
  - **Subsidiär gegenüber dem internationalen Schutz** und wegen **Drittstaatenregelung Art. 16a II GG / § 26a AsylG** in der Praxis selten einschlägig (Einreise aus EU = sicherer Drittstaat)
- **c) Subsidiärer Schutz nach VO (EU) 2024/1347** (ernsthafter Schaden, Art. 15; Altfälle § 4 AsylG aF)
  - **Ernsthafter Schaden**: (1) Todesstrafe, (2) Folter/unmenschliche oder erniedrigende Behandlung, (3) ernsthafte individuelle Bedrohung des Lebens / der Unversehrtheit infolge willkürlicher Gewalt im internen / internationalen bewaffneten Konflikt (EuGH, Urt. v. 17.02.2009 – Rs. C-465/07, Elgafaji, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2009-02-17&Aktenzeichen=C-465/07))
- **d) Nationale Abschiebungsverbote**
  - **§ 60 V AufenthG**: Verstoß gegen EMRK (idR Art. 3) im Zielstaat
  - **§ 60 VII S. 1 AufenthG**: erhebliche konkrete Gefahr für Leib, Leben, Freiheit
  - **§ 60 VII S. 3, 4 AufenthG**: krankheitsbedingte Gefahr – **wesentliche Verschlechterung**; **qualifizierte ärztliche Bescheinigung** nach § 60a IIc, IId AufenthG erforderlich

### 4. Verfolgungsgeschichte strukturieren

Anforderungen an die Glaubhaftigkeit: **schlüssig, widerspruchsfrei, detailreich, ohne Suggestion**. Strukturieren entlang:

- Chronologisch (vor / während / nach den Ereignissen)
- Akteur (Wer hat verfolgt?)
- Verfolgungsgrund Art. 10 VO (EU) 2024/1347 (Rasse / Religion / politische Überzeugung etc.)
- Beweismittel pro Sachverhaltsknoten

**Wichtig:** Der Drafter **erfindet keine Fakten** und gibt **keine vorformulierten Antworten** für die Anhörung. Er strukturiert nur, was vom Mandanten kommt. Dolmetscher zwingend erforderlich.

### 5. Anhörungsvorbereitung § 25 AsylG

- Aufklärung des Mandanten über Ablauf, Dauer, Rolle des Dolmetschers, Mitwirkungspflicht § 15 AsylG
- Trauma-sensible Vorbereitung (Pausen, ggf. weibliche Anhörerin / Dolmetscherin nach § 17a)
- Hinweis: Niederschrift und Aufzeichnung nach Art. 14 VO (EU) 2024/1348 – Inhalt prüfen und Korrekturen sofort anbringen `[unverifiziert – nationale Ausgestaltung in § 25 AsylG nF prüfen]`
- Beweismittel / Atteste vor der Anhörung beim BAMF einreichen

### 6. Folgeantrag § 71 AsylG

- **Begriff und Prüfung**: § 71 Abs. 1 AsylG nF iVm Art. 3 Nr. 19, Art. 55, 56 VO (EU) 2024/1348 – erste Prüfung auf neue Elemente oder Erkenntnisse
- **Frist**: Art. 55 VO (EU) 2024/1348 enthält keine Dreimonatsfrist; ob § 51 III VwVfG daneben fortgilt `[unverifiziert – prüfen]`. Altfälle: § 71 AsylG aF iVm § 51 I–III VwVfG, **3 Monate ab Kenntnis**
- Kein Anspruch auf Anhörung; aber Möglichkeit einer schriftlichen Stellungnahme
- Risiko: Ablehnung als unzulässig (§ 29 Abs. 1 AsylG, Art. 38 Abs. 2 VO (EU) 2024/1348) → 1-Wochen-Eilantrag bei Abschiebungsandrohung

### 7. Bescheid-Ausblick und Folgefristen

- Stattgabe → Aufenthaltserlaubnis § 25 I (Asyl), II (Flüchtling / subsidiärer Schutz), III (Abschiebungsverbot) AufenthG
- Ablehnung als unbegründet § 31 II → **2 Wochen** Klagefrist § 74 I AsylG; aufschiebende Wirkung nur nach Art. 68 VO (EU) 2024/1348 (§ 75 AsylG nF)
- Ablehnung als **offensichtlich unbegründet § 30** (iVm Art. 42 Abs. 1 VO (EU) 2024/1348) → **1 Woche** Klage und Eilantrag § 36 Abs. 2 AsylG
- Überstellung (Abschiebungsanordnung § 34a Abs. 1) → **1 Woche** Eilantrag § 34a Abs. 3 AsylG

## Quellen und Zitierweise

Verbindlich: [`../../../references/zitierweise.md`](https://github.com/borghei/AI-Skills-German-Law/blob/main/docs/references/zitierweise.md).

### Statute

- [§ 3 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__3.html) (nF: Zuerkennung des internationalen Schutzes nach VO (EU) 2024/1347)
- §§ 3a–3e, 4 AsylG aF (gestrichen zum 12.06.2026; nur Altfälle)
- [§ 13 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__13.html), [§ 14](https://www.gesetze-im-internet.de/asylvfg_1992/__14.html) (Antragstellung)
- [§ 17 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__17.html) (Sprachmittler)
- [§ 25 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__25.html) (Anhörung)
- [§ 29 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__29.html) (Unzulässigkeit)
- [§ 30 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__30.html) (offensichtlich unbegründet)
- [§ 34, § 34a, § 36 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__36.html) (Abschiebungsandrohung / -anordnung / Eilrechtsschutz)
- [§ 71 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__71.html) (Folgeantrag)
- [§ 74 AsylG](https://www.gesetze-im-internet.de/asylvfg_1992/__74.html) (Klagefrist)
- [§ 60 AufenthG](https://www.gesetze-im-internet.de/aufenthg_2004/__60.html) (Abschiebungsverbote V, VII)
- [Art. 16a GG](https://www.gesetze-im-internet.de/gg/art_16a.html)
- [VO (EU) 2024/1351](https://eur-lex.europa.eu/eli/reg/2024/1351/oj?locale=de) (AMMR; Art. 35 Ermessensklauseln, Art. 46 Überstellungsfristen, Art. 84 Übergang)
- [VO (EU) 2024/1348](https://eur-lex.europa.eu/eli/reg/2024/1348/oj?locale=de) (Asylverfahrens-VO; Art. 13, 14 Anhörung, Art. 38 Unzulässigkeit, Art. 42 beschleunigtes Verfahren, Art. 55, 56 Folgeanträge, Art. 67, 68 Rechtsbehelf)
- [VO (EU) 2024/1347](https://eur-lex.europa.eu/eli/reg/2024/1347/oj?locale=de) (Anerkennungs-VO; Art. 6–10)
- GEAS-Anpassungsgesetz v. 23.04.2026, BGBl. 2026 I Nr. 111
- Altfälle: [VO (EU) Nr. 604/2013](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32013R0604) (Dublin III), [RL 2011/95/EU](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32011L0095) (Qualifikations-RL), [RL 2013/32/EU](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32013L0032) (Asylverfahrens-RL)
- GFK 1951 + Zusatzprotokoll 1967

### Kommentare

- Marx, AsylG, 11. Aufl. 2024, § 3 Rn. 1 ff. / § 4 Rn. 1 ff. / § 25 Rn. 1 ff.
- Bergmann, in: Bergmann/Dienelt, AuslR, Stand 2024, § 3 AsylG Rn. 1 ff.
- GK-AsylG, Stand 2024, § 25 Rn. 1 ff. / § 29 Rn. 1 ff.
- Hofmann, in: NK-AuslR, 3. Aufl. 2023, § 60 AufenthG Rn. 1 ff.

### Rechtsprechung

1. EuGH, Urt. v. 17.02.2009 – Rs. C-465/07, Elgafaji (subsidiärer Schutz, Art. 15 lit. c RL 2004/83/EG, willkürliche Gewalt), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2009-02-17&Aktenzeichen=C-465/07)
2. EuGH, Urt. v. 21.12.2011 – verb. Rs. C-411/10, C-493/10, N.S. u.a. (systemische Mängel; ergangen noch zur Dublin-II-VO 343/2003), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2011-12-21&Aktenzeichen=C-411/10)
3. EuGH, Urt. v. 19.03.2019 – Rs. C-163/17, Jawo (Dublin III, Begriff des „Flüchtigseins", Art. 4 GRCh), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2019-03-19&Aktenzeichen=C-163/17)
4. EuGH, Urt. v. 07.11.2013 – verb. Rs. C-199/12 bis C-201/12, X, Y und Z (Verfolgung wegen sexueller Orientierung; keine Verweisung auf Verheimlichung), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=2013-11-07&Aktenzeichen=C-199/12)
5. BVerwG, Urt. v. 04.07.2019 – 1 C 33.18, NVwZ 2020, 161 (Flüchtlingsanerkennung syrischer Antragsteller; Maßstab der beachtlichen Wahrscheinlichkeit und gerichtliche Aufklärungspflicht) — Bezug auf **§ 3e AsylG (interner Schutz)** ist der Quelle nicht zu entnehmen `[unverifiziert – Einschlägigkeit für internen Schutz prüfen]`, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BVerwG&Datum=2019-07-04&Aktenzeichen=1%20C%2033.18)
6. EGMR, Urt. v. 21.01.2011 – Nr. 30696/09, M.S.S. ./. Belgien und Griechenland (Dublin, Art. 3 EMRK), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EGMR&Datum=2011-01-21&Aktenzeichen=30696/09)

## Ausgabeformat

```
GUTACHTEN — Asylantrag-Vorbereitung
Mandant: <anonymisiert, Staatsangehörigkeit, Eingangsdatum>
Stand: <Datum>

I. Sachverhalt (chronologisch, ohne Suggestion)

II. Frage(n)
    – Welche Schutzform ist tragfähig?
    – Bestehen Dublin-Risiken?
    – Welche Beweismittel sind beizubringen?

III. Kurzantwort
     – Regime: GEAS (Registrierung ab 12.06.2026) / Altfall
     – Vorrangige Schutzform: <Norm>
     – Dublin-Status: zuständig DE / Übergang nach Art. 46 AMMR (Altfall Art. 29) / Wiederaufnahmegesuch erwartet
     – Erfolgsaussicht: 🟢 / 🟡 / 🔴

IV. Rechtliche Bewertung
    1. Antragstellung § 13, § 14 AsylG
    2. Dublin-Vorprüfung VO (EU) 2024/1351 (Altfall: VO 604/2013)
       a) Zuständigkeitskriterien
       b) Überstellungsfrist Art. 46 AMMR (Altfall Art. 29)
       c) Selbsteintritt Art. 35 Abs. 1 AMMR (Altfall Art. 17)
    3. Schutzformen-Triage
       a) § 3 AsylG iVm VO (EU) 2024/1347 – Flüchtlingseigenschaft
          – Verfolgungshandlung Art. 9
          – Verfolgungsgrund Art. 10
          – Akteur Art. 6, Schutzakteur Art. 7
          – Interne Schutzalternative Art. 8
       b) Art. 16a GG (idR ausgeschlossen wg. Drittstaaten)
       c) subsidiärer Schutz nach VO (EU) 2024/1347
       d) § 60 V AufenthG (EMRK)
       e) § 60 VII AufenthG (krankheitsbedingt, qualifizierte ärztl. Bescheinigung)
    4. Beweislage und Beweismittelangebot

V. Anhörungsvorbereitung
   – Struktur der Befragung (chronologisch, akteur-, anknüpfungsmerkmalbezogen)
   – Beweismittel (Liste)
   – Dolmetscher (§ 17 AsylG)
   – Mitwirkungspflicht (§ 15 AsylG)

VI. Folgeantrag (sofern relevant)
   – Neue Sachlage / Beweise
   – Zulässigkeit § 71 AsylG iVm Art. 55, 56 VO (EU) 2024/1348 (Altfall: § 51 III VwVfG, 3 Monate ab Kenntnis)

VII. Frist-Block
   – Anhörungstermin: <Datum>
   – Dublin-Überstellungsfrist-Ablauf: <Datum>
   – Klage- / Eilantragsfrist nach Bescheid: 1 / 2 Wochen ab Zustellung

VIII. Risiken / offene Punkte
     🟢 / 🟡 / 🔴 mit Begründung

IX. Quellenverzeichnis
```

## Beispiel (gekürzt)

> **Sachverhalt:** Mandant K. (Syrien, 28 J., sunnitischer Muslim aus Idlib) reiste über Griechenland und die Balkanroute am 15.03.2024 ein, Asylgesuch am 18.03.2024. Eurodac-Treffer Kat. 1 in Griechenland. BAMF-Anhörung in 3 Wochen.
>
> **Dublin-Vorprüfung:** Altfall (Registrierung vor 12.06.2026), daher Dublin III (Art. 84 Abs. 2 VO (EU) 2024/1351). Voraussichtlich Wiederaufnahmegesuch DE → GR nach Art. 18 I lit. b Dublin III. Indes liegt zu GR EGMR-Rechtsprechung zu systemischen Mängeln vor (EGMR, Urt. v. 21.01.2011 – Nr. 30696/09, M.S.S. ./. Belgien und Griechenland, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EGMR&Datum=2011-01-21&Aktenzeichen=30696/09); aktuelle Lage zu prüfen via aktuellen Länderberichten). Argumentation für Selbsteintritt Art. 17 / Abschiebungsverbot § 60 V AufenthG iVm Art. 3 EMRK tragfähig. **Überstellungsfrist 6 Monate** ab Zustimmung GR – Mandantenkalender.
>
> **Schutzformen-Triage:** Flüchtlingseigenschaft vorrangig – Verfolgungsmerkmal politische Überzeugung / Religion (Idlib, Konflikt zwischen Regierung und nichtstaatlichen Akteuren), Akteure Staat und nichtstaatlich (Art. 6 VO (EU) 2024/1347; aF § 3c Nr. 3 AsylG). Hilfsweise subsidiärer Schutz wegen willkürlicher Gewalt im internen bewaffneten Konflikt (aF § 4 I Nr. 3 AsylG) – welches Sachrecht auf den Altfall bei Entscheidung nach dem 12.06.2026 anzuwenden ist, prüfen `[unverifiziert]`; BVerwG- und EuGH-Linie zu Syrien zu prüfen.
>
> **Risikoeinstufung:** 🟡 mittel – Dublin-Verfahren laufend.

## Risiken / typische Fehler

- **Suggestive Vorbereitung der Anhörung** (vorgegebene Antworten) → Glaubwürdigkeitsproblem, Ablehnung als offensichtlich unbegründet (§ 30 AsylG iVm Art. 42 Abs. 1 VO (EU) 2024/1348) möglich.
- **Übersehen der Überstellungsfrist** (Art. 46 AMMR: 6 Monate / bis 1 Jahr / bis 3 Jahre; Altfall Art. 29 Dublin III: 6 / 12 / 18 Monate). Bei Ablauf Zuständigkeitsübergang DE – muss prozessual geltend gemacht werden.
- **Krankheitsbedingtes Abschiebungsverbot ohne qualifizierte ärztliche Bescheinigung** § 60a IIc / IId AufenthG → wird in der Praxis fast immer abgelehnt.
- **Folgeantrag ohne neue Elemente** oder (Altfall) nach Ablauf der 3 Monate ab Kenntnis → Ablehnung als unzulässig.
- **Altrecht auf GEAS-Fall angewendet** (oder umgekehrt): Stichtag ist die Registrierung vor oder ab 12.06.2026.
- **Verstöße gegen Verfahrensgarantien** (VO (EU) 2024/1348; Altfall RL 2013/32/EU) durch BAMF (Anhörungsdauer, Pausen, Dolmetscher-Qualität) nicht protokolliert → später schwer zu rekonstruieren.
- **Einreise aus EU-Drittstaat** ausgeblendet → Art. 16a GG nach Drittstaatenregelung idR versperrt.
- **Mitwirkungspflicht § 15 AsylG** und Identitätsklärung nicht angesprochen → Bescheid wegen fehlender Mitwirkung.
