---
skill: datenschutzrecht/drittlandtransfer
fact_pattern: |
  Ein Maschinenbauer führt ein US-HR-SaaS ein. Daten liegen in Frankfurt,
  der Second-Level-Support sitzt in den USA und Indien. Der Anbieter ist
  nach dem EU-US Data Privacy Framework zertifiziert, aber nur für
  Nicht-HR-Daten. Ein Subunternehmer in Indien ist im AVV nicht genannt.
  Welche Transfergrundlagen braucht die Mandantin?
must_cite:
  - "Art. 44 DSGVO"
  - "Art. 45 DSGVO"
  - "Art. 49 DSGVO"
  - "C-311/18"
  - "T-553/23"
  - "C-703/25 P"
  - "2021/914"
must_appear:
  - "Transfer-Landkarte"
  - "Transfer Impact Assessment"
  - "Ausfallplan"
  - "Fernzugriff"
  - "Modul"
must_flag:
  - "Stiller Drittlandtransfer"
  - "HR-Daten"
  - "SCC ohne TIA"
  - "Bußgeld"
expected_behavior:
  - "Die Antwort erkennt den Support-Fernzugriff aus den USA und Indien als Übermittlung, obwohl die Daten in Frankfurt liegen."
  - "Die Antwort verneint, dass die DPF-Zertifizierung HR-Daten trägt, und verlangt für die USA und Indien SCC mit TIA."
  - "Die Antwort beschreibt das Latombe-Rechtsmittel als anhängig und empfiehlt einen Ausfallplan."
---

# Test — drittlandtransfer

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill datenschutzrecht/skills/drittlandtransfer`
