---
name: beweislast
description: "Verteilt Darlegungs- und Beweislast im Zivilprozess: Erklärungspflicht (§ 138 ZPO), freie Beweiswürdigung (§ 286 ZPO), Geständnis (§ 288 ZPO), Anscheinsbeweis, sekundäre Darlegungslast. Use when unklar ist, wer im Prozess was beweisen muss oder wie man einen Beweis führt oder erschüttert."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /prozessrecht:beweislast

## Zweck

Wer eine für sich günstige Tatsache nicht beweisen kann, verliert insoweit den Prozess — die Beweislast entscheidet den Rechtsstreit, wenn eine Tatsache streitig und unaufklärbar bleibt (non liquet). Fehler bei der Beweislastverteilung führen dazu, dass eine Partei für eine Tatsache beweisbelastet bleibt, für die sie es gar nicht ist — oder umgekehrt.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, welche Tatsachen streitig sind und zu welchem Tatbestandsmerkmal sie gehören. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Streitige und unstreitige Tatsachen:** nur streitige Tatsachen brauchen Beweis; ein Geständnis nach § 288 ZPO bindet.
- **Anspruchsgrundlage und Einwendungen der Gegenseite:** nach der Grundregel trägt jede Partei die Beweislast für die ihr günstigen Merkmale.
- **Typischer Geschehensablauf oder Informationsasymmetrie:** sie eröffnen Anscheinsbeweis oder sekundäre Darlegungslast und können die Last faktisch umkehren.
- **Beweismittel je Tatsache:** die freie Beweiswürdigung nach § 286 ZPO entscheidet, ob der Beweis geführt ist; ein schwaches Beweismittel für eine beweisbelastete Tatsache ist das eigentliche Prozessrisiko.

Hilfreich, aber nicht entscheidend: Art der verfügbaren Beweismittel (Urkunde, Zeuge, Sachverständiger, Augenschein, Parteivernehmung).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Grundregel der Beweislast

- **Jede Partei trägt die Beweislast** für die Tatbestandsmerkmale der ihr günstigen Norm (Rosenberg’sche Normentheorie).
- Anspruchsteller: anspruchsbegründende Tatsachen; Gegner: rechtshindernde / rechtsvernichtende / rechtshemmende Tatsachen (z. B. Erfüllung, Verjährung).

### 2. Erklärungs- und Wahrheitspflicht ([§ 138 ZPO](https://www.gesetze-im-internet.de/zpo/__138.html))

- Die Parteien haben sich **vollständig und der Wahrheit gemäß** zu erklären (§ 138 Abs. 1 ZPO).
- Tatsachen, die nicht ausdrücklich bestritten werden, gelten als **zugestanden** (§ 138 Abs. 3 ZPO).
- Aus § 138 Abs. 2 ZPO folgt die **sekundäre Darlegungslast**: Steht die darlegungsbelastete Partei außerhalb des Geschehens, während der Gegner die Umstände kennt, muss der Gegner substantiiert erwidern.

### 3. Gerichtliches Geständnis ([§ 288 ZPO](https://www.gesetze-im-internet.de/zpo/__288.html))

- Das **gerichtliche Geständnis** macht die zugestandene Tatsache beweisbedürftigkeitsfrei (§ 288 ZPO); sie ist der Entscheidung ohne Beweis zugrunde zu legen.
- Widerruf nur unter den engen Voraussetzungen des § 290 ZPO.

### 4. Beweisaufnahme ([§ 355 ZPO](https://www.gesetze-im-internet.de/zpo/__355.html))

- Über **streitige, entscheidungserhebliche** Tatsachen ist Beweis zu erheben (§ 355 ZPO, Grundsatz der Unmittelbarkeit).
- Strengbeweis durch die fünf Beweismittel: Augenschein, Zeugen, Sachverständige, Urkunden, Parteivernehmung.

### 5. Freie Beweiswürdigung ([§ 286 ZPO](https://www.gesetze-im-internet.de/zpo/__286.html))

- Das Gericht entscheidet **nach freier Überzeugung**, ob eine Tatsachenbehauptung für wahr zu erachten ist (§ 286 Abs. 1 ZPO).
- Erforderlich ist ein für das praktische Leben brauchbarer Grad an Gewissheit, der Zweifeln Schweigen gebietet (kein naturwissenschaftlicher Vollbeweis).

### 6. Beweiserleichterungen

- **Anscheinsbeweis**: Bei typischem Geschehensablauf schließt das Gericht von einem feststehenden Sachverhalt auf die Ursache/das Verschulden; der Gegner kann ihn durch ernsthafte Möglichkeit eines atypischen Verlaufs erschüttern.
- **Beweislastumkehr**: in Sonderkonstellationen (z. B. grober Behandlungsfehler, Produzentenhaftung).

## Risiken

- **Beweislast falsch verteilt** — wer für eine rechtsvernichtende Tatsache (Erfüllung) beweisbelastet ist, ist nicht der Anspruchsteller, sondern der Gegner.
- **Anscheinsbeweis verkannt** — bei typischem Geschehensablauf genügt der Vollbeweis nicht; der Anschein muss erschüttert werden.
- **Sekundäre Darlegungslast übersehen** — bei Informationsasymmetrie trifft den Gegner nach § 138 Abs. 2 ZPO eine substantiierte Erklärungspflicht.
- **Geständnis unterschätzt** — ein gerichtliches Geständnis (§ 288 ZPO) bindet und ist nur eingeschränkt widerruflich.

## Ausgabeformat

```
BEWEISLAST-ANALYSE — <Mandat> — <Datum>

Anspruchsgrundlage: <Norm>

I.   Tatsachen-Abgleich (§ 138 ZPO)
     Unstreitig: <…>
     Streitig:   <…>
     Nicht bestritten → zugestanden (§ 138 Abs. 3 ZPO): <…>

II.  Beweislastverteilung
     Anspruchsbegründend (Kläger): <Tatsachen>
     Rechtshindernd/-vernichtend/-hemmend (Beklagter): <Tatsachen>

III. Erklärungs-/Darlegungslast
     Sekundäre Darlegungslast (§ 138 Abs. 2 ZPO)? <…>
     Gerichtliches Geständnis (§ 288 ZPO)? <…>

IV.  Beweisaufnahme (§ 355 ZPO)
     Je streitige Tatsache: Beweismittel + Beweisführer

V.   Würdigung (§ 286 ZPO) / Beweiserleichterung
     Anscheinsbeweis: <typischer Geschehensablauf? Erschütterung?>

Ergebnis (non liquet → zu Lasten der beweisbelasteten Partei): <…>
<Datum>, <Unterschrift Rechtsanwalt>
```

## Quellen

### Statute

- [§ 138 ZPO](https://www.gesetze-im-internet.de/zpo/__138.html), [§ 286 ZPO](https://www.gesetze-im-internet.de/zpo/__286.html), [§ 288 ZPO](https://www.gesetze-im-internet.de/zpo/__288.html), [§ 355 ZPO](https://www.gesetze-im-internet.de/zpo/__355.html)
- [§ 290 ZPO](https://www.gesetze-im-internet.de/zpo/__290.html)

### Kommentare

- Prütting, in: Münchener Kommentar zur ZPO, 7. Aufl. 2025, § 286 Rn. 1 ff.
- Greger, in: Zöller, ZPO, 36. Aufl. 2025, § 138 Rn. 1 ff. (sekundäre Darlegungslast)

### Rechtsprechung

- BGH, Urt. v. 18.01.2018 – I ZR 100/16 (sekundäre Darlegungslast) `[unverifiziert – prüfen]`
- BGH, Urt. v. 19.03.2019 – VI ZR 33/18 (Anscheinsbeweis) `[unverifiziert – prüfen]`
