---
name: verfahrenskostenhilfe-verfahrenswert
description: "Berechnet Verfahrenswerte nach FamGKG (Scheidung § 43, Versorgungsausgleich § 50, Unterhalt § 51) und prüft Verfahrenskostenhilfe §§ 76 ff. FamFG mit Raten nach § 115 ZPO und Verfahrenskostenvorschuss. Use when Kosten eines Familienverfahrens geschätzt oder VKH beantragt werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:verfahrenskostenhilfe-verfahrenswert

## Zweck

Mandanten fragen zuerst, was die Scheidung kostet. Die Antwort hängt am Verfahrenswert jeder einzelnen Sache und daran, ob Verfahrenskostenhilfe (VKH) oder ein Verfahrenskostenvorschuss des anderen Ehegatten in Betracht kommt. Der Skill berechnet die Werte nach FamGKG, addiert den Verbund und prüft VKH dem Grunde und der Höhe nach.

> **Rechtsstand: Dezember 2026.** FamGKG in der Fassung des Kosten- und Betreuervergütungsrechtsänderungsgesetzes 2025 (BGBl. 2025 I Nr. 109, in Kraft seit 01.06.2025): Gebührentabelle zu § 28 FamGKG und RVG-Tabelle angehoben. Die Freibeträge nach § 115 Abs. 1 S. 3 ZPO ändern sich mit jeder Regelbedarfsfortschreibung; die aktuelle Prozesskostenhilfebekanntmachung im BGBl. vor jeder Ratenberechnung prüfen. Ab 01.07.2027 ändert das Gesetz v. 02.07.2026 (BGBl. 2026 I Nr. 198) auch das FamGKG für Verfahren nach § 1a GewSchG.

## Zuerst klären

Am stärksten bestimmen Nettoeinkommen und Vermögen beider Ehegatten, die anhängigen Folgesachen und die Unterhaltsbeträge das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Nettoeinkommen beider Ehegatten** (drei Monate) und **Vermögen**: Grundlage des Scheidungswerts (§ 43 FamGKG).
- **Verfahrensgegenstände:** Scheidung, Versorgungsausgleich (Zahl der Anrechte), Kindschaftssachen, Unterhalt (Monatsbetrag, Rückstände), Zugewinn (Forderung), Ehewohnung, Haushalt, Gewaltschutz.
- **Für VKH:** Einkommen, Abzüge, Unterkunftskosten, Unterhaltspflichten, Vermögen des Antragstellers; Einkommen des anderen Ehegatten (Verfahrenskostenvorschuss, § 1360a Abs. 4 BGB).
- **Hauptsache oder Eilverfahren:** einstweilige Anordnung halbiert den Wert in der Regel (§ 41 FamGKG).

Hilfreich, aber nicht entscheidend: Rechtsschutzversicherung (Beratungsrecht), Beratungshilfe für außergerichtliche Tätigkeit, Gericht (Bezirk der Beiordnung).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Verfahrenswerte (FamGKG)

| Gegenstand | Norm | Wert |
|---|---|---|
| **Scheidung** | [§ 43 FamGKG](https://www.gesetze-im-internet.de/famgkg/__43.html) | in drei Monaten erzieltes Nettoeinkommen beider Ehegatten, Vermögen und Umfang nach Ermessen; **mindestens 3.000 EUR**, höchstens 1 Mio. EUR |
| **Versorgungsausgleich** | [§ 50 FamGKG](https://www.gesetze-im-internet.de/famgkg/__50.html) | **je Anrecht 10 %** (nach der Scheidung 20 %) des Dreimonats-Nettoeinkommens beider Ehegatten; **mindestens 1.000 EUR**; Auskunftsverfahren 500 EUR |
| Kindschaftssache im Verbund | [§ 44 FamGKG](https://www.gesetze-im-internet.de/famgkg/__44.html) | 20 % des Scheidungswerts je Kindschaftssache, höchstens 5.000 EUR |
| Kindschaftssache selbstständig | [§ 45 FamGKG](https://www.gesetze-im-internet.de/famgkg/__45.html) | 5.000 EUR (Sorge, Umgang, Herausgabe) |
| **Unterhalt** | [§ 51 FamGKG](https://www.gesetze-im-internet.de/famgkg/__51.html) | für die ersten **zwölf Monate** nach Einreichung geforderter Betrag zuzüglich **Rückstände** bei Einreichung |
| Zugewinn | [§ 35 FamGKG](https://www.gesetze-im-internet.de/famgkg/__35.html) | bezifferte Forderung |
| Ehewohnung | [§ 48 FamGKG](https://www.gesetze-im-internet.de/famgkg/__48.html) | 4.000 EUR (§ 1361b) / 5.000 EUR (§ 1568a) |
| Haushalt | § 48 FamGKG | 2.000 EUR (§ 1361a) / 3.000 EUR (§ 1568b) |
| Gewaltschutz | [§ 49 FamGKG](https://www.gesetze-im-internet.de/famgkg/__49.html) | 3.000 EUR (§ 1) / 4.000 EUR (§ 2 GewSchG) |
| Abstammung | [§ 47 FamGKG](https://www.gesetze-im-internet.de/famgkg/__47.html) | 3.000 EUR (§ 169 Nr. 1, 4 FamFG), sonst 1.000 EUR |
| Einstweilige Anordnung | [§ 41 FamGKG](https://www.gesetze-im-internet.de/famgkg/__41.html) | in der Regel **Hälfte** des Hauptsachewerts |

Die Festwerte enthalten jeweils eine eigene Unbilligkeitsklausel (z. B. §§ 44 Abs. 3, 45 Abs. 3, 47 Abs. 2, 48 Abs. 3, 49 Abs. 2, 50 Abs. 3 FamGKG); § 42 FamGKG ist nur Auffangwert. Im **Verbund** werden Scheidung und Folgesachen als ein Verfahren behandelt und die Werte **addiert** (§ 44 Abs. 2 S. 2 FamGKG).

### 2. Kosten aus dem Wert

- **Gerichtsgebühren**: Gebührentabelle der Anlage 2 zu [§ 28 FamGKG](https://www.gesetze-im-internet.de/famgkg/__28.html); Scheidungsverbund im ersten Rechtszug 2,0 Gebühren (KV 1110), ermäßigt bei Rücknahme oder bestimmten Beendigungen. Werte über 30 Mio. EUR gedeckelt (§ 33 Abs. 2 FamGKG).
- **Anwaltsgebühren**: RVG-Tabelle; im Verbund regelmäßig 1,3 Verfahrens- und 1,2 Terminsgebühr, bei Einigung Einigungsgebühr; jede Seite hat eigenen Anwalt.
- **Kostenverteilung**: In Scheidungssachen werden die Kosten grundsätzlich **gegeneinander aufgehoben** (§ 150 Abs. 1 FamFG): jeder trägt seinen Anwalt, Gerichtskosten hälftig.
- Gebührenbeträge stets mit der aktuellen Tabelle berechnen; keine Beträge aus dem Gedächtnis.

### 3. Verfahrenskostenvorschuss vor VKH

Ein Ehegatte kann vom leistungsfähigen anderen einen **Verfahrenskostenvorschuss** für persönliche Angelegenheiten verlangen, soweit dies der Billigkeit entspricht ([§ 1360a Abs. 4 BGB](https://www.gesetze-im-internet.de/bgb/__1360a.html), über § 1361 Abs. 4 S. 4 BGB auch bei Getrenntleben). Ein realisierbarer Vorschussanspruch ist **Vermögen** und schließt VKH aus; er ist im VKH-Antrag darzulegen. Durchsetzung per einstweiliger Anordnung ([§ 246 FamFG](https://www.gesetze-im-internet.de/famfg/__246.html)). Minderjährige und privilegierte volljährige Kinder haben einen entsprechenden Anspruch gegen die Eltern `[unverifiziert – prüfen]`.

### 4. Verfahrenskostenhilfe (§§ 76 ff. FamFG, §§ 114 ff. ZPO)

- Anwendbar über [§ 76 FamFG](https://www.gesetze-im-internet.de/famfg/__76.html); in Ehesachen und Familienstreitsachen gelten die §§ 114 ff. ZPO unmittelbar (§ 113 Abs. 1 FamFG).
- **Voraussetzungen** ([§ 114 ZPO](https://www.gesetze-im-internet.de/zpo/__114.html)): Bedürftigkeit, **hinreichende Erfolgsaussicht**, keine **Mutwilligkeit** (z. B. isolierter Antrag statt Verbund ohne sachlichen Grund, Unterhaltsantrag ohne vorherige Aufforderung).
- **Einkommenseinsatz** ([§ 115 ZPO](https://www.gesetze-im-internet.de/zpo/__115.html)): Bruttoeinkommen abzüglich Steuern, Sozialabgaben, Werbungskosten, Erwerbstätigenfreibetrag, Freibeträge für Antragsteller, Ehegatten und Unterhaltsberechtigte, Unterkunft und Heizung, besondere Belastungen.
  - Monatsrate = **Hälfte des einzusetzenden Einkommens**, abgerundet auf volle Euro; über 600 EUR einzusetzendes Einkommen: 300 EUR plus der 600 EUR übersteigende Teil.
  - Rate unter 10 EUR: keine Raten. **Höchstens 48 Monatsraten**.
  - Keine VKH, wenn die Kosten **vier Monatsraten** und die Vermögensteilbeträge voraussichtlich nicht übersteigen (§ 115 Abs. 4 ZPO).
- **Vermögen** ist einzusetzen, soweit zumutbar (§ 115 Abs. 3 ZPO, § 90 SGB XII: Schonvermögen, angemessenes selbstgenutztes Hausgrundstück).
- **Beiordnung** ([§ 78 FamFG](https://www.gesetze-im-internet.de/famfg/__78.html)): bei Anwaltszwang (Ehesachen, Familienstreitsachen, § 114 FamFG) immer; sonst, wenn die Sach- und Rechtslage schwierig ist; Gebot der Waffengleichheit beachten.
- **Erstreckung**: VKH für die Scheidung erstreckt sich auf die Versorgungsausgleichsfolgesache, soweit nicht ausdrücklich ausgenommen ([§ 149 FamFG](https://www.gesetze-im-internet.de/famfg/__149.html)); andere Folgesachen gesondert beantragen.
- **Antrag** mit amtlichem Formular über die persönlichen und wirtschaftlichen Verhältnisse und Belegen (§ 117 ZPO).
- **Nachprüfung** bis **vier Jahre** nach Verfahrensende; wesentliche Einkommensverbesserung (nicht nur einmalig mehr als 100 EUR brutto) und Anschriftänderung unverzüglich mitteilen ([§ 120a ZPO](https://www.gesetze-im-internet.de/zpo/__120a.html)); Verstoß kann zur Aufhebung führen (§ 124 ZPO).
- VKH deckt die Kosten des gegnerischen Anwalts **nicht**; in Familiensachen wegen § 150 FamFG meist ohne Bedeutung.

### 5. Berechnungsweg

1. Einzelwerte je Gegenstand ermitteln, Verbund addieren.
2. Gerichts- und Anwaltsgebühren aus der aktuellen Tabelle ablesen.
3. Verfahrenskostenvorschuss prüfen.
4. Einzusetzendes Einkommen nach § 115 Abs. 1 ZPO mit den aktuellen Freibeträgen berechnen, Rate nach Abs. 2 ableiten, vier-Raten-Grenze nach Abs. 4 prüfen.

## Ausgabeformat

```
VERFAHRENSWERT UND VKH — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 (Freibeträge: aktuelle PKH-Bekanntmachung)

I.    Verfahrenswerte
      Gegenstand              | Norm       | Grundlage               | Wert
      Scheidung               | § 43       | 3 × (<Netto A> + <Netto B>) | … EUR
      Versorgungsausgleich    | § 50       | <n> Anrechte × 10 %     | … EUR
      Kindschaft (Verbund)    | § 44       | 20 %, max. 5.000        | … EUR
      Unterhalt               | § 51       | 12 × … + Rückstand …    | … EUR
      Summe Verbund                                                 … EUR
II.   Kosten (aktuelle Tabellen)  Gericht … EUR · Anwalt je Seite … EUR · § 150 FamFG
III.  Verfahrenskostenvorschuss    [Anspruch ja / nein — Begründung]
IV.   VKH
      Erfolgsaussicht / Mutwilligkeit: <…>
      Einzusetzendes Einkommen:        … EUR → Rate … EUR (§ 115 Abs. 2) · max. 48 Raten
      Vier-Raten-Grenze (§ 115 Abs. 4): <…>
      Vermögen / Schonvermögen:        <…>
      Beiordnung (§ 78 FamFG):         <…>
V.    Hinweise                      Mitteilungspflichten § 120a ZPO, 4 Jahre

Ergebnis: <…>
```

## Risiken / typische Fehler

- **Mindestwerte vergessen**: Scheidung mindestens 3.000 EUR, Versorgungsausgleich mindestens 1.000 EUR.
- **Versorgungsausgleich pauschal statt je Anrecht** bewertet.
- **Rückstände beim Unterhaltswert vergessen** (§ 51 Abs. 2 FamGKG).
- **Verfahrenskostenvorschuss übersehen**: VKH wird versagt, wenn der andere Ehegatte vorschusspflichtig und leistungsfähig ist.
- **Veraltete Freibeträge** verwendet: Beträge ändern sich jährlich.
- **Mutwilligkeit**: isolierte Verfahren ohne Grund außerhalb des Verbunds.
- **Mitteilungspflicht nach § 120a ZPO nicht erklärt**: Aufhebung der Bewilligung und Rückforderung.
- **Folgesachen außer Versorgungsausgleich nicht in den VKH-Antrag aufgenommen**.

## Quellen

### Statute

- [§ 28 FamGKG](https://www.gesetze-im-internet.de/famgkg/__28.html), [§ 33 FamGKG](https://www.gesetze-im-internet.de/famgkg/__33.html), [§ 35 FamGKG](https://www.gesetze-im-internet.de/famgkg/__35.html), [§ 41 FamGKG](https://www.gesetze-im-internet.de/famgkg/__41.html), [§ 42 FamGKG](https://www.gesetze-im-internet.de/famgkg/__42.html), [§ 43 FamGKG](https://www.gesetze-im-internet.de/famgkg/__43.html), [§ 44 FamGKG](https://www.gesetze-im-internet.de/famgkg/__44.html), [§ 45 FamGKG](https://www.gesetze-im-internet.de/famgkg/__45.html), [§ 47 FamGKG](https://www.gesetze-im-internet.de/famgkg/__47.html), [§ 48 FamGKG](https://www.gesetze-im-internet.de/famgkg/__48.html), [§ 49 FamGKG](https://www.gesetze-im-internet.de/famgkg/__49.html), [§ 50 FamGKG](https://www.gesetze-im-internet.de/famgkg/__50.html), [§ 51 FamGKG](https://www.gesetze-im-internet.de/famgkg/__51.html)
- [§ 76 FamFG](https://www.gesetze-im-internet.de/famfg/__76.html), [§ 78 FamFG](https://www.gesetze-im-internet.de/famfg/__78.html), [§ 113 FamFG](https://www.gesetze-im-internet.de/famfg/__113.html), [§ 149 FamFG](https://www.gesetze-im-internet.de/famfg/__149.html), [§ 150 FamFG](https://www.gesetze-im-internet.de/famfg/__150.html), [§ 246 FamFG](https://www.gesetze-im-internet.de/famfg/__246.html)
- [§ 114 ZPO](https://www.gesetze-im-internet.de/zpo/__114.html), [§ 115 ZPO](https://www.gesetze-im-internet.de/zpo/__115.html), [§ 117 ZPO](https://www.gesetze-im-internet.de/zpo/__117.html), [§ 120a ZPO](https://www.gesetze-im-internet.de/zpo/__120a.html), [§ 124 ZPO](https://www.gesetze-im-internet.de/zpo/__124.html)
- [§ 1360a BGB](https://www.gesetze-im-internet.de/bgb/__1360a.html), [§ 1361 BGB](https://www.gesetze-im-internet.de/bgb/__1361.html)

### Kommentare

- Schneider / Volpert / Fölsch, Gesamtes Kostenrecht `[unverifiziert – prüfen]`
- Dürbeck / Gottschalk, Prozess- und Verfahrenskostenhilfe, Beratungshilfe
