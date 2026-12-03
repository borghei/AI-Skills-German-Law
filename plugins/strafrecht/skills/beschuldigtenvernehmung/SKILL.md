---
name: beschuldigtenvernehmung
description: "Prüft eine konkrete Beschuldigtenvernehmung auf Fehler: Belehrung über Schweigerecht und Verteidigerkonsultation (§§ 136, 163a StPO), verbotene Vernehmungsmethoden (§ 136a StPO), Widerspruch. Use when jemand bei Polizei oder Staatsanwaltschaft ausgesagt hat und die Aussage angegriffen werden soll."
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

# /strafrecht:beschuldigtenvernehmung

## Zweck

Die Aussage des Beschuldigten ist nur verwertbar, wenn die Vernehmung **ordnungsgemäß** war. Dieser Skill prüft die **Belehrung** nach [§ 136 StPO](https://www.gesetze-im-internet.de/stpo/__136.html) (Schweigerecht, Verteidigerkonsultation), das Verbot bestimmter Methoden nach [§ 136a StPO](https://www.gesetze-im-internet.de/stpo/__136a.html) und die Übertragung dieser Garantien auf die polizeiliche Vernehmung ([§ 163a StPO](https://www.gesetze-im-internet.de/stpo/__163a.html)). Im Mittelpunkt steht die Frage, ob ein **Belehrungsfehler** oder eine verbotene Methode zu einem **Beweisverwertungsverbot** führt.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob und wie belehrt wurde und was nach einem Verteidigerwunsch geschah. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Belehrung über Schweigerecht und Verteidigerkonsultation (Wortlaut, Protokoll):** ein Belehrungsfehler führt grundsätzlich zum Verwertungsverbot, aber nur bei rechtzeitigem Widerspruch.
- **Verteidigerwunsch und Reaktion:** eine fortgesetzte Vernehmung trotz Verteidigerwunsch ist ein eigenständiger Verfahrensfehler.
- **Anhaltspunkte für Täuschung, Drohung, Zwang oder Ermüdung:** verbotene Vernehmungsmethoden nach § 136a StPO führen zu einem Verwertungsverbot, das nicht von einem Widerspruch abhängt.
- **Widerspruch in der Hauptverhandlung:** ohne ihn ist ein Belehrungsfehler nach der Widerspruchslösung verloren.

Hilfreich, aber nicht entscheidend: vernehmende Stelle (Polizei, StA, Richter).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Belehrung ([§ 136 Abs. 1 StPO](https://www.gesetze-im-internet.de/stpo/__136.html))

Zu Beginn der Vernehmung ist zu eröffnen, welche Tat vorgeworfen wird, und zu belehren über:

- das **Schweigerecht** — es steht dem Beschuldigten frei, sich zur Sache zu äußern oder nicht auszusagen;
- das Recht, **jederzeit, auch vor der Vernehmung, einen Verteidiger zu befragen** (Verteidigerkonsultation);
- das Recht, Beweiserhebungen zu beantragen, und auf Hinweise zur Pflichtverteidigung.

**Belehrungsfehler**: Unterbleibt die Belehrung über Schweigerecht oder Verteidigerkonsultation, ist die Aussage grundsätzlich unverwertbar (qualifizierte Belehrung bei früherem Fehler beachten).

### 2. Verbotene Vernehmungsmethoden ([§ 136a StPO](https://www.gesetze-im-internet.de/stpo/__136a.html))

Verboten sind u. a. **Misshandlung, Ermüdung, körperlicher Eingriff, Verabreichung von Mitteln, Quälerei, Täuschung, Hypnose, Zwang und Drohung** mit unzulässiger Maßnahme sowie das Versprechen gesetzlich nicht vorgesehener Vorteile.

### 3. Verwertungsverbot ([§ 136a Abs. 3 StPO](https://www.gesetze-im-internet.de/stpo/__136a.html))

Aussagen, die unter Verstoß gegen die Verbote des § 136a StPO zustande kamen, dürfen **auch mit Zustimmung des Beschuldigten nicht verwertet** werden — **unverzichtbares (absolutes) Beweisverwertungsverbot** (§ 136a Abs. 3 S. 2 StPO). Davon zu unterscheiden ist das aus Belehrungsfehlern folgende, von einem **rechtzeitigen Widerspruch** abhängige Verwertungsverbot.

### 4. Polizeiliche Vernehmung ([§ 163a StPO](https://www.gesetze-im-internet.de/stpo/__163a.html))

- § 163a StPO überträgt die Garantien (Belehrung, Methodenverbote) auf die **polizeiliche Vernehmung** im Ermittlungsverfahren (§ 163a Abs. 3, 4 StPO).
- Das Recht, sich eines Verteidigers zu bedienen, folgt ergänzend aus [§ 137 StPO](https://www.gesetze-im-internet.de/stpo/__137.html).

### 5. Widerspruch / Rechtsfolge

- Bei aus Belehrungsfehlern folgenden Verwertungsverboten: **rechtzeitiger Widerspruch** bis zu dem in § 257 StPO bezeichneten Zeitpunkt (Widerspruchslösung; gefestigte Rechtsprechung nur mit Fundstelle, sonst `[unverifiziert – prüfen]`).
- Fernwirkung gesondert prüfen (umstritten).

## Risiken

- **Belehrungsfehler** (kein Hinweis auf Schweigerecht/Verteidigerkonsultation) → Verwertungsverbot, aber nur bei Widerspruch.
- **Verbotene Vernehmungsmethoden** (Täuschung, Drohung, Ermüdung) → absolutes Verwertungsverbot nach § 136a Abs. 3 StPO.
- **Widerspruch** versäumt → Aussage trotz Belehrungsfehler verwertbar.
- Verlangen nach Verteidiger missachtet (faktische Vereitelung der Verteidigerkonsultation).

## Ausgabeformat

```
BESCHULDIGTENVERNEHMUNG — <Az.> — <Datum>
VERTRAULICH — STRAFVERTEIDIGUNG

I.    Vernehmende Stelle              <Polizei / StA / Richter>   [§ 163a StPO]
II.   Belehrung                       [§ 136 StPO]
      Schweigerecht:                  [✅ / ❌]
      Verteidigerkonsultation:        [✅ / ❌]
III.  Vernehmungsmethoden             [§ 136a StPO]
      Täuschung/Drohung/Zwang:        [keine / 🔴 vorhanden]
IV.   Verwertungsverbot
      § 136a Abs. 3 (absolut):        [nein / 🔴 ja]
      Belehrungsfehler (Widerspruch): [n. a. / rechtzeitig / versäumt]

Empfehlung: <…>
Nächster Schritt: <Verwertungswiderspruch bis § 257 StPO>
```

## Quellen

- [§ 136 StPO](https://www.gesetze-im-internet.de/stpo/__136.html), [§ 136a StPO](https://www.gesetze-im-internet.de/stpo/__136a.html), [§ 163a StPO](https://www.gesetze-im-internet.de/stpo/__163a.html), [§ 137 StPO](https://www.gesetze-im-internet.de/stpo/__137.html)
- Meyer-Goßner / Schmitt, StPO, 67. Aufl. 2024, § 136 Rn. 1 ff., § 136a Rn. 1 ff.
- BGH-Rechtsprechung zur Widerspruchslösung und qualifizierten Belehrung: `[unverifiziert – prüfen]`
