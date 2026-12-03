---
name: kapitalerhaltung
description: "Prüft, ob eine Leistung der GmbH an einen Gesellschafter gegen die Kapitalerhaltung verstößt: § 30 GmbHG, Unterbilanz, Vollwertigkeit bei Upstream-Darlehen und Cash-Pooling, Rückgewähr § 31 GmbHG, GF-Haftung § 43 Abs. 3. Use when Geld oder Sicherheiten von der GmbH an Gesellschafter fließen."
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

# /gesellschaftsrecht:kapitalerhaltung

## Zweck

Die Kapitalerhaltung ist das Kernschutzsystem des GmbH-Gläubigerschutzes: Das zur Erhaltung des Stammkapitals erforderliche Vermögen darf nicht an die Gesellschafter ausgekehrt werden. Verstöße lösen einen Rückgewähranspruch der Gesellschaft sowie eine persönliche Geschäftsführerhaftung aus. Dieser Skill prüft strukturiert, ob eine geplante oder erfolgte Leistung der GmbH an einen Gesellschafter eine **verbotene Auszahlung** im Sinne des § 30 GmbHG darstellt und welche Folgen daraus erwachsen.

> **Rechtsstand: Dezember 2026.** §§ 30, 31 GmbHG in der Fassung des MoMiG (bilanzielle Betrachtung, Vollwertigkeitsausnahme § 30 Abs. 1 S. 2) unverändert. Zahlungsverbote in der Insolvenzreife stehen seit 01.01.2021 in § 15b InsO.

## Zuerst klären

Am stärksten bestimmen die bilanzielle Lage im Zeitpunkt der Leistung und die Bonität des Gesellschafters das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Art, Höhe und Zeitpunkt der Leistung (Darlehen, Sicherheit, Vergütung, Gewinnvorab):** bestimmt, ob überhaupt eine Auszahlung vorliegt und wann sie zu bewerten ist.
- **Stammkapital und Reinvermögen nach Handelsbilanzwerten vor und nach der Leistung:** entscheidet über die Unterbilanz.
- **Bonität und Besicherung des Gesellschafters bzw. Poolführers:** trägt die Vollwertigkeitsausnahme.
- **Beherrschungs- oder Gewinnabführungsvertrag:** schaltet § 30 Abs. 1 S. 1 GmbHG für Leistungen bei dessen Bestehen ab.

Hilfreich, aber nicht entscheidend: Cash-Pool-Vertrag, Stand der Einlagen, letzte Jahresabschlüsse.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Anwendungsbereich § 30 GmbHG

[§ 30 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__30.html) verbietet die Auszahlung des zur Erhaltung des Stammkapitals erforderlichen Vermögens an die Gesellschafter. Voraussetzungen:

- **Auszahlung** = jede Leistung aus dem Gesellschaftsvermögen ohne (vollwertige) Gegenleistung, auch verdeckt (überhöhte Vergütung, zinsloses Darlehen, Sicherheitenstellung, Nutzungsüberlassung).
- **Empfänger** = ein Gesellschafter oder eine ihm zuzurechnende nahestehende Person; die Leistung muss an ihn **in seiner Eigenschaft als Gesellschafter** (causa societatis) erfolgen, nicht aus einem unabhängigen Drittgeschäft.
- Maßgeblich ist die in der Satzung festgesetzte **Stammkapitalziffer** (mindestens 25.000 EUR nach [§ 5 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5.html), bei der UG darunter), nicht das gesetzliche Minimum.

### 2. Unterbilanz-Prüfung (bilanzielle Betrachtung)

Der Verstoß bestimmt sich nach der bilanziellen **Unterbilanz**: Eine verbotene Auszahlung liegt vor, wenn das nach Handelsbilanzwerten ermittelte **Reinvermögen** (Aktiva abzüglich echter Verbindlichkeiten) das Stammkapital nicht mehr deckt oder durch die Leistung darunter sinkt.

- Reinvermögen ≥ Stammkapital nach der Leistung → keine Unterbilanz, Auszahlung zulässig.
- Reinvermögen < Stammkapital → **Unterbilanz**; der das Stammkapital antastende Teil ist verboten.
- Stichtagsbetrachtung: maßgeblich ist der Zeitpunkt der Leistung; eine spätere Verschlechterung ist für § 30 GmbHG grundsätzlich unbeachtlich (anders bei Vollwertigkeit, s. Schritt 3).
- Offene Einlageforderungen nach [§ 19 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__19.html) (noch nicht voll geleistete Stammeinlagen) bleiben als Aktivposten nur eingeschränkt ansatzfähig und verschärfen die Prüfung.

### 3. Sonderfälle: Cash-Pooling, Upstream-Darlehen / -Sicherheiten, Vollwertigkeit

- **Cash-Pooling:** Die Abführung von Liquidität an den zentralen Pool (regelmäßig an die Muttergesellschaft als Gesellschafterin) ist eine Auszahlung i.S.d. § 30 GmbHG. Sie ist nach **§ 30 Abs. 1 S. 2 GmbHG** unschädlich, wenn der Rückzahlungsanspruch der GmbH gegen den Poolführer **vollwertig** ist.
- **Upstream-Darlehen / -Sicherheiten:** Ein Darlehen an den Gesellschafter oder eine zu seinen Gunsten bestellte Sicherheit ist nur zulässig, wenn der Rückgewähr- bzw. Freistellungsanspruch der GmbH vollwertig ist. Zum Aktienrecht hat der BGH entschieden, dass ein unbesichertes, kurzfristig rückforderbares Upstream-Darlehen bei vollwertigem Rückzahlungsanspruch zulässig ist (BGH, Urt. v. 01.12.2008 – II ZR 102/07, *MPS*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=01.12.2008&Aktenzeichen=II%20ZR%20102/07)); die Wertung ist auf § 30 Abs. 1 S. 2 GmbHG übertragbar.
- **Einlage und Cash-Pool:** Fließt eine Bareinlage über den Cash-Pool an den Inferenten zurück, ist die Einlageschuld nicht getilgt; je nach Saldo liegt verdeckte Sacheinlage oder Hin- und Herzahlen vor (§ 19 Abs. 4, 5 GmbHG; BGH, Urt. v. 20.07.2009 – II ZR 273/07, *Cash-Pool II*, BGHZ 182, 103, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=20.07.2009&Aktenzeichen=II%20ZR%20273/07)).
- **Vollwertigkeit** ([§ 30 Abs. 1 S. 2 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__30.html)): Der Gegenleistungs- oder Rückgewähranspruch muss nach den Maßstäben ordentlicher kaufmännischer Beurteilung **vollwertig und durchsetzbar** sein (bonitätsstarker Schuldner, keine erkennbaren Ausfallrisiken). Verschlechtert sich die Bonität nachträglich erheblich, kann eine **Pflicht zur Kündigung / Rückforderung** entstehen; deren Unterlassen begründet einen neuen Verstoß.
- Die **Ausnahme** des § 30 Abs. 1 S. 2 GmbHG gilt zudem für Leistungen aufgrund eines **Beherrschungs- oder Gewinnabführungsvertrags**.

### 4. Rückgewähranspruch § 31 GmbHG und Verjährung

Liegt eine verbotene Auszahlung vor, greift [§ 31 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__31.html):

- **Rückgewähr**: Der Empfänger hat das verbotswidrig Erlangte an die Gesellschaft zu erstatten (§ 31 Abs. 1 GmbHG).
- **Gutgläubiger Empfänger**: Erstattung nur, soweit zur Gläubigerbefriedigung erforderlich (§ 31 Abs. 2 GmbHG).
- **Ausfallhaftung der Mitgesellschafter** nach § 31 Abs. 3 GmbHG, soweit die Erstattung vom Empfänger nicht zu erlangen ist.
- **Verjährung** (§ 31 Abs. 5 GmbHG): Ansprüche aus Abs. 1 in **10 Jahren**, Ansprüche aus Abs. 3 in **5 Jahren**, beginnend mit dem Tag nach der Auszahlung.

### 5. Geschäftsführerhaftung § 43 Abs. 3 GmbHG

Geschäftsführer, die entgegen § 30 GmbHG Zahlungen leisten oder eine verbotene Auszahlung veranlassen / nicht verhindern, haften der Gesellschaft nach [§ 43 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__43.html) (Abs. 3) persönlich auf Ersatz; die Haftung tritt neben den Rückgewähranspruch gegen den Gesellschafter. Eine Weisung der Gesellschafterversammlung enthaftet insoweit nicht, als der Ersatz zur Gläubigerbefriedigung erforderlich ist (§ 43 Abs. 3 S. 3 i.V.m. § 9b Abs. 1 GmbHG).

### 6. Abgrenzung Solvenzschutz / Insolvenzantragspflicht

Die bilanzielle Kapitalerhaltung (§§ 30, 31 GmbHG) ist vom **insolvenzrechtlichen Solvenzschutz** zu trennen:

- §§ 30, 31 GmbHG schützen das Stammkapital **bilanziell** und greifen unabhängig von einer Insolvenzreife.
- Zahlungsverbote nach Eintritt von Zahlungsunfähigkeit oder Überschuldung (§ 15b InsO) und die **Insolvenzantragspflicht** nach § 15a InsO knüpfen demgegenüber an die **Liquiditäts- bzw. Überschuldungslage** an.
- Beide Regime können **kumulativ** verletzt sein; die Prüfung ist getrennt zu führen und an die [gmbh-geschaeftsfuehrerhaftung](../gmbh-geschaeftsfuehrerhaftung/SKILL.md) zu übergeben, wenn Anhaltspunkte für Insolvenzreife bestehen.

### 7. Ergebnis

Zusammenführung: Liegt eine verbotene Auszahlung vor? In welcher Höhe? Wer schuldet Rückgewähr (§ 31 GmbHG) und haftet daneben der Geschäftsführer (§ 43 Abs. 3 GmbHG)? Bestehen parallel insolvenzrechtliche Risiken?

## Ausgabeformat

```
KAPITALERHALTUNGS-PRÜFUNG — <Mandat> — <Datum>

I.    Anwendungsbereich § 30 GmbHG
      Leistung an Gesellschafter (causa societatis)?   [✅ / ❌]
      Art / Höhe der Leistung                          <…>
II.   Unterbilanz (bilanziell)
      Reinvermögen vor / nach Leistung                 <…> / <…>
      Stammkapital                                     <…> (≥ 25.000 EUR, § 5 GmbHG)
      Unterbilanz?                                     [✅ / ❌ — verbotene Auszahlung in Höhe <…>]
III.  Sonderfälle
      Cash-Pooling / Upstream                          [betroffen / nicht]
      Vollwertigkeit Rückgewähr-/Gegenanspruch         [✅ / ❌ — § 30 Abs. 1 S. 2 GmbHG]
IV.   Rückgewähranspruch § 31 GmbHG
      Schuldner / Höhe                                 <…>
      Verjährung                                       [10 J. Abs. 1 / 5 J. Abs. 3]
V.    Geschäftsführerhaftung § 43 Abs. 3 GmbHG         [🟢 / 🟡 / 🔴]
VI.   Abgrenzung Insolvenzantragspflicht § 15a InsO    [kein Anhalt / prüfen → Übergabe]

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Drittgeschäft vs. causa societatis verwechselt** — ein zu Marktkonditionen abgeschlossenes Geschäft mit einem Gesellschafter ist keine Auszahlung; vorschnelle Bejahung des § 30 GmbHG.
- **Vollwertigkeit unterstellt** — der Rückgewähranspruch bei Upstream-Darlehen oder Cash-Pooling wird ohne Bonitätsprüfung als vollwertig behandelt; spätere Verschlechterung und Kündigungspflicht übersehen.
- **Bilanzielle Betrachtung übersprungen** — Verstoß bejaht, obwohl keine Unterbilanz vorliegt, oder umgekehrt eine bestehende Unterbilanz nicht erkannt.
- **Verjährung falsch berechnet** — 10 Jahre (§ 31 Abs. 1) und 5 Jahre (§ 31 Abs. 3) sowie der Fristbeginn am Tag nach der Auszahlung verwechselt.
- **Geschäftsführerhaftung § 43 Abs. 3 GmbHG vergessen** — nur der Gesellschafter wird in Anspruch genommen, die persönliche Haftung des Geschäftsführers bleibt ungeprüft.
- **Kapitalerhaltung mit Insolvenzantragspflicht vermischt** — bilanzieller und insolvenzrechtlicher Schutz werden nicht getrennt geprüft.

## Quellen

### Statute

- [§ 5 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5.html), [§ 19 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__19.html), [§ 30 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__30.html), [§ 31 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__31.html), [§ 43 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__43.html)
- [§ 15a InsO](https://www.gesetze-im-internet.de/inso/__15a.html), [§ 15b InsO](https://www.gesetze-im-internet.de/inso/__15b.html)

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- BGH, Urt. v. 20.07.2009 – II ZR 273/07, BGHZ 182, 103 (*Cash-Pool II*) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=20.07.2009&Aktenzeichen=II%20ZR%20273/07))
- BGH, Urt. v. 01.12.2008 – II ZR 102/07 (*MPS*, Aktienrecht, Vollwertigkeit) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=01.12.2008&Aktenzeichen=II%20ZR%20102/07))
