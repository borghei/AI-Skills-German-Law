---
name: selbststaendiges-beweisverfahren
description: "Sichert Beweise im selbständigen Beweisverfahren: Zulässigkeit (§ 485 ZPO), Antragsinhalt (§ 487 ZPO), Verfahren und Verwertung (§§ 490, 493 ZPO), oft in Bausachen. Use when ein Baumangel oder Schaden per Gutachten festgehalten werden soll, bevor er beseitigt wird oder verloren geht."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /prozessrecht:selbststaendiges-beweisverfahren

## Zweck

Das selbständige Beweisverfahren sichert Beweise, bevor sie verloren gehen, oder klärt vor einem Prozess Tatsachen (etwa Bauschäden), um einen Rechtsstreit zu vermeiden oder vorzubereiten. Fehler beim Antrag — etwa eine unzureichende Bezeichnung der Tatsachen oder des Gegners — machen das gesicherte Gutachten im späteren Prozess wertlos.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, auf welchen Zulässigkeitsgrund sich der Antrag stützt und wie genau die Beweisfragen formuliert sind. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Sicherungsgrund (Verlustgefahr oder rechtliches Interesse):** ohne einen der Gründe des § 485 ZPO ist der Antrag unzulässig.
- **Konkrete Beweisfragen:** unbestimmte Tatsachen nach § 487 ZPO führen zur Zurückweisung oder zu einem unbrauchbaren Gutachten.
- **Gegner:** nur gegenüber dem richtigen Gegner wirkt das Ergebnis im Hauptprozess nach § 493 ZPO.
- **Anhängigkeit eines Hauptprozesses:** entscheidet über die Zuständigkeit nach § 486 ZPO.

Hilfreich, aber nicht entscheidend: Streitgegenstand und Zweck der Beweissicherung (Mangel, Schadensbild, Zustand), Beweismittel (Augenschein, Zeugen, Sachverständigengutachten), bei unbekanntem Gegner die Begründung nach § 494 ZPO.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Zulässigkeit ([§ 485 ZPO](https://www.gesetze-im-internet.de/zpo/__485.html))

- Während oder außerhalb eines Streitverfahrens auf Antrag, wenn der **Gegner zustimmt** oder zu besorgen ist, dass das **Beweismittel verloren** geht oder seine Benutzung erschwert wird (§ 485 Abs. 1 ZPO).
- Ohne anhängigen Rechtsstreit kann die schriftliche **Begutachtung durch einen Sachverständigen** verlangt werden, wenn ein **rechtliches Interesse** besteht (§ 485 Abs. 2 ZPO) — Zustand einer Sache, Ursache eines Schadens/Mangels, Aufwand der Beseitigung.

### 2. Inhalt des Antrags ([§ 487 ZPO](https://www.gesetze-im-internet.de/zpo/__487.html))

Der Antrag muss enthalten (§ 487 ZPO):

1. Bezeichnung des **Gegners**,
2. Bezeichnung der **zu beweisenden Tatsachen**,
3. Benennung der **Zeugen** oder Bezeichnung der anderen Beweismittel,
4. **Glaubhaftmachung** der die Zulässigkeit und Zuständigkeit begründenden Tatsachen.

### 3. Zuständigkeit (§ 486 ZPO)

- Bei anhängigem Rechtsstreit: das **Prozessgericht**.
- Sonst: das Gericht, bei dem die Hauptsache anhängig zu machen wäre, oder bei Dringlichkeit das Amtsgericht am Ort der Beweisaufnahme.

### 4. Verfahren ([§ 490 ZPO](https://www.gesetze-im-internet.de/zpo/__490.html))

- Das Gericht entscheidet über den Antrag durch **Beschluss** (§ 490 Abs. 1 ZPO).
- Der **Beweisbeschluss** bezeichnet die zu vernehmenden Zeugen, den Sachverständigen und die Tatsachen (§ 490 Abs. 2 ZPO).

### 5. Verwertung im Hauptprozess ([§ 493 ZPO](https://www.gesetze-im-internet.de/zpo/__493.html))

- Beruft sich eine Partei im Hauptprozess auf die selbständig erhobenen Beweise, stehen sie einer **Beweisaufnahme vor dem Prozessgericht gleich** (§ 493 Abs. 1 ZPO).
- Voraussetzung: **Parteiidentität** und **Identität der Beweisfrage**.
- Frist zur Klageerhebung auf Antrag (§ 494a ZPO); sonst Kostenlast.

## Risiken

- **Tatsachen unzureichend bezeichnet** — pauschale Beweisfragen nach § 487 ZPO machen das Gutachten im Hauptprozess wertlos.
- **Falscher Gegner** — fehlende Parteiidentität schließt die Verwertung nach § 493 ZPO aus.
- **Zulässigkeitsgrund fehlt** — ohne Verlustgefahr oder rechtliches Interesse (§ 485 ZPO) ist der Antrag unzulässig.
- **Fristsetzung zur Klageerhebung übersehen** — der Gegner kann nach § 494a ZPO eine Frist erzwingen; sonst Kostenrisiko.

## Ausgabeformat

```
SELBSTÄNDIGES BEWEISVERFAHREN — <Mandat> — <Datum>

An das <Gericht>

Antragsteller: <Name, Anschrift>
Antragsgegner: <Name, Anschrift>

I.   Zulässigkeit (§ 485 ZPO)
     Grund: [ ] Einverständnis  [ ] Verlustgefahr  [ ] rechtliches Interesse
     <Begründung>

II.  Antrag (§ 487 ZPO)
     1. Gegner: <…>
     2. Zu beweisende Tatsachen: <Mängel / Zustand / Ursache>
     3. Beweismittel: [ ] Augenschein  [ ] Zeuge  [ ] Sachverständigengutachten
     4. Glaubhaftmachung: <Anlagen>

III. Beweisfragen
     1. <…>
     2. <…>

IV.  Verwertung im Hauptprozess (§ 493 ZPO)
     Parteiidentität: <…>   Identität der Beweisfrage: <…>

Hinweis: Fristsetzung zur Klageerhebung möglich (§ 494a ZPO).
<Datum>, <Unterschrift Rechtsanwalt>
```

## Quellen

### Statute

- [§ 485 ZPO](https://www.gesetze-im-internet.de/zpo/__485.html), [§ 487 ZPO](https://www.gesetze-im-internet.de/zpo/__487.html), [§ 490 ZPO](https://www.gesetze-im-internet.de/zpo/__490.html), [§ 493 ZPO](https://www.gesetze-im-internet.de/zpo/__493.html)
- [§ 486 ZPO](https://www.gesetze-im-internet.de/zpo/__486.html), [§ 494a ZPO](https://www.gesetze-im-internet.de/zpo/__494a.html)

### Kommentare

- Herget, in: Zöller, ZPO, 36. Aufl. 2025, § 485 Rn. 1 ff.
- Werner / Pastor, Der Bauprozess, 18. Aufl. 2024, Rn. 70 ff. (selbständiges Beweisverfahren in Bausachen)

### Rechtsprechung

- BGH, Beschl. v. 16.09.2004 – III ZB 33/04 (Verwertung, § 493 ZPO) `[unverifiziert – prüfen]`
