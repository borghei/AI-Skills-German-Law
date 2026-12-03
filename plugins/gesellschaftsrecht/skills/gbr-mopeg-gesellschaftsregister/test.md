---
skill: gesellschaftsrecht/gbr-mopeg-gesellschaftsregister
fact_pattern: |
  Drei Geschwister halten seit 2005 ein Mietshaus als GbR (im Grundbuch:
  "A, B und C in Gesellschaft bürgerlichen Rechts") und 30 % an einer
  Familien-GmbH. Der Gesellschaftsvertrag von 2005 sieht die Auflösung
  beim Tod eines Gesellschafters vor. B ist im Oktober 2026 verstorben;
  A und C wollen das Haus verkaufen und den GmbH-Anteil behalten. Ein
  Käufer steht bereit.
must_cite:
  - "§ 707 BGB"
  - "§ 47 Abs. 2 GBO"
  - "§ 40 Abs. 1 S. 3 GmbHG"
  - "§ 721 BGB"
  - "§ 723 BGB"
  - "§ 728 BGB"
  - "§ 20 Abs. 1 GwG"
must_appear:
  - "Gesellschaftsregister"
  - "Voreintragungsobliegenheit"
  - "Ausscheiden"
  - "Abfindung"
  - "Transparenzregister"
must_flag:
  - "Voreintragung vergessen"
  - "Altes Recht angewendet"
  - "Transparenzregister"
  - "Nachhaftung"
expected_behavior:
  - "Die Antwort erkennt, dass das Haus erst nach Eintragung der GbR ins Gesellschaftsregister und Grundbuchberichtigung verkauft werden kann."
  - "Die Antwort beachtet, dass der Vertrag von 2005 die Auflösung beim Tod vorsieht und diese vertragliche Regelung dem dispositiven § 723 BGB vorgeht, und prüft die Folgen für Erben und GmbH-Anteil."
  - "Die Antwort nennt die Transparenzregisterpflicht der eingetragenen GbR."
---

# Test — gbr-mopeg-gesellschaftsregister

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill gesellschaftsrecht/skills/gbr-mopeg-gesellschaftsregister`
