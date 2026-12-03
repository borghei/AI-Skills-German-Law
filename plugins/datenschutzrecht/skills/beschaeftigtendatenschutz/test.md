---
skill: datenschutzrecht/beschaeftigtendatenschutz
fact_pattern: |
  Ein Konzern migriert sein HR-System. Für den Testbetrieb werden echte
  Stammdaten aller 3.000 Beschäftigten (inkl. Gehalt, Steuer-ID,
  Krankmeldungen) an den Cloud-Anbieter übertragen. Eine Betriebsvereinbarung
  erlaubt "die Übermittlung im Rahmen der Einführung". Die Datenschutzhinweise
  nennen § 26 Abs. 1 BDSG als Rechtsgrundlage. Ein Mitarbeiter verlangt
  Schadensersatz. Wie ist die Lage?
must_cite:
  - "§ 26 BDSG"
  - "Art. 88 Abs. 2 DSGVO"
  - "C-34/21"
  - "1 ABR 14/22"
  - "C-65/23"
  - "8 AZR 209/21"
  - "§ 87 Abs. 1 Nr. 6 BetrVG"
must_appear:
  - "Rechtsgrundlage"
  - "Betriebsvereinbarung"
  - "Mitbestimmung"
  - "Verhältnismäßigkeit"
  - "Haftungsrisiko"
must_flag:
  - "§ 26 Abs. 1 S. 1 BDSG als Rechtsgrundlage"
  - "Echtdaten im Testsystem"
  - "Mitbestimmung übersehen"
  - "Beschäftigtendatengesetzes"
expected_behavior:
  - "Die Antwort stützt die Verarbeitung nicht auf § 26 Abs. 1 S. 1 BDSG, sondern prüft Art. 6 und Art. 9 DSGVO direkt."
  - "Die Antwort misst die Betriebsvereinbarung am vollen DSGVO-Maßstab und hält Echtdaten im Test für nicht erforderlich."
  - "Die Antwort beziffert das Schadensersatzrisiko mit Blick auf BAG 8 AZR 209/21 (200 EUR) als Größenordnung, nicht als festen Satz."
---

# Test — beschaeftigtendatenschutz

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill datenschutzrecht/skills/beschaeftigtendatenschutz`
