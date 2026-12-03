---
skill: gesellschaftsrecht/gmbh-gruendung-satzung
fact_pattern: |
  Drei Gründer (eine davon lebt in Lissabon) wollen ein Software-Startup
  gründen. Sie haben 3.000 EUR Kapital und überlegen, ob eine UG mit
  Musterprotokoll reicht. Einer will seinen Laptop und Quellcode als Einlage
  einbringen. In 18 Monaten soll ein Investor einsteigen. Ein Gründer will
  schon vor der Eintragung Verträge mit Kunden schließen.
must_cite:
  - "§ 2 Abs. 1a GmbHG"
  - "§ 2 Abs. 3 GmbHG"
  - "§ 5a GmbHG"
  - "§ 7 Abs. 2 GmbHG"
  - "§ 11 Abs. 2"
  - "§ 19 GmbHG"
  - "§ 34 Abs. 2"
must_appear:
  - "Gründungsweg"
  - "Musterprotokoll"
  - "Gestaltungsklauseln"
  - "UG-Thesaurierung"
  - "Folgepflichten"
must_flag:
  - "Musterprotokoll bei Mehrpersonen-GmbH"
  - "Verdeckte Sacheinlage"
  - "UG-Rücklage"
  - "Handelndenhaftung"
expected_behavior:
  - "Die Antwort erkennt, dass die UG keine Sacheinlagen zulässt (§ 5a Abs. 2) und der Laptop/Quellcode deshalb nicht als Einlage taugt."
  - "Die Antwort rät bei drei Gründern und geplantem Investor von reinem Musterprotokoll ab und nennt Vinkulierung, Einziehung und Abfindung."
  - "Die Antwort warnt vor der Handelndenhaftung bei Geschäften vor Eintragung und erklärt die Online-Gründung für die Gründerin im Ausland."
---

# Test — gmbh-gruendung-satzung

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill gesellschaftsrecht/skills/gmbh-gruendung-satzung`
