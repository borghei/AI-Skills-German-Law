---
name: gmbh-geschaeftsfuehrerhaftung
description: "Prüft die Haftung des GmbH-Geschäftsführers: Innenhaftung § 43 GmbHG, Zahlungsverbot § 15b InsO (früher § 64 GmbHG), Insolvenzverschleppung § 15a InsO, Steuer- und Sozialabgaben. Use when ein Geschäftsführer in Anspruch genommen wird oder die GmbH in der Krise ist."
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

# /gesellschaftsrecht:gmbh-geschaeftsfuehrerhaftung

## Zweck

Die Haftung des GmbH-Geschäftsführers ist das häufigste Hochrisiko-Mandat im Gesellschaftsrecht: Innenhaftung gegenüber der Gesellschaft, Erstattungspflicht für Zahlungen nach Insolvenzreife, Außenhaftung gegenüber Neugläubigern, Steuer- und Sozialversicherungshaftung und Strafbarkeit. Der Skill ordnet die Anspruchsgrundlagen zeitlich (vor, in, nach der Krise) und baut die Verteidigung auf.

> **Rechtsstand: Dezember 2026.** [§ 64 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__64.html) ist seit 01.01.2021 weggefallen (SanInsFoG); Zahlungsverbot und Erstattungspflicht stehen rechtsformübergreifend in [§ 15b InsO](https://www.gesetze-im-internet.de/inso/__15b.html). § 64 GmbHG a.F. gilt nur noch für Zahlungen vor diesem Datum. Antragsfristen nach § 15a Abs. 1 InsO: drei Wochen (Zahlungsunfähigkeit), sechs Wochen (Überschuldung); Prognosezeitraum der Fortführungsprognose nach § 19 Abs. 2 InsO zwölf Monate.

## Zuerst klären

Am stärksten bestimmt der Zeitpunkt der Insolvenzreife das Ergebnis, weil er die Haftungsregime trennt. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Eintritt von Zahlungsunfähigkeit oder Überschuldung (Datum, Beleg):** entscheidet über § 15b InsO, § 15a InsO und die Privilegierung von Zahlungen.
- **Anspruchsteller (Gesellschaft, Insolvenzverwalter, Gläubiger, Finanzamt, Einzugsstelle):** bestimmt Anspruchsgrundlage, Verjährung und Verzichtbarkeit.
- **Konkrete Handlung (Zahlung, Bestellung auf Kredit, Investition, unterlassene Kontrolle):** trägt Pflichtverletzung und Schaden.
- **Ressortverteilung, Weisungen, Entlastung, D&O-Police:** sind die Verteidigungslinien.

Hilfreich, aber nicht entscheidend: Anstellungsvertrag, Liquiditätsplanung, Protokolle der Gesellschafterversammlung.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Anspruchsgrundlagen

**Innenhaftung (gegenüber der GmbH, in der Insolvenz geltend gemacht vom Verwalter):**

1. **[§ 43 Abs. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__43.html)** – Schadensersatz bei Pflichtverletzung; mehrere Geschäftsführer haften **solidarisch**. Maßstab: Sorgfalt eines ordentlichen Geschäftsmannes (§ 43 Abs. 1).
2. **§ 43 Abs. 3 GmbHG** – Ersatz verbotener Auszahlungen entgegen § 30 GmbHG; Weisung der Gesellschafter entlastet nicht, soweit der Ersatz zur Gläubigerbefriedigung nötig ist. Detail: `/gesellschaftsrecht:kapitalerhaltung`.
3. **§ 15b Abs. 1, 4 InsO** – Erstattung von Zahlungen nach Eintritt der Zahlungsunfähigkeit oder Überschuldung (für Altfälle § 64 S. 1 GmbHG a.F.).
4. **§ 15b Abs. 5 InsO** – Zahlungen an Gesellschafter, die zur Zahlungsunfähigkeit führen mussten (früher § 64 S. 3 GmbHG a.F.).

**Außenhaftung (gegenüber Dritten):**

1. **[§ 823 Abs. 2 BGB](https://www.gesetze-im-internet.de/bgb/__823.html) i. V. m. § 15a InsO** – Insolvenzverschleppung: Altgläubiger erhalten den Quotenschaden, Neugläubiger (Vertrag nach Insolvenzreife) das negative Interesse.
2. **§ 823 Abs. 2 BGB i. V. m. § 263 StGB** – Eingehungsbetrug bei Bestellung auf Kredit trotz erkannter Zahlungsunfähigkeit; [§ 826 BGB](https://www.gesetze-im-internet.de/bgb/__826.html) in krassen Fällen.
3. **[§ 69 AO](https://www.gesetze-im-internet.de/ao_1977/__69.html) i. V. m. § 34 AO** – Haftung für nicht abgeführte Steuern (Lohnsteuer!).
4. **§ 823 Abs. 2 BGB i. V. m. [§ 266a StGB](https://www.gesetze-im-internet.de/stgb/__266a.html)** – nicht abgeführte Arbeitnehmerbeiträge zur Sozialversicherung (Abführungspflicht nach § 28e SGB IV).

### 2. Pflichtprogramm und Business Judgment Rule

Bei **unternehmerischen Entscheidungen** gilt der Rechtsgedanke des [§ 93 Abs. 1 S. 2 AktG](https://www.gesetze-im-internet.de/aktg/__93.html) auch für den GmbH-Geschäftsführer: keine Pflichtverletzung, wenn er vernünftigerweise annehmen durfte, auf Grundlage angemessener Information, ohne Sonderinteressen und zum Wohl der Gesellschaft zu handeln. Das unternehmerische Ermessen geht auf BGH, Urt. v. 21.04.1997 – II ZR 175/95, BGHZ 135, 244, *ARAG/Garmenbeck* zurück ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=21.04.1997&Aktenzeichen=II%20ZR%20175/95); Kern der Entscheidung: Pflicht des Aufsichtsrats, Ansprüche gegen den Vorstand zu prüfen und zu verfolgen). Gesetzes- und Satzungsverstöße sind nie gedeckt (Legalitätspflicht).

**Beweislast:** Die Gesellschaft legt ein möglicherweise pflichtwidriges Verhalten und den Schaden dar; der Geschäftsführer muss beweisen, dass er pflichtgemäß gehandelt hat, ihn kein Verschulden trifft oder der Schaden auch bei pflichtgemäßem Verhalten eingetreten wäre (BGH, Urt. v. 04.11.2002 – II ZR 224/00, BGHZ 152, 280, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=04.11.2002&Aktenzeichen=II%20ZR%20224/00)).

### 3. Krise: Zahlungsverbot § 15b InsO

Nach Eintritt der **Zahlungsunfähigkeit** ([§ 17 InsO](https://www.gesetze-im-internet.de/inso/__17.html)) oder **Überschuldung** ([§ 19 InsO](https://www.gesetze-im-internet.de/inso/__19.html)) darf der Geschäftsführer keine Zahlungen mehr leisten (§ 15b Abs. 1 InsO). Ausnahmen:

- Zahlungen im **ordnungsgemäßen Geschäftsgang**, v. a. zur Aufrechterhaltung des Betriebs (Löhne, Energie, Miete), gelten als sorgfaltsgemäß (Abs. 2), innerhalb der Antragsfrist aber **nur, solange** der Geschäftsführer Sanierung oder Insolvenzantrag ernsthaft betreibt.
- **Nach Ablauf der Antragsfrist** ohne Antrag sind Zahlungen in der Regel pflichtwidrig (Abs. 3).
- Zahlungen zwischen Antrag und Eröffnung mit Zustimmung des vorläufigen Insolvenzverwalters sind privilegiert (Abs. 2 S. 3).

**Rechtsfolge:** Erstattung der Zahlungen (Abs. 4 S. 1); der Geschäftsführer kann einen **geringeren Gesamtgläubigerschaden** nachweisen (Abs. 4 S. 2), etwa durch eine in die Masse gelangte Gegenleistung. Verzicht und Vergleich der Gesellschaft sind unwirksam (Abs. 4 S. 4). Verjährung fünf Jahre (Abs. 7). Steuerzahlungen in der Antragsfrist sind kein Pflichtverstoß gegenüber dem Fiskus, wenn die Antragspflicht erfüllt wird (Abs. 8).

### 4. Insolvenzantragspflicht ([§ 15a InsO](https://www.gesetze-im-internet.de/inso/__15a.html))

- Antrag ohne schuldhaftes Zögern, spätestens **3 Wochen** nach Zahlungsunfähigkeit, **6 Wochen** nach Überschuldung.
- Die Fristen sind Höchstfristen; steht fest, dass die Sanierung scheitert, ist sofort zu stellen.
- Strafbarkeit § 15a Abs. 4 InsO (Vorsatz), Abs. 5 (Fahrlässigkeit); Inhabilität als Geschäftsführer für fünf Jahre nach Verurteilung ([§ 6 Abs. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__6.html)).
- Bei Führungslosigkeit trifft die Pflicht auch die Gesellschafter (§ 15a Abs. 3 InsO).

### 5. Verteidigungslinien

- **Business Judgment Rule** (Ziff. 2) und Nachweis der Sorgfalt.
- **Entlastung** durch Gesellschafterbeschluss ([§ 46 Nr. 5 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__46.html)): wirkt nur für Vorgänge, die den Gesellschaftern bei Beschlussfassung erkennbar waren; nicht gegen § 43 Abs. 3 GmbHG und § 15b InsO, soweit Gläubiger betroffen sind.
- **Weisung** der Gesellschafterversammlung: entlastet bei § 43 Abs. 2, nicht bei § 43 Abs. 3 und § 15b Abs. 4 S. 3 InsO.
- **Verjährung:** § 43 Abs. 4 GmbHG fünf Jahre ab Entstehung; § 15b Abs. 7 InsO fünf Jahre.
- **Ressortverteilung:** begrenzt die Haftung auf Überwachung, nie bei Krisen- und Antragspflichten (Gesamtverantwortung).
- **D&O-Versicherung:** Deckung, Ausschlüsse (wissentliche Pflichtverletzung), Claims-made-Prinzip und Anzeigefristen prüfen; ob § 15b-Ansprüche gedeckt sind, hängt vom Bedingungswerk ab.
- **Mitverschulden** der Gesellschaft (§ 254 BGB): gegenüber der eigenen Gesellschaft nur ausnahmsweise; Fehlverhalten anderer Organmitglieder wird der GmbH nicht zugerechnet `[unverifiziert – prüfen]`.

## Ausgabeformat

```
GF-HAFTUNGS-PRÜFUNG — <Mandat> — <Datum>

I.    Zeitliche Einordnung / Krise     Insolvenzreife ab: <Datum, Beleg>
                                       Antragsfrist § 15a InsO bis: <Datum>
II.   Anspruchsgrundlagen
      Innen: § 43 Abs. 2 / Abs. 3 GmbHG, § 15b Abs. 4 / Abs. 5 InsO (Altfälle § 64 GmbHG a.F.)
      Außenhaftung: § 823 Abs. 2 BGB i. V. m. § 15a InsO / § 263 StGB / § 266a StGB, § 69 AO
III.  Pflichtverletzung                Tatbestand: <…> | Verschulden: <…>
IV.   Business Judgment Rule           [✅ / ❌ — Begründung]
V.    Schaden / Höhe                   <je Anspruchsteller; Gesamtgläubigerschaden?>
VI.   Verteidigung
      - Entlastung § 46 Nr. 5          [vorhanden / nicht / nicht wirksam für <…>]
      - Verjährung                     [eingetreten / nicht]
      - D&O                            [Deckung / Ausschluss / Anzeige bis <…>]
      - Mitverschulden § 254           [möglich / nicht]
VII.  Strafrechtliches Risiko § 15a Abs. 4, 5 InsO, § 266a StGB  [🟢 / 🟡 / 🔴]

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Insolvenzantragsfrist § 15a InsO übersehen** oder als „Schonfrist“ ausgeschöpft, obwohl Sanierung aussichtslos ist → Strafbarkeit, Außenhaftung gegenüber Neugläubigern, Inhabilität.
- **Zahlungen in der Krise** ohne Prüfung gegen § 15b InsO → persönliche Erstattungspflicht, die die GmbH nicht erlassen kann.
- **§ 64 GmbHG als geltendes Recht zitiert** → für Zahlungen ab 01.01.2021 gilt § 15b InsO.
- **Bestellung auf Kredit trotz Zahlungsunfähigkeit** → Eingehungsbetrug, persönliche Haftung gegenüber dem Lieferanten.
- **Entlastung überschätzt:** Beschluss erfasst den Vorgang nicht oder wirkt nicht gegen Gläubigerschutzansprüche.
- **D&O-Deckung als Selbstläufer betrachtet** → Ausschlüsse und Anzeigeobliegenheiten einzeln prüfen.
- **Mitverschulden** der Gesellschaft vorschnell angenommen → greift gegenüber der eigenen GmbH kaum.
- **Lohnsteuer und Sozialversicherung vergessen:** § 69 AO und § 266a StGB treffen den Geschäftsführer persönlich, auch in der Krise.

## Quellen

### Statute

- [§ 6 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__6.html), [§ 43 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__43.html), [§ 46 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__46.html), [§ 64 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__64.html) (weggefallen)
- [§ 30 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__30.html), [§ 31 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__31.html)
- [§ 15a InsO](https://www.gesetze-im-internet.de/inso/__15a.html), [§ 15b InsO](https://www.gesetze-im-internet.de/inso/__15b.html), [§ 17 InsO](https://www.gesetze-im-internet.de/inso/__17.html), [§ 19 InsO](https://www.gesetze-im-internet.de/inso/__19.html)
- [§ 823 BGB](https://www.gesetze-im-internet.de/bgb/__823.html), [§ 826 BGB](https://www.gesetze-im-internet.de/bgb/__826.html)
- [§ 34 AO](https://www.gesetze-im-internet.de/ao_1977/__34.html), [§ 69 AO](https://www.gesetze-im-internet.de/ao_1977/__69.html)
- [§ 266a StGB](https://www.gesetze-im-internet.de/stgb/__266a.html), [§ 28e SGB IV](https://www.gesetze-im-internet.de/sgb_4/__28e.html)
- [§ 93 AktG](https://www.gesetze-im-internet.de/aktg/__93.html) (Rechtsgedanke)

### Kommentare

- Altmeppen, GmbHG, 11. Aufl. 2023, § 43 Rn. 1 ff.
- Fleischer, in: MüKoGmbHG, 4. Aufl. 2023, § 43 Rn. 1 ff. `[unverifiziert – Auflage prüfen]`

### Rechtsprechung

- BGH, Urt. v. 04.11.2002 – II ZR 224/00, BGHZ 152, 280 (Beweislast), verifiziert über dejure.org
- BGH, Urt. v. 21.04.1997 – II ZR 175/95, BGHZ 135, 244 (*ARAG/Garmenbeck*), verifiziert über dejure.org
- BGH, Urt. v. 16.03.2009 – II ZR 280/07, NJW 2009, 2127 (§ 64 GmbHG a.F.) `[unverifiziert – prüfen]`
