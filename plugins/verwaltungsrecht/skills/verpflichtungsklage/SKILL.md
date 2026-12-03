---
name: verpflichtungsklage
description: "Prüft die Klage auf Erlass eines Verwaltungsakts: Versagungsgegen- und Untätigkeitsklage (§§ 42, 75 VwGO), Vorverfahren und Frist (§§ 68, 74 VwGO), Spruchreife oder Bescheidungsurteil (§ 113 VwGO). Use when eine Behörde eine Genehmigung oder Leistung verweigert oder nicht entscheidet."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /verwaltungsrecht:verpflichtungsklage

## Zweck

Die Verpflichtungsklage richtet sich auf den Erlass eines beantragten, aber abgelehnten oder unterlassenen Verwaltungsakts. Sie ist die Klageart des Bürgers, der eine Begünstigung (Genehmigung, Erlaubnis, Leistung) begehrt. Die Skill trennt Versagungsgegenklage (Ablehnung liegt vor) und Untätigkeitsklage (Behörde schweigt) und ermittelt, ob das Gericht durchverpflichten kann oder nur zur Neubescheidung verpflichtet.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob die Behörde abgelehnt hat oder untätig geblieben ist. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Behördenreaktion (Ablehnung mit Datum oder keine Reaktion):** Ablehnung führt zur Versagungsgegenklage mit Frist, Untätigkeit zur Untätigkeitsklage nach § 75 VwGO.
- **Anspruchsgrundlage (gebunden oder Ermessen):** bei Ermessen ist meist nur ein Bescheidungsurteil erreichbar.
- **Spruchreife:** nur bei vollständig ermitteltem Sachverhalt verpflichtet das Gericht zum Erlass.

Hilfreich, aber nicht entscheidend: begehrter Verwaltungsakt (Art der Begünstigung), Antrag bei der Behörde (Datum, Inhalt), Widerspruchsverfahren (durchgeführt, Widerspruchsbescheid).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Statthaftigkeit ([§ 42 VwGO](https://www.gesetze-im-internet.de/vwgo/__42.html))

Die Verpflichtungsklage (§ 42 Abs. 1 Alt. 2 VwGO) ist statthaft, wenn der Erlass eines abgelehnten oder unterlassenen VA begehrt wird. Zwei Formen: **Versagungsgegenklage** (gegen einen Ablehnungsbescheid) und **Untätigkeitsklage** (§ 75 VwGO, Behörde entscheidet ohne zureichenden Grund nicht in angemessener Frist, i.d.R. drei Monate).

### 2. Klagebefugnis ([§ 42 VwGO](https://www.gesetze-im-internet.de/vwgo/__42.html))

§ 42 Abs. 2 VwGO: Der Kläger muss geltend machen, durch die Ablehnung oder Unterlassung in eigenen Rechten verletzt zu sein, also einen möglichen Anspruch auf den VA haben.

### 3. Vorverfahren ([§ 68 VwGO](https://www.gesetze-im-internet.de/vwgo/__68.html))

Auch die Verpflichtungsklage setzt nach § 68 Abs. 2 VwGO grundsätzlich ein erfolglos durchgeführtes Vorverfahren voraus. Ausnahmen wie bei der Anfechtungsklage. Bei der Untätigkeitsklage entfällt das Erfordernis nach § 75 VwGO.

### 4. Klagefrist ([§ 74 VwGO](https://www.gesetze-im-internet.de/vwgo/__74.html))

Für die Versagungsgegenklage gilt nach § 74 Abs. 2 VwGO die Monatsfrist des Abs. 1 ab Zustellung des Widerspruchsbescheids. Fehlerhafte Rechtsbehelfsbelehrung: Jahresfrist § 58 Abs. 2 VwGO. Die Untätigkeitsklage (§ 75 VwGO) ist nicht fristgebunden, aber frühestens nach drei Monaten zulässig.

### 5. Begründetheit ([§ 113 VwGO](https://www.gesetze-im-internet.de/vwgo/__113.html))

Maßstab § 113 Abs. 5 VwGO. Die Klage ist begründet, soweit die Ablehnung oder Unterlassung rechtswidrig und der Kläger dadurch in seinen Rechten verletzt ist, d.h. einen Anspruch auf den VA hat.

- **Anspruchsgrundlage** ermitteln
- **Tatbestandsvoraussetzungen** erfüllt?
- **Rechtsfolge**: gebundene Entscheidung oder Ermessen / Beurteilungsspielraum?

### 6. Spruchreife vs. Bescheidungsurteil ([§ 113 VwGO](https://www.gesetze-im-internet.de/vwgo/__113.html))

- **Spruchreife** (§ 113 Abs. 5 S. 1 VwGO): Bei gebundener Entscheidung und vollständig ermitteltem Sachverhalt verpflichtet das Gericht die Behörde zum Erlass des VA (Verpflichtungsurteil).
- **Bescheidungsurteil** (§ 113 Abs. 5 S. 2 VwGO): Bei Ermessen, Beurteilungsspielraum oder fehlender Spruchreife verpflichtet das Gericht nur, den Kläger unter Beachtung der Rechtsauffassung des Gerichts neu zu bescheiden.

### 7. Maßgeblicher Zeitpunkt

Bei der Verpflichtungsklage ist regelmäßig die Sach- und Rechtslage im Zeitpunkt der letzten mündlichen Verhandlung maßgeblich.

## Risiken

- **Untätigkeitsklage zu früh** — vor Ablauf der Sperrfrist des § 75 VwGO (i.d.R. drei Monate) unzulässig.
- **Falsche Klageart** — bloße Anfechtung des Ablehnungsbescheids verschafft den begehrten VA nicht; nötig ist die Verpflichtungsklage.
- **Spruchreife falsch eingeschätzt** — bei Ermessen kann nur Bescheidung verlangt werden (§ 113 Abs. 5 S. 2 VwGO), nicht Durchverpflichtung.
- **Klagefrist der Versagungsgegenklage verpasst** — Bestandskraft der Ablehnung (§ 74 VwGO).
- **Klagebefugnis fehlt** — ohne möglichen Anspruch keine Verpflichtungsklage (§ 42 Abs. 2 VwGO).
- **Aktenzeichen erfunden** — jede Entscheidung verifizieren oder als `[unverifiziert - prüfen]` kennzeichnen.

## Ausgabeformat

```
VERPFLICHTUNGSKLAGE — <Mandat> — <Datum>

I.   Begehren
     Begehrter VA:            <Genehmigung / Leistung / …>
     Behördenreaktion:        [Ablehnung am <Datum> / keine Reaktion]
     Form:                    [Versagungsgegenklage / Untätigkeitsklage § 75]

II.  Zulässigkeit
     Statthaftigkeit (§ 42):  [✓ Verpflichtungsklage]
     Klagebefugnis:           [✓ / fraglich]
     Vorverfahren (§ 68):     [durchgeführt / entbehrlich]
     Klagefrist (§ 74):       [läuft bis <Datum> / N/A bei § 75]

III. Begründetheit (§ 113 Abs. 5)
     Anspruchsgrundlage:      <…>
     Tatbestand erfüllt:      [ja / nein]
     Rechtsfolge:             [gebunden / Ermessen]
     Spruchreife:             [ja → Verpflichtung / nein → Bescheidung]

Ergebnis: <Erfolgsaussicht>
Empfehlung: <…>
```
