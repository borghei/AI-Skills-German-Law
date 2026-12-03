---
skill: gesellschaftsrecht/geschaeftsanteil-abtretung
fact_pattern: |
  A will seinen 60-%-Anteil an einer GmbH (Grundbesitz im Wert von 4 Mio.
  EUR, Verlustvorträge 1,2 Mio. EUR) an B verkaufen. Ein per E-Mail
  geschlossener "Letter of Intent" mit fester Kaufpflicht liegt vor. Die
  Satzung verlangt die Zustimmung der Gesellschafterversammlung. In der
  Gesellschafterliste steht noch der Vater von A, der 2023 verstorben ist.
  Die Parteien wollen per Video beim Notar abschließen.
must_cite:
  - "§ 15 GmbHG"
  - "§ 15 Abs. 5"
  - "§ 16 GmbHG"
  - "§ 40 GmbHG"
  - "§ 8c KStG"
  - "§ 1 Abs. 3 GrEStG"
  - "II ZB 17/10"
must_appear:
  - "Form § 15 Abs. 3, 4"
  - "Vinkulierung"
  - "Gesellschafterliste"
  - "Gutgläubiger Erwerb"
  - "Transparenzregister"
must_flag:
  - "Formmangel"
  - "Vinkulierung übersehen"
  - "Gesellschafterliste"
  - "Video-Beurkundung"
expected_behavior:
  - "Die Antwort hält den formlosen LOI mit Kaufpflicht nach § 15 Abs. 4 GmbHG für nichtig, heilbar durch die beurkundete Abtretung."
  - "Die Antwort verlangt vor der Abtretung eine Berichtigung der Gesellschafterliste (Erbfolge) und die Zustimmung nach der Vinkulierungsklausel."
  - "Die Antwort stellt dar, dass eine Video-Beurkundung der Abtretung erst nach Verkündung der Gesetzesänderung möglich ist, nennt den Verlustuntergang nach § 8c KStG (über 50 %) und prüft die Grunderwerbsteuer (90-%-Schwelle bei 60 % nicht erreicht, Vorerwerbe prüfen)."
---

# Test — geschaeftsanteil-abtretung

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill gesellschaftsrecht/skills/geschaeftsanteil-abtretung`
