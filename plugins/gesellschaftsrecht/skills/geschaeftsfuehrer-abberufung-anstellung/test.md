---
skill: gesellschaftsrecht/geschaeftsfuehrer-abberufung-anstellung
fact_pattern: |
  GmbH mit drei Gesellschaftern (A 45 %, B 35 %, C 20 %). C ist zugleich
  Geschäftsführer mit Fünfjahresvertrag bis 2029. A erfährt am 10.11.2026
  von Spesenbetrug durch C, informiert B am 20.11.2026; eine
  Gesellschafterversammlung ist für den 15.12.2026 geplant. A will C
  abberufen und fristlos kündigen. Die Satzung erlaubt die Abberufung nur
  aus wichtigem Grund.
must_cite:
  - "§ 38 GmbHG"
  - "§ 46 Nr. 5 GmbHG"
  - "§ 39 GmbHG"
  - "§ 626 BGB"
  - "II ZR 318/96"
  - "II ZR 77/16"
must_appear:
  - "Zuständigkeit"
  - "Abberufung"
  - "Stimmverbot"
  - "Zwei-Wochen-Frist"
  - "Registeranmeldung"
must_flag:
  - "Zwei-Wochen-Frist"
  - "Organ und Vertrag vermengt"
  - "Falsches Organ"
  - "Entlastung"
expected_behavior:
  - "Die Antwort erkennt, dass die Frist nach § 626 Abs. 2 BGB mit Kenntnis der Gesellschafterversammlung beginnt, eine Einberufung erst zum 15.12. aber als unangemessene Verzögerung zulasten der GmbH wirken kann, und empfiehlt sofortige Einberufung."
  - "Die Antwort verneint das Stimmrecht von C bei der Abberufung aus wichtigem Grund."
  - "Die Antwort trennt Abberufung und Kündigung und nennt die Registeranmeldung nach § 39 GmbHG sowie das Sperren von Vollmachten."
---

# Test — geschaeftsfuehrer-abberufung-anstellung

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill gesellschaftsrecht/skills/geschaeftsfuehrer-abberufung-anstellung`
