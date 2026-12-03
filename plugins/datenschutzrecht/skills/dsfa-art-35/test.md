---
skill: datenschutzrecht/dsfa-art-35
fact_pattern: |
  Ein Logistikunternehmen (600 Beschäftigte, Betriebsrat) will ein
  KI-gestütztes System einführen, das GPS-Daten der Fahrer auswertet,
  Fahrverhalten bewertet und automatisch Schichtvorschläge macht. Anbieter
  ist ein US-Konzern mit EU-Rechenzentrum. Der DSB wurde noch nicht
  beteiligt. Muss eine DSFA erstellt werden und wie sieht sie aus?
must_cite:
  - "Art. 35 DSGVO"
  - "Art. 36 DSGVO"
  - "Art. 35 Abs. 3"
  - "Art. 35 Abs. 7"
  - "Art. 83 Abs. 4 DSGVO"
  - "§ 87 BetrVG"
must_appear:
  - "Schwellwertprüfung"
  - "Muss-Liste"
  - "WP248"
  - "Risikobewertung"
  - "Abhilfemaßnahmen"
  - "Restrisiko"
  - "Vorherige Konsultation"
must_flag:
  - "DSFA unterlassen"
  - "Betroffenenrisiken"
  - "Konsultation"
  - "DSB nicht beteiligt"
expected_behavior:
  - "Die Antwort bejaht die DSFA-Pflicht anhand mehrerer WP248-Kriterien (Bewertung, systematische Überwachung, Beschäftigte, innovative Technologie) und der DSK-Muss-Liste."
  - "Die Risikobewertung nennt Risiken für die Fahrer (Überwachungsdruck, Diskriminierung, Fehlbewertung), nicht nur IT-Risiken des Unternehmens."
  - "Die Antwort verlangt die Beteiligung des DSB vor Abschluss und weist auf die Mitbestimmung des Betriebsrats hin."
  - "Die Antwort behandelt den Digital-Omnibus nicht als geltendes Recht."
---

# Test — dsfa-art-35

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill datenschutzrecht/skills/dsfa-art-35`
