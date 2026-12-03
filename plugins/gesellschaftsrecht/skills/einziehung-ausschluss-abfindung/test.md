---
skill: gesellschaftsrecht/einziehung-ausschluss-abfindung
fact_pattern: |
  Zwei-Personen-GmbH (A 60 %, B 40 %). B hat als Geschäftsführer
  Firmengelder für private Zwecke verwendet. Die Satzung erlaubt die
  Einziehung "aus wichtigem Grund" gegen Abfindung zum Buchwert (ca.
  80.000 EUR); der Ertragswert des Anteils liegt bei ca. 900.000 EUR. Die
  GmbH hat 25.000 EUR Stammkapital und 150.000 EUR freie Rücklagen. A will
  B "rauswerfen".
must_cite:
  - "§ 34 GmbHG"
  - "§ 30 GmbHG"
  - "§ 46 GmbHG"
  - "§ 40 GmbHG"
  - "II ZR 109/11"
  - "II ZR 58/91"
  - "II ZR 77/16"
must_appear:
  - "Satzungsgrundlage"
  - "Stimmverbot"
  - "Kapitalschutz"
  - "Abfindung"
  - "Haftung der Mitgesellschafter"
must_flag:
  - "Keine Satzungsgrundlage"
  - "Stimmverbot"
  - "Abfindung aus gebundenem Vermögen"
  - "Buchwertklausel"
expected_behavior:
  - "Die Antwort bejaht einen wichtigen Grund und das Stimmverbot von B, sodass A allein beschließen kann, und weist auf das Anfechtungsrisiko hin."
  - "Die Antwort erkennt das grobe Missverhältnis zwischen Buchwert und Ertragswert und hält eine angemessene Abfindung für geschuldet."
  - "Die Antwort prüft, ob die Abfindung aus freiem Vermögen gezahlt werden kann, und warnt vor der persönlichen Haftung von A nach II ZR 109/11; Zwangsabtretung als Alternative."
---

# Test — einziehung-ausschluss-abfindung

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill gesellschaftsrecht/skills/einziehung-ausschluss-abfindung`
