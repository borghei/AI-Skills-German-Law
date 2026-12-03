---
name: ehegattenunterhalt
description: "Prüft und berechnet Ehegattenunterhalt: Trennungsunterhalt § 1361 BGB, nachehelicher Unterhalt §§ 1569–1576 BGB mit Bedarf § 1578, Selbstbehalt und Befristung § 1578b BGB. Use when nach Trennung oder Scheidung Anspruch, Höhe oder Dauer des Ehegattenunterhalts zu klären ist."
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

# /familienrecht:ehegattenunterhalt

## Zweck

Ehegattenunterhalt zerfällt in zwei rechtlich getrennte Phasen: den **Trennungsunterhalt** (§ 1361 BGB) bis zur Rechtskraft der Scheidung und den **nachehelichen Unterhalt** (§§ 1569 ff. BGB) danach. Nach der Scheidung gilt der Grundsatz der **Eigenverantwortung** (§ 1569 BGB): Unterhalt gibt es nur über einen gesetzlichen Tatbestand. Der Skill ordnet Anspruchsgrund, Höhe und Dauer und fängt die typischen Fehler ab, die über Jahre vier- bis fünfstellige Beträge kosten.

> **Rechtsstand: Dezember 2026.** Düsseldorfer Tabelle 2026 (Selbstbehalte gegenüber 2025 unverändert). Eine Reform des Ehegatten- oder Kindesunterhalts liegt nicht als Gesetzentwurf vor; der Kabinettsentwurf zum Kindschaftsrecht vom 18.11.2026 ändert das Unterhaltsrecht nicht.

## Zuerst klären

Am stärksten bestimmt die Phase (getrennt lebend oder rechtskräftig geschieden) das Ergebnis, danach die bereinigten Einkommen. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Stichtag und Phase:** Trennungsunterhalt braucht keinen Tatbestand, nachehelicher Unterhalt schon.
- **Bereinigte Nettoeinkommen beider Ehegatten:** Grundlage von Bedarf (Halbteilung) und Leistungsfähigkeit.
- **Kinderbetreuung und Erwerbsbiografie:** entscheiden über § 1570 BGB, die Erwerbsobliegenheit und ehebedingte Nachteile (§ 1578b BGB).
- **Vorrangige Unterhaltspflichten:** Kindesunterhalt wird vor der Quote abgezogen (§ 1609 BGB).

Hilfreich, aber nicht entscheidend: Ehedauer bis Zustellung des Scheidungsantrags, Gesundheitszustand, neue Partnerschaft des Berechtigten, Datum des ersten Auskunfts- oder Zahlungsverlangens.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Phase bestimmen: Trennungs- oder nachehelicher Unterhalt

- **Trennungsunterhalt** ([§ 1361 BGB](https://www.gesetze-im-internet.de/bgb/__1361.html)): ab Getrenntleben bis Rechtskraft der Scheidung. Kein eigener Tatbestand nötig. Die Erwerbsobliegenheit ist im ersten Trennungsjahr noch eingeschränkt (§ 1361 Abs. 2 BGB).
- **Nachehelicher Unterhalt** ([§§ 1569 ff. BGB](https://www.gesetze-im-internet.de/bgb/__1569.html)): ab Rechtskraft der Scheidung. Grundsatz der **Eigenverantwortung** (§ 1569 BGB); Unterhalt nur, soweit ein Tatbestand greift. Trennungs- und nachehelicher Unterhalt sind **nicht identisch**: ein Titel über Trennungsunterhalt wirkt nicht über die Rechtskraft der Scheidung hinaus.

### 2. Unterhaltstatbestand (nur nachehelich, §§ 1570–1576 BGB)

| Tatbestand | Norm | Voraussetzung |
|---|---|---|
| Betreuungsunterhalt | [§ 1570 BGB](https://www.gesetze-im-internet.de/bgb/__1570.html) | Betreuung gemeinsamen Kindes, mind. 3 Jahre ab Geburt, danach Verlängerung aus kind- oder elternbezogenen Gründen |
| Unterhalt wegen Alters | [§ 1571 BGB](https://www.gesetze-im-internet.de/bgb/__1571.html) | Erwerb wegen Alters nicht zumutbar |
| Unterhalt wegen Krankheit | [§ 1572 BGB](https://www.gesetze-im-internet.de/bgb/__1572.html) | Krankheit/Gebrechen verhindern Erwerb |
| Erwerbslosigkeit / Aufstockung | [§ 1573 BGB](https://www.gesetze-im-internet.de/bgb/__1573.html) | keine angemessene Stelle (Abs. 1) oder Einkommen deckt vollen Bedarf nicht (Aufstockungsunterhalt, Abs. 2) |
| Ausbildung, Billigkeit | §§ 1575, 1576 BGB | Ausbildung zum Ausgleich ehebedingter Nachteile; schwerwiegende Gründe |

Ohne einschlägigen Tatbestand besteht **kein** nachehelicher Unterhaltsanspruch.

### 3. Bedarf nach den ehelichen Lebensverhältnissen (§ 1578 BGB)

- Maßstab ist der eheprägende Lebensstandard ([§ 1578 BGB](https://www.gesetze-im-internet.de/bgb/__1578.html)).
- **Halbteilungsprinzip** mit **Erwerbstätigenbonus**: Nach der Düsseldorfer Tabelle 2026 (Teil B) erhält der Berechtigte 45 % der Differenz der anrechenbaren Erwerbseinkommen (Bonus 1/10), sonstige Einkünfte werden hälftig geteilt; gegenüber einem nicht erwerbstätigen Pflichtigen (z. B. Rentner) 50 %. Einzelne OLG-Leitlinien weichen ab, daher die Leitlinie des zuständigen OLG prüfen.
- Vorrangiger Kindesunterhalt (Zahlbetrag) wird vor der Quotenbildung vom Einkommen des Pflichtigen abgezogen.
- Bei sehr hohen Einkommen konkrete Bedarfsbemessung statt Quote.

### 4. Bedürftigkeit und Erwerbsobliegenheit

- **Bedürftigkeit** ([§ 1577 BGB](https://www.gesetze-im-internet.de/bgb/__1577.html)): Der Berechtigte kann den Bedarf nicht aus eigenen Einkünften oder Vermögen decken.
- **Erwerbsobliegenheit**: Nach der Scheidung trifft den Berechtigten grundsätzlich die Obliegenheit, eine angemessene Erwerbstätigkeit aufzunehmen (§§ 1569, 1574 BGB). Erzielbares Einkommen wird fiktiv angerechnet. Bei Kinderbetreuung ist die Obliegenheit nach § 1570 BGB gestuft eingeschränkt; im Trennungsjahr gilt § 1361 Abs. 2 BGB.

### 5. Leistungsfähigkeit und Selbstbehalt

- Der Pflichtige muss den Unterhalt ohne Gefährdung seines eigenen Bedarfs zahlen können ([§ 1581 BGB](https://www.gesetze-im-internet.de/bgb/__1581.html)).
- **Selbstbehalt gegenüber dem (getrennt lebenden oder geschiedenen) Ehegatten** nach Düsseldorfer Tabelle 2026: **1.600 EUR** (erwerbstätig) / **1.475 EUR** (nicht erwerbstätig), darin bis 580 EUR Warmmiete. Die Selbstbehalte wurden zum 01.01.2026 nicht erhöht (Pressemitteilung OLG Düsseldorf v. 02.12.2025, [justiz.nrw](https://www.justiz.nrw/node/6822)).
- Rangfolge nach [§ 1609 BGB](https://www.gesetze-im-internet.de/bgb/__1609.html): minderjährige Kinder vor Ehegatten; betreuende Elternteile und Ehegatten bei langer Ehe im zweiten Rang.

### 6. Befristung, Herabsetzung, Verwirkung

- [§ 1578b BGB](https://www.gesetze-im-internet.de/bgb/__1578b.html) erlaubt **Herabsetzung** auf den angemessenen Lebensbedarf und **Befristung** des nachehelichen Unterhalts wegen Unbilligkeit.
- Zentrales Kriterium: **ehebedingte Nachteile** (z. B. Aufgabe der Erwerbstätigkeit wegen Kinderbetreuung). Solange sie fortwirken, scheiden Herabsetzung und Befristung regelmäßig aus. Abzuwägen sind auch Ehedauer und Rollenverteilung.
- **Grobe Unbilligkeit** ([§ 1579 BGB](https://www.gesetze-im-internet.de/bgb/__1579.html)), praktisch vor allem **verfestigte Lebensgemeinschaft** des Berechtigten (Nr. 2) und kurze Ehe (Nr. 1). § 1579 Nr. 2 bis 8 BGB gilt über § 1361 Abs. 3 BGB auch für den Trennungsunterhalt (Nr. 1, kurze Ehe, nicht); § 1578b BGB gilt dort nicht.

### 7. Unterhalt für die Vergangenheit

Rückständiger Unterhalt nur ab Auskunftsverlangen, Verzug oder Rechtshängigkeit ([§ 1613 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__1613.html); nachehelich über [§ 1585b BGB](https://www.gesetze-im-internet.de/bgb/__1585b.html), dort für mehr als ein Jahr vor Rechtshängigkeit nur bei absichtlichem Entziehen). Deshalb früh ein **Auskunfts- und Zahlungsverlangen** stellen.

### 8. Ergebnis

Anspruchsgrund (Tatbestand oder § 1361 BGB), Höhe (Quote), Leistungsfähigkeit, Dauer (§ 1578b BGB) und Verwirkung (§ 1579 BGB) zusammenführen.

## Ausgabeformat

```
EHEGATTENUNTERHALT-PRÜFUNG — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 · Düsseldorfer Tabelle 2026 / Leitlinien OLG <…>

I.    Phase                          [Trennungsunterhalt § 1361 / nachehelicher Unterhalt §§ 1569 ff.]
II.   Unterhaltstatbestand           [§ 1570 Betreuung / § 1571 Alter / § 1572 Krankheit /
                                      § 1573 Erwerbslosigkeit/Aufstockung / entfällt (Trennung)]
III.  Bedarf (§ 1578 BGB)
      Einkommen Berechtigter:        <EUR bereinigt>
      Einkommen Pflichtiger:         <EUR bereinigt, nach Abzug Kindesunterhalt>
      Quote (45 % der Differenz):    <EUR Bedarf>
IV.   Bedürftigkeit / Erwerbsobliegenheit
      Eigenes/fiktives Einkommen:    <EUR>
      Obliegenheit:                  [erfüllt / Anrechnung fiktiv]
V.    Leistungsfähigkeit
      Selbstbehalt gewahrt:          [ja / nein]   1.600 EUR / 1.475 EUR
VI.   Befristung/Herabsetzung § 1578b · Verwirkung § 1579
      Ehebedingte Nachteile:         [ja / nein]
      Befristung:                    [erwogen / ausgeschlossen]
VII.  Rückstand
      Auskunfts-/Zahlungsverlangen:  <Datum> (§ 1613 / § 1585b)

Ergebnis (Grund / Höhe / Dauer):     <…>
```

## Risiken / typische Fehler

- **Phasen vermischt**: Trennungsunterhalt braucht keinen Tatbestand, nachehelicher Unterhalt schon (Eigenverantwortung, § 1569 BGB). Titel über Trennungsunterhalt endet mit Rechtskraft der Scheidung.
- **Tatbestand übersprungen**: ohne §§ 1570–1576 BGB kein nachehelicher Anspruch.
- **Erwerbsobliegenheit nicht geprüft**: fiktives Einkommen kann den Anspruch reduzieren oder ausschließen.
- **Selbstbehalt des Pflichtigen ignoriert**: Leistungsfähigkeit begrenzt den Anspruch.
- **Befristung § 1578b BGB nicht angesprochen**: gerade bei kurzer Ehe ohne ehebedingte Nachteile zentral.
- **Verfestigte Lebensgemeinschaft (§ 1579 Nr. 2 BGB) übersehen**.
- **Vorrang des Kindesunterhalts** (§ 1609 BGB) bei der Quotenbildung vergessen.
- **Kein Auskunftsverlangen gestellt**: Rückstände vor Verzug oder Auskunftsverlangen sind verloren (§ 1613 BGB).
- **Feste Eurobeträge** aus veralteter Düsseldorfer Tabelle übernommen; die Tabelle 2027 erscheint üblicherweise Anfang Dezember, vor Verwendung prüfen.

## Quellen

### Statute

- [§ 1361 BGB](https://www.gesetze-im-internet.de/bgb/__1361.html) (Unterhalt bei Getrenntleben / Trennungsunterhalt)
- [§ 1569 BGB](https://www.gesetze-im-internet.de/bgb/__1569.html) (Grundsatz der Eigenverantwortung)
- [§ 1570 BGB](https://www.gesetze-im-internet.de/bgb/__1570.html) (Betreuungsunterhalt)
- [§ 1571 BGB](https://www.gesetze-im-internet.de/bgb/__1571.html) (Unterhalt wegen Alters)
- [§ 1572 BGB](https://www.gesetze-im-internet.de/bgb/__1572.html) (Unterhalt wegen Krankheit)
- [§ 1573 BGB](https://www.gesetze-im-internet.de/bgb/__1573.html) (Aufstockungs- und Erwerbslosigkeitsunterhalt)
- [§ 1577 BGB](https://www.gesetze-im-internet.de/bgb/__1577.html), [§ 1581 BGB](https://www.gesetze-im-internet.de/bgb/__1581.html) (Bedürftigkeit, Leistungsfähigkeit)
- [§ 1578 BGB](https://www.gesetze-im-internet.de/bgb/__1578.html) (Bedarf nach den ehelichen Lebensverhältnissen)
- [§ 1578b BGB](https://www.gesetze-im-internet.de/bgb/__1578b.html) (Herabsetzung und zeitliche Begrenzung wegen Unbilligkeit)
- [§ 1579 BGB](https://www.gesetze-im-internet.de/bgb/__1579.html) (grobe Unbilligkeit)
- [§ 1585b BGB](https://www.gesetze-im-internet.de/bgb/__1585b.html), [§ 1613 BGB](https://www.gesetze-im-internet.de/bgb/__1613.html) (Unterhalt für die Vergangenheit)
- [§ 1609 BGB](https://www.gesetze-im-internet.de/bgb/__1609.html) (Rangfolge mehrerer Unterhaltsberechtigter)

### Leitlinien (kein Gesetz)

- Düsseldorfer Tabelle, Stand 01.01.2026, Teil B (Ehegattenunterhalt), [justiz.nrw](https://www.justiz.nrw/node/6822)
- Unterhaltsrechtliche Leitlinien des jeweils zuständigen OLG

### Kommentare

- Maurer, in: MüKoBGB, 9. Aufl. 2024, § 1578 Rn. 1 ff.
- Schwab, Familienrecht, 32. Aufl. 2024
- Wendl / Dose, Das Unterhaltsrecht in der familienrichterlichen Praxis
