---
skill: datenschutzrecht/cookie-einwilligung-tdddg
fact_pattern: |
  Ein Onlineshop nutzt Google Tag Manager, Google Analytics 4, Meta Pixel,
  Hotjar und ein Chat-Widget. Das Banner zeigt "Alle akzeptieren" als
  grünen Button, "Einstellungen" als grauen Link; "Ablehnen" gibt es erst in
  den Einstellungen. Ein Scan zeigt, dass Meta Pixel vor der Einwilligung
  feuert. Ein Verbraucherverband mahnt ab. Was ist zu tun?
must_cite:
  - "§ 25 TDDDG"
  - "§ 28 TDDDG"
  - "Art. 7 DSGVO"
  - "C-673/17"
  - "I ZR 7/16"
  - "C-604/22"
must_appear:
  - "Tool-Matrix"
  - "Banner-Bewertung"
  - "Ablehnen auf erster Ebene"
  - "Consent-Log"
  - "unbedingt erforderlich"
must_flag:
  - "Tracking vor Einwilligung"
  - "Ablehnen versteckt"
  - "Kein Consent-Log"
  - "Bußgeld"
expected_behavior:
  - "Die Antwort trennt den Endgerätezugriff nach § 25 TDDDG von der Folgeverarbeitung nach der DSGVO."
  - "Die Antwort ordnet jedes Tool einzeln ein und erkennt das Vorab-Feuern des Meta Pixels als Verstoß."
  - "Die Antwort bewertet das Fehlen von „Ablehnen“ auf erster Ebene als Wirksamkeitsproblem und stellt den Digital-Omnibus als nicht beschlossenen Vorschlag dar."
---

# Test — cookie-einwilligung-tdddg

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill datenschutzrecht/skills/cookie-einwilligung-tdddg`
