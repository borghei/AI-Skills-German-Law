---
name: repressalienschutz
description: "Prüft Repressalienschutz nach dem HinSchG: Schutzvoraussetzungen (§ 33 HinSchG), Verbot und Beweislastumkehr (§ 36 HinSchG), Schadensersatz (§ 37 HinSchG). Use when ein Hinweisgeber nach seiner Meldung gekündigt, abgemahnt oder versetzt wurde oder ein Arbeitgeber eine solche Maßnahme plant."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /hinweisgeberschutz:repressalienschutz

## Zweck

Der materielle Kern des HinSchG ist das **Repressalienverbot**: Wer eine geschützte Meldung abgibt, darf dafür keine berufliche Benachteiligung erleiden. Die **Beweislastumkehr** verschiebt das Prozessrisiko auf den Arbeitgeber — erleidet der Hinweisgeber nach der Meldung einen Nachteil, wird die Repressalie vermutet.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob die Meldung geschützt war, denn nur dann greift die Beweislastumkehr. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Meldung oder Offenlegung (Datum, Kanal):** nur eine Meldung nach § 17, § 28 oder eine Offenlegung nach § 32 HinSchG löst den Schutz aus.
- **Hinreichender Grund zum Zeitpunkt der Meldung:** fehlt er, entfällt der Schutz nach § 33 HinSchG vollständig.
- **Maßnahme und zeitlicher Zusammenhang:** eine Benachteiligung kurz nach der Meldung löst die Vermutung des § 36 Abs. 2 HinSchG aus.
- **Begründung des Arbeitgebers:** nur sachliche, meldungsunabhängige Gründe können die Vermutung widerlegen.

Hilfreich, aber nicht entscheidend: Art der Maßnahme im Einzelnen (Kündigung, Abmahnung, Versetzung, Nichtbeförderung, Mobbing).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Schutzvoraussetzungen § 33 HinSchG

- Geschützte Meldung über einen internen Meldeweg (§ 17), externen Meldeweg (§ 28) oder eine Offenlegung (§ 32).
- **Hinreichender Grund** zur Annahme, dass die gemeldete Information zum Zeitpunkt der Meldung der Wahrheit entsprach (§ 33 Abs. 1 Nr. 3 HinSchG) — Gutgläubigkeit genügt, Richtigkeit ist nicht erforderlich.
- Information betrifft Verstöße im sachlichen Anwendungsbereich (§ 2 HinSchG).

### 2. Verbot von Repressalien § 36 Abs. 1 HinSchG

- **Repressalien** gegen hinweisgebende Personen sind verboten, einschließlich Androhung und Versuch.
- Erfasst werden u. a. Kündigung, Abmahnung, Versetzung, Versagung einer Beförderung, Disziplinarmaßnahme, Diskriminierung, Rufschädigung.

### 3. Beweislastumkehr § 36 Abs. 2 HinSchG

- Erleidet der Hinweisgeber eine **Benachteiligung im Zusammenhang mit seiner beruflichen Tätigkeit** und macht er geltend, diese sei Folge der Meldung, so wird **vermutet**, dass die Benachteiligung eine Repressalie ist.
- Der Arbeitgeber muss dann **beweisen**, dass die Maßnahme auf hinreichend gerechtfertigten Gründen beruhte und nicht an die Meldung anknüpft.

### 4. Schadensersatz § 37 HinSchG

- Bei Verstoß gegen das Repressalienverbot ist der Verursacher zum **Ersatz des entstehenden Schadens** verpflichtet (§ 37 Abs. 1).
- Kein Anspruch auf Begründung eines Arbeitsverhältnisses oder Beförderung (§ 37 Abs. 2).
- Daneben: arbeitsrechtliche Unwirksamkeit der Kündigung, allgemeine Ansprüche.

### 5. Grenzen des Schutzes

- Kein Schutz bei **vorsätzlich oder grob fahrlässig falscher Meldung** (§ 38 HinSchG: umgekehrter Schadensersatzanspruch des Betroffenen).
- Keine Privilegierung bei bewusst unrichtigen Angaben.

## Risiken / typische Fehler

- **Beweislastumkehr** verkannt — der Arbeitgeber trägt nach § 36 Abs. 2 HinSchG die Beweislast, nicht der Hinweisgeber.
- **Repressalie** zeitnah zur Meldung ausgesprochen — enger zeitlicher Zusammenhang stützt die Vermutung.
- **Hinreichender Grund** des Hinweisgebers ignoriert — Schutz besteht auch bei objektiv unzutreffender, aber gutgläubiger Meldung.
- **Frist** und Form arbeitsrechtlicher Gegenwehr (z. B. 3-Wochen-Frist der Kündigungsschutzklage) versäumt.
- Maßnahme ohne dokumentierte, von der Meldung unabhängige Gründe — Beweisführung des Arbeitgebers scheitert.

## Ausgabeformat

```
REPRESSALIENSCHUTZ — PRÜFPROTOKOLL — <Mandant> — <Datum>

I.    Geschützte Meldung § 33      Weg: [intern § 17 / extern § 28 / Offenlegung § 32]
II.   Hinreichender Grund § 33 Abs. 1 Nr. 3  [gutgläubig / zweifelhaft / fehlend]
III.  Maßnahme                     [Kündigung / Versetzung / Abmahnung / …]
IV.   Zeitlicher Zusammenhang      Meldung: <Datum>  Maßnahme: <Datum>
V.    Repressalienverbot § 36 Abs.1 [einschlägig / nicht einschlägig]
VI.   Beweislastumkehr § 36 Abs.2  Vermutung greift: [✓/✗]  Gegenbeweis AG: <…>
VII.  Schadensersatz § 37          Position: <Verdienstausfall / immateriell / …>
VIII. Flankierende Ansprüche       [Kündigungsschutzklage / Weiterbeschäftigung]

Hinweis: Bei vorsätzlich falscher Meldung droht Gegenanspruch nach § 38 HinSchG.
```

## Quellen

### Statute

- [§ 33 HinSchG](https://www.gesetze-im-internet.de/hinschg/__33.html) (Voraussetzungen für den Schutz)
- [§ 33 Abs. 1 Nr. 3 HinSchG](https://www.gesetze-im-internet.de/hinschg/__33.html) (Hinreichender Grund zur Annahme der Wahrheit)
- [§ 36 HinSchG](https://www.gesetze-im-internet.de/hinschg/__36.html) (Verbot von Repressalien, Abs. 2 Beweislastumkehr)
- [§ 37 HinSchG](https://www.gesetze-im-internet.de/hinschg/__37.html) (Schadensersatz)
- [§ 38 HinSchG](https://www.gesetze-im-internet.de/hinschg/__38.html) (Schadensersatz bei falscher Meldung)
- [Richtlinie (EU) 2019/1937](https://eur-lex.europa.eu/eli/dir/2019/1937/oj) (Art. 19–21 Schutzmaßnahmen)

### Sekundärliteratur

- Reufels, Hinweisgeberschutz, 1. Aufl. 2024
- Schmidt-Husson, HinSchG-Praxiskommentar, 2. Aufl. 2024
- BeckOK HinSchG (Online)
