---
name: transparenzregister
description: "Ermittelt den wirtschaftlich Berechtigten nach § 3 GwG und prüft die Mitteilungen zum Transparenzregister (§§ 19, 20 GwG) samt Bußgeld nach § 56 GwG. Use when eine Gesellschaft gegründet, umstrukturiert oder verkauft wird oder das Bundesverwaltungsamt ein Bußgeldverfahren einleitet."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants:
  - claude
  - gemini
  - openai
test: ./test.md
---

# /gesellschaftsrecht:transparenzregister

## Zweck

Seit 2021 gibt es keine Mitteilungsfiktion mehr: Jede GmbH, KG und eingetragene GbR muss ihre wirtschaftlich Berechtigten aktiv melden, auch wenn alles im Handelsregister steht. Fehlende oder veraltete Meldungen werden vom Bundesverwaltungsamt mit Bußgeld belegt und öffentlich bekannt gemacht. Der Skill bestimmt den wirtschaftlich Berechtigten durch mehrstufige Strukturen, formuliert die Meldung und verteidigt gegen Bußgeldbescheide.

> **Rechtsstand: Dezember 2026.** GwG in der aktuellen Fassung; Mitteilungsfiktion seit 01.08.2021 entfallen (Transparenzregister- und Finanzinformationsgesetz), Übergangsfristen abgelaufen. Öffentliche Einsicht nur noch bei nachgewiesenem berechtigtem Interesse ([§ 23 Abs. 1 S. 1 Nr. 3 GwG](https://www.gesetze-im-internet.de/gwg_2017/__23.html)). Ab 10.07.2027 gilt die EU-Geldwäscheverordnung (VO (EU) 2024/1624) mit der Schwelle „25 % oder mehr“ statt „mehr als 25 %“; ein deutsches Anpassungsgesetz ist im Verfahren `[unverifiziert – Stand prüfen]`.

## Zuerst klären

Am stärksten bestimmt die vollständige Beteiligungs- und Kontrollkette bis zur natürlichen Person das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Beteiligungskette mit Kapital- und Stimmrechtsquoten über alle Ebenen:** bestimmt, wer mittelbar mehr als 25 % hält oder kontrolliert.
- **Vereinbarungen mit Kontrollwirkung (Stimmbindung, Treuhand, Vetorechte, Pool):** begründen Kontrolle „auf vergleichbare Weise“ trotz geringer Quote.
- **Anlass (Gründung, Anteilskauf, Umstrukturierung, Erbfall, Bußgeldanhörung) und Datum:** steuert „unverzüglich“ und den Verfahrensweg.

Hilfreich, aber nicht entscheidend: bisheriger Registerauszug, Gesellschafterliste, Wohnsitz und Staatsangehörigkeiten der Berechtigten.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Wer muss melden? ([§ 20 GwG](https://www.gesetze-im-internet.de/gwg_2017/__20.html))

- Juristische Personen des Privatrechts (GmbH, UG, AG, eingetragener Verein, Stiftung) und **eingetragene Personengesellschaften** (OHG, KG, PartG, eGbR).
- Ausländische Vereinigungen, wenn sie deutsche Immobilien erwerben oder halten (auch Share Deals nach § 1 Abs. 3, 3a GrEStG), soweit nicht bereits in einem EU-Register gemeldet (§ 20 Abs. 1 S. 2, 3).
- Trusts und treuhänderische Rechtsgestaltungen: § 21 GwG.
- Pflicht: Angaben **einholen, aufbewahren, aktuell halten und unverzüglich mitteilen** (§ 20 Abs. 1 S. 1).

### 2. Wirtschaftlich Berechtigter ([§ 3 GwG](https://www.gesetze-im-internet.de/gwg_2017/__3.html))

- Jede natürliche Person, die unmittelbar oder mittelbar **mehr als 25 %** der Kapitalanteile hält, mehr als 25 % der Stimmrechte kontrolliert oder auf vergleichbare Weise Kontrolle ausübt (§ 3 Abs. 2 S. 1).
- **Mittelbar:** über Vereinigungen, die von der natürlichen Person kontrolliert werden (beherrschender Einfluss entsprechend § 290 Abs. 2–4 HGB); Quoten werden nicht durchgerechnet, sondern die Kontrolle auf jeder Ebene geprüft.
- **Fiktiver wirtschaftlich Berechtigter:** Lässt sich nach umfassender Prüfung niemand ermitteln, gelten der gesetzliche Vertreter, geschäftsführende Gesellschafter oder Partner als wirtschaftlich Berechtigte (§ 3 Abs. 2 S. 5).
- Stiftungen und Trusts: Sonderregeln nach § 3 Abs. 3 (Vorstand, Begünstigte, Stifter).

### 3. Inhalt der Mitteilung ([§ 19 GwG](https://www.gesetze-im-internet.de/gwg_2017/__19.html))

Vor- und Nachname, Geburtsdatum, Wohnort, **Art und Umfang des wirtschaftlichen Interesses** (mit Angabe, woraus die Stellung folgt, § 20 Abs. 1 S. 5), alle Staatsangehörigkeiten. Elektronisch beim registerführenden Bundesanzeiger Verlag.

### 4. Mitwirkung der Anteilseigner (§ 20 Abs. 3–3b GwG)

- Wirtschaftlich Berechtigte und Anteilseigner müssen der Vereinigung die nötigen Angaben und Änderungen mitteilen.
- Erhält die Gesellschaft nichts, muss sie bei den bekannten Anteilseignern **nachfragen und dies dokumentieren** (Abs. 3a).

### 5. Typische Auslöser

Gründung, Anteilskauf (siehe `/gesellschaftsrecht:geschaeftsanteil-abtretung`), Kapitalerhöhung mit Quotenverschiebung, Erbfall, Stimmbindungs- oder Treuhandvertrag, Umzug oder neue Staatsangehörigkeit des Berechtigten, Eintragung einer GbR ins Gesellschaftsregister (siehe `/gesellschaftsrecht:gbr-mopeg-gesellschaftsregister`).

### 6. Unstimmigkeiten und Einsicht

- Verpflichtete (Banken, Notare, Steuerberater) melden Unstimmigkeiten an die registerführende Stelle ([§ 23a GwG](https://www.gesetze-im-internet.de/gwg_2017/__23a.html)); Folge ist oft eine Prüfung und ein Bußgeldverfahren.
- Beschränkung der Einsicht auf Antrag bei Gefährdung des Berechtigten (§ 23 Abs. 2).

### 7. Bußgeld ([§ 56 GwG](https://www.gesetze-im-internet.de/gwg_2017/__56.html)) und Bekanntmachung

- Verstoß gegen § 20 Abs. 1 (nicht einholen, nicht aufbewahren, nicht aktuell halten, nicht mitteilen) ist ordnungswidrig (§ 56 Abs. 1 Nr. 55): bis **150.000 EUR** bei Vorsatz, sonst bis **100.000 EUR**; bei schwerwiegenden, wiederholten oder systematischen Verstößen bis 1 Mio. EUR oder das Zweifache des wirtschaftlichen Vorteils (§ 56 Abs. 3).
- Zuständig: Bundesverwaltungsamt. Unanfechtbare Bußgeldentscheidungen werden **öffentlich bekannt gemacht** ([§ 57 GwG](https://www.gesetze-im-internet.de/gwg_2017/__57.html)).
- Verteidigung: Meldung sofort nachholen, Anhörung nutzen (Fahrlässigkeit, Erstverstoß, Größe), Einspruch binnen zwei Wochen ([§ 67 OWiG](https://www.gesetze-im-internet.de/owig_1968/__67.html)).

## Ausgabeformat

```
TRANSPARENZREGISTER-PRÜFUNG — <Vereinigung> — <Datum>

I.    Meldepflicht § 20 GwG         [ja – Rechtsform <…> / Auslandsgesellschaft mit Immobilie / nein]
II.   Beteiligungs- und Kontrollkette
      Ebene | Gesellschaft | Gesellschafter | Kapital % | Stimmen % | Kontrolle (§ 290 HGB)?
III.  Wirtschaftlich Berechtigte    Name | Grundlage (Kapital/Stimmen/Kontrolle) | Quote
      Fiktiver wB nötig?            [nein / ja: gesetzliche Vertreter <…>]
IV.   Mitteilungsinhalt § 19        vollständig? [✅ / ⚠️ <fehlt>]
V.    Auslöser / Fristlage          Ereignis <Datum> → Mitteilung „unverzüglich“: [erfolgt / offen]
VI.   Bußgeldrisiko § 56 GwG        [🟢 / 🟡 / 🔴] — Bekanntmachung § 57
VII.  Maßnahmen                     Meldung, Anfragen an Anteilseigner (dokumentiert), interne Routine
```

## Risiken / typische Fehler

- **Mitteilungsfiktion angenommen:** „Steht doch im Handelsregister“ → seit 01.08.2021 falsch; Bußgeld.
- **Mittelbare Kontrolle** falsch berechnet: Quoten durchmultipliziert statt Kontrolle je Ebene geprüft.
- **Kontrolle durch Vereinbarung** (Stimmbindung, Treuhand, Vetorechte) übersehen.
- **Änderung nicht gemeldet** (Wohnort, Staatsangehörigkeit, Anteilsverkauf).
- **eGbR vergessen:** Mit Eintragung ins Gesellschaftsregister entsteht die Meldepflicht.
- **Auslandsgesellschaft mit deutscher Immobilie** nicht gemeldet → der Notar muss die Beurkundung ablehnen ([§ 10 Abs. 9 S. 4 GwG](https://www.gesetze-im-internet.de/gwg_2017/__10.html)).
- **Bußgeld** und öffentliche Bekanntmachung unterschätzt; Anhörung ungenutzt verstreichen lassen.
- **AMLR-Schwelle** „25 % oder mehr“ vor dem 10.07.2027 angewandt.

## Quellen

### Statute

- [§ 3 GwG](https://www.gesetze-im-internet.de/gwg_2017/__3.html), [§ 19 GwG](https://www.gesetze-im-internet.de/gwg_2017/__19.html), [§ 20 GwG](https://www.gesetze-im-internet.de/gwg_2017/__20.html), [§ 21 GwG](https://www.gesetze-im-internet.de/gwg_2017/__21.html), [§ 23 GwG](https://www.gesetze-im-internet.de/gwg_2017/__23.html), [§ 23a GwG](https://www.gesetze-im-internet.de/gwg_2017/__23a.html), [§ 56 GwG](https://www.gesetze-im-internet.de/gwg_2017/__56.html), [§ 57 GwG](https://www.gesetze-im-internet.de/gwg_2017/__57.html)
- [§ 290 HGB](https://www.gesetze-im-internet.de/hgb/__290.html), [§ 67 OWiG](https://www.gesetze-im-internet.de/owig_1968/__67.html)
- Verordnung (EU) 2024/1624 (AMLR), anwendbar ab 10.07.2027, [EUR-Lex](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32024R1624)

### Behörden

- Transparenzregister (registerführende Stelle: Bundesanzeiger Verlag), https://www.transparenzregister.de/
- Bundesverwaltungsamt, Bußgeldstelle und veröffentlichte Bußgeldentscheidungen, https://www.bva.bund.de/
