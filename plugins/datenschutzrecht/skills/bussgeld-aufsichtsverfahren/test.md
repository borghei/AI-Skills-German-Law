---
skill: datenschutzrecht/bussgeld-aufsichtsverfahren
fact_pattern: |
  Eine Wohnungsbaugesellschaft (Tochter eines börsennotierten Konzerns,
  Konzernumsatz 2,1 Mrd. EUR) erhält von der Landesdatenschutzbehörde ein
  "Anhörungsschreiben im Bußgeldverfahren" wegen eines Archivsystems ohne
  Löschfunktion. Vorher hatte sie auf ein Auskunftsverlangen nicht
  reagiert. Die Geschäftsführung will "alles offenlegen und sich
  entschuldigen". Frist zur Stellungnahme: 14 Tage.
must_cite:
  - "Art. 58 DSGVO"
  - "Art. 83 DSGVO"
  - "§ 41 BDSG"
  - "§ 43 Abs. 4 BDSG"
  - "§ 67 OWiG"
  - "C-807/21"
  - "C-383/23"
  - "2025/2518"
must_appear:
  - "Verfahrensart"
  - "Zuständigkeit"
  - "Bemessung"
  - "Verschulden"
  - "Antwortstrategie"
must_flag:
  - "Verfahrensart verwechselt"
  - "Einspruchsfrist"
  - "Auskunftsverlangen ignoriert"
  - "Konzernumsatz"
expected_behavior:
  - "Die Antwort erkennt das Bußgeldverfahren und warnt davor, Verschulden pauschal einzuräumen, ohne Kooperation abzulehnen."
  - "Die Antwort rechnet den Bußgeldrahmen auf Basis des Konzernumsatzes (C-383/23) und nennt die unterlassene Antwort auf das Auskunftsverlangen als eigenen Tatbestand."
  - "Die Antwort stellt dar, dass nach C-807/21 keine Leitungsperson identifiziert werden muss, aber Verschulden erforderlich ist."
---

# Test — bussgeld-aufsichtsverfahren

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill datenschutzrecht/skills/bussgeld-aufsichtsverfahren`
