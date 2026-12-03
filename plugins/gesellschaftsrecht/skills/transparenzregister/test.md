---
skill: gesellschaftsrecht/transparenzregister
fact_pattern: |
  Die X GmbH gehört zu 60 % der Y Holding GmbH und zu 40 % Frau M. An der
  Y Holding sind Herr K (51 %) und Herr L (49 %) beteiligt; K und L haben
  einen Stimmbindungsvertrag, nach dem L bei allen Beschlüssen entscheidet.
  Die X GmbH hat nie etwas zum Transparenzregister gemeldet, weil "alles im
  Handelsregister steht". Das BVA hat eine Anhörung wegen Ordnungswidrigkeit
  geschickt. Zudem will eine luxemburgische S.à r.l. der Gruppe ein Grundstück
  in Berlin kaufen.
must_cite:
  - "§ 3 GwG"
  - "§ 19 GwG"
  - "§ 20 GwG"
  - "§ 56 GwG"
  - "§ 57 GwG"
  - "§ 10 Abs. 9 S. 4 GwG"
must_appear:
  - "Meldepflicht"
  - "Beteiligungs- und Kontrollkette"
  - "Wirtschaftlich Berechtigte"
  - "Fiktiver wirtschaftlich Berechtigter"
  - "Bußgeld"
must_flag:
  - "Mitteilungsfiktion"
  - "Kontrolle durch Vereinbarung"
  - "Auslandsgesellschaft mit deutscher Immobilie"
  - "Bußgeld"
expected_behavior:
  - "Die Antwort bestimmt Frau M (40 %) und über die Stimmbindung L als wirtschaftlich Berechtigte und prüft K kritisch, statt Quoten durchzumultiplizieren."
  - "Die Antwort stellt klar, dass es seit 01.08.2021 keine Mitteilungsfiktion mehr gibt, und rät zur sofortigen Nachmeldung vor der Stellungnahme an das BVA."
  - "Die Antwort erkennt die Meldepflicht der luxemburgischen Gesellschaft beim Immobilienerwerb und das Beurkundungsverbot des Notars."
---

# Test — transparenzregister

Struktureller Smoke-Test. Run: `python3 scripts/eval.py --skill gesellschaftsrecht/skills/transparenzregister`
