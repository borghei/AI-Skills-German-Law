---
name: durchsuchung-beschlagnahme
description: "Prüft Durchsuchung und Beschlagnahme: beim Beschuldigten und bei Dritten (§§ 102, 103 StPO), Richtervorbehalt (§ 105 StPO), Beschlagnahmeverbote (§ 97 StPO), Antrag nach § 98 StPO. Use when Wohnung, Büro oder Kanzlei durchsucht wurde oder Gegenstände mitgenommen wurden."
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

# /strafrecht:durchsuchung-beschlagnahme

## Zweck

Durchsuchung und Beschlagnahme sind grundrechtsintensive Zwangsmaßnahmen (Art. 13 GG, Art. 14 GG). Dieser Skill prüft die **Rechtmäßigkeit** der Anordnung — insbesondere den **Richtervorbehalt** —, die **Verhältnismäßigkeit** und die Folgen für die **Verwertung** sichergestellter Beweismittel. Er unterscheidet die Durchsuchung beim Beschuldigten von der beim unverdächtigen Dritten und prüft die Beschlagnahmeverbote.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob ein richterlicher Beschluss vorlag und wie bestimmt er war. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Richterlicher Beschluss (Datum, Tatvorwurf, Inhalt):** fehlt er oder ist er zu unbestimmt, kommt es auf die Begründung von Gefahr im Verzug an.
- **Beschuldigter oder Dritter:** bei Dritten sind die Voraussetzungen des § 103 StPO strenger.
- **Berufsgeheimnisträger betroffen:** für Unterlagen von Anwalt, Arzt oder Geistlichem können Beschlagnahmeverbote nach § 97 StPO greifen.

Hilfreich, aber nicht entscheidend: sichergestellte oder beschlagnahmte Gegenstände, bereits erklärter Widerspruch gegen die Beschlagnahme.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Ermächtigungsgrundlage der Durchsuchung

- Beim **Beschuldigten**: [§ 102 StPO](https://www.gesetze-im-internet.de/stpo/__102.html) — Auffinden von Beweismitteln oder Ergreifung; Anfangsverdacht genügt.
- Bei **anderen Personen** (Dritten): [§ 103 StPO](https://www.gesetze-im-internet.de/stpo/__103.html) — nur bei konkreten Tatsachen, dass sich gesuchte Spur/Gegenstand dort befindet; engere Voraussetzungen.

### 2. Anordnung — Richtervorbehalt ([§ 105 StPO](https://www.gesetze-im-internet.de/stpo/__105.html))

- **Grundsatz: Richtervorbehalt.** Anordnung durch den Richter.
- **Ausnahme: Gefahr im Verzug** → Staatsanwaltschaft und ihre Ermittlungspersonen. Gefahr im Verzug muss mit **einzelfallbezogenen Tatsachen** dokumentiert sein; eine bloße Routineannahme genügt nicht (Verhältnismäßigkeit, effektiver Grundrechtsschutz).
- Inhaltliche Anforderungen an den Beschluss: Tatvorwurf, zu suchende Beweismittel, Begrenzung — ein zu unbestimmter Beschluss ist rechtswidrig.

### 3. Beschlagnahme / Sicherstellung ([§ 94 StPO](https://www.gesetze-im-internet.de/stpo/__94.html), [§ 98 StPO](https://www.gesetze-im-internet.de/stpo/__98.html))

- Sicherstellung formlos; Beschlagnahme bei Gewahrsamsbruch (§ 94 StPO).
- **Richtervorbehalt** auch hier: Beschlagnahme nur durch das Gericht, bei Gefahr im Verzug durch StA / Ermittlungspersonen (§ 98 Abs. 1 StPO).
- Bei Anordnung ohne richterliche Bestätigung: binnen drei Tagen gerichtliche Bestätigung beantragen (§ 98 Abs. 2 StPO). Der Betroffene kann jederzeit die **gerichtliche Entscheidung** nach § 98 Abs. 2 S. 2 StPO beantragen.

### 4. Beschlagnahmeverbote ([§ 97 StPO](https://www.gesetze-im-internet.de/stpo/__97.html))

- Schriftverkehr zwischen Beschuldigtem und **Berufsgeheimnisträgern** (§ 53 StPO) ist beschlagnahmefrei.
- Aufzeichnungen, Mitteilungen und sonstige Gegenstände, auf die sich das Zeugnisverweigerungsrecht erstreckt.
- Reichweite und Ausnahmen (z. B. Tatbeteiligung des Geheimnisträgers) prüfen.

### 5. Verhältnismäßigkeit & Verwertung

- **Verhältnismäßigkeit**: Eignung, Erforderlichkeit, Angemessenheit; Zufallsfunde nach § 108 StPO gesondert prüfen.
- **Verwertung**: Bei schwerwiegendem, bewusstem Verstoß gegen den Richtervorbehalt oder bei Verletzung eines Beschlagnahmeverbots kommt ein **Beweisverwertungsverbot** in Betracht (Abwägungslehre; gefestigte Rechtsprechung nur mit Fundstelle zitieren, sonst `[unverifiziert – prüfen]`).

## Risiken

- **Gefahr im Verzug** zu Unrecht angenommen → Anordnung rechtswidrig, mögliches Beweisverwertungsverbot.
- **Unbestimmter Durchsuchungsbeschluss** (kein konkreter Tatvorwurf, keine Begrenzung) → rechtswidrig.
- **Beschlagnahmeverbot** nach § 97 StPO übersehen (Berufsgeheimnisträger) → unverwertbar.
- **Verhältnismäßigkeit** nicht dokumentiert; Zufallsfunde ohne § 108 StPO verwertet.
- Frist für den **Antrag auf gerichtliche Entscheidung** versäumt.

## Ausgabeformat

```
DURCHSUCHUNG / BESCHLAGNAHME — <Az.> — <Datum>
VERTRAULICH — STRAFVERTEIDIGUNG

I.    Maßnahme                        <Durchsuchung / Beschlagnahme>
      Betroffener:                    [Beschuldigter § 102 / Dritter § 103]
II.   Anordnung                       [§ 105 StPO]
      Richterlicher Beschluss:        [✅ / ❌]
      Gefahr im Verzug begründet:     [✅ / ⚠️ zweifelhaft]
III.  Beschlagnahme                   [§ 94 StPO / § 98 StPO]
      Gerichtliche Bestätigung:       [✅ / offen]
IV.   Beschlagnahmeverbote            [§ 97 StPO]
      Berufsgeheimnisträger:          [ja / nein]
V.    Verhältnismäßigkeit / Verwertung
      Verwertungsverbot:              [🟢 nein / 🔴 prüfen]

Empfehlung: <…>
Nächster Schritt: <Antrag § 98 Abs. 2 StPO / Beschwerde>
```

## Quellen

- [§ 102 StPO](https://www.gesetze-im-internet.de/stpo/__102.html), [§ 103 StPO](https://www.gesetze-im-internet.de/stpo/__103.html), [§ 105 StPO](https://www.gesetze-im-internet.de/stpo/__105.html)
- [§ 94 StPO](https://www.gesetze-im-internet.de/stpo/__94.html), [§ 97 StPO](https://www.gesetze-im-internet.de/stpo/__97.html), [§ 98 StPO](https://www.gesetze-im-internet.de/stpo/__98.html), [§ 108 StPO](https://www.gesetze-im-internet.de/stpo/__108.html)
- Meyer-Goßner / Schmitt, StPO, 67. Aufl. 2024, § 105 Rn. 1 ff.
- Rechtsprechung zu Gefahr im Verzug / Verwertungsverbot: `[unverifiziert – prüfen]`
