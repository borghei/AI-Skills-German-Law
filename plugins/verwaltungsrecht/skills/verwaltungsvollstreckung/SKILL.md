---
name: verwaltungsvollstreckung
description: "Prüft die Vollstreckung von Verwaltungsakten nach dem VwVG: Voraussetzungen (§ 6 VwVG), Ersatzvornahme, Zwangsgeld, unmittelbarer Zwang (§§ 10–12 VwVG), Androhung (§ 13 VwVG). Use when eine Behörde mit Zwangsgeld oder Ersatzvornahme droht oder eine Anordnung zwangsweise durchsetzen will."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /verwaltungsrecht:verwaltungsvollstreckung

## Zweck

Befolgt ein Adressat eine durch Verwaltungsakt auferlegte Handlungs-, Duldungs- oder Unterlassungspflicht nicht, kann die Behörde sie mit Zwangsmitteln durchsetzen. Das Verwaltungsvollstreckungsgesetz (VwVG) regelt für den Bund das **gestreckte Verfahren**: Grundverwaltungsakt – Androhung – Festsetzung – Anwendung. (Landesvollstreckungsrecht weicht ab; das jeweilige Landes-VwVG ist zu prüfen.)

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob der Grundverwaltungsakt vollziehbar ist und das Zwangsmittel ordnungsgemäß angedroht wurde. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Vollziehbarkeit (bestandskräftig oder sofort vollziehbar, § 6 Abs. 1 VwVG):** ohne sie ist jede Vollstreckungsmaßnahme rechtswidrig.
- **Bisherige Verfahrensschritte (Androhung, Festsetzung):** fehlt die Androhung nach § 13 VwVG, ist das Zwangsmittel angreifbar.
- **Art der Pflicht (vertretbar oder unvertretbar):** sie bestimmt, ob Ersatzvornahme oder Zwangsgeld das richtige Mittel ist.

Hilfreich, aber nicht entscheidend: Grundverwaltungsakt (Handlung, Duldung, Unterlassung), Verhältnis der Belastung zum verfolgten Zweck.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Allgemeine Voraussetzungen ([§ 6 VwVG](https://www.gesetze-im-internet.de/vwvg/__6.html))

- Grundverwaltungsakt, gerichtet auf eine **Handlung, Duldung oder Unterlassung**
- **Vollziehbarkeit**: bestandskräftig oder sofort vollziehbar / aufschiebende Wirkung entfallen (§ 6 Abs. 1 VwVG)
- **Sofortiger Vollzug** ohne vorausgehenden VA nur ausnahmsweise (§ 6 Abs. 2 VwVG) bei gegenwärtiger Gefahr im Rahmen der Befugnisse

### 2. Zwangsmittel ([§ 6 VwVG](https://www.gesetze-im-internet.de/vwvg/__6.html), Katalog)

#### Ersatzvornahme ([§ 10 VwVG](https://www.gesetze-im-internet.de/vwvg/__10.html))

Bei **vertretbarer Handlung** (durch einen Dritten vornehmbar) lässt die Behörde die Handlung auf Kosten des Pflichtigen ausführen.

#### Zwangsgeld ([§ 11 VwVG](https://www.gesetze-im-internet.de/vwvg/__11.html))

Bei **unvertretbarer Handlung** sowie bei Duldungs- und Unterlassungspflichten; Höhe bis 25.000 Euro. Ist das Zwangsgeld uneinbringlich, kann Ersatzzwangshaft angeordnet werden (§ 16 VwVG).

#### Unmittelbarer Zwang ([§ 12 VwVG](https://www.gesetze-im-internet.de/vwvg/__12.html))

Einwirkung auf Personen oder Sachen durch körperliche Gewalt; nur **subsidiär**, wenn Ersatzvornahme oder Zwangsgeld nicht zum Ziel führen oder untunlich sind.

### 3. Verhältnismäßigkeit ([§ 9 VwVG](https://www.gesetze-im-internet.de/vwvg/__9.html))

Das Zwangsmittel muss in angemessenem Verhältnis zum Zweck stehen; das mildeste geeignete Mittel ist zu wählen.

### 4. Androhung ([§ 13 VwVG](https://www.gesetze-im-internet.de/vwvg/__13.html))

- Zwangsmittel ist **schriftlich anzudrohen**
- Angemessene **Frist** zur Erfüllung
- **Bestimmtes** Zwangsmittel; bei Ersatzvornahme vorläufige Kostenangabe
- Androhung kann mit dem Grundverwaltungsakt verbunden werden

### 5. Festsetzung und Anwendung ([§ 14 VwVG](https://www.gesetze-im-internet.de/vwvg/__14.html))

- Wird die Pflicht nicht fristgerecht erfüllt, wird das Zwangsmittel **festgesetzt**
- Anschließend **Anwendung** (Vollzug)
- Jeder Schritt ist ein selbstständiger, anfechtbarer Verwaltungsakt

### 6. Rechtsschutz des Betroffenen

- Anfechtung der Androhung, Festsetzung und Anwendung (jeweils VA)
- Eilrechtsschutz nach § 80 Abs. 5 VwGO, soweit aufschiebende Wirkung fehlt
- Einwendungen gegen den Grundverwaltungsakt sind grundsätzlich präkludiert, wenn dieser bestandskräftig ist

## Quellen

### Statute

- [§ 6 VwVG](https://www.gesetze-im-internet.de/vwvg/__6.html) (Zulässigkeit des Verwaltungszwangs, Zwangsmittel)
- [§ 9 VwVG](https://www.gesetze-im-internet.de/vwvg/__9.html) (Zwangsmittel, Verhältnismäßigkeit)
- [§ 10 VwVG](https://www.gesetze-im-internet.de/vwvg/__10.html) (Ersatzvornahme)
- [§ 11 VwVG](https://www.gesetze-im-internet.de/vwvg/__11.html) (Zwangsgeld)
- [§ 12 VwVG](https://www.gesetze-im-internet.de/vwvg/__12.html) (unmittelbarer Zwang)
- [§ 13 VwVG](https://www.gesetze-im-internet.de/vwvg/__13.html) (Androhung der Zwangsmittel)
- [§ 14 VwVG](https://www.gesetze-im-internet.de/vwvg/__14.html) (Festsetzung der Zwangsmittel)

### Kommentare

- Engelhardt / App / Schlatmann, VwVG/VwZG, 12. Aufl.
- Sadler / Tillmanns, VwVG/VwZG, 10. Aufl.
- Maurer / Waldhoff, Allgemeines Verwaltungsrecht, 20. Aufl.

### Rechtsprechung

- BVerwG, Urt. v. 13.12.2012 – 3 C 26.11 (Zwangsgeldfestsetzung) `[unverifiziert – prüfen]`
- BVerwG, Urt. v. 21.06.2017 – 6 C 4.16 (unmittelbarer Zwang, Subsidiarität) `[unverifiziert – prüfen]`

## Ausgabeformat

```
VERWALTUNGSVOLLSTRECKUNG (VwVG) — <Mandat> — <Datum>

I.    Grundverwaltungsakt
      Pflicht:                        [Handlung / Duldung / Unterlassung]
      Vertretbar / unvertretbar:      <…>
      Vollziehbarkeit § 6 VwVG:       [bestandskräftig / sofort vollziehbar]

II.   Zwangsmittelwahl
      Ersatzvornahme § 10 VwVG:       [+ / –]
      Zwangsgeld § 11 VwVG:           [+ / –]
      Unmittelbarer Zwang § 12 VwVG:  [+ / – subsidiär]
      Verhältnismäßigkeit § 9 VwVG:   <…>

III.  Verfahrenskette
      Androhung § 13 VwVG:            [erfolgt / fehlt]  Frist: <…>
      Festsetzung § 14 VwVG:          [erfolgt / fehlt]
      Anwendung:                      <…>

IV.   Rechtsschutz
      Anfechtbarer Akt:               <Androhung / Festsetzung / Anwendung>
      Eilrechtsschutz § 80 Abs. 5 VwGO: [erforderlich / nicht]

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Androhung fehlt oder ist unbestimmt** — ohne wirksame Androhung nach § 13 VwVG ist die Festsetzung rechtswidrig.
- **Falsches Zwangsmittel gewählt** — Ersatzvornahme setzt eine vertretbare Handlung voraus; bei unvertretbarer Pflicht ist das Zwangsgeld richtig.
- **Unmittelbarer Zwang ohne Subsidiarität** — § 12 VwVG greift erst, wenn mildere Zwangsmittel nicht zum Ziel führen.
- **Vollziehbarkeit des Grundverwaltungsakts übersehen** — fehlt sie (aufschiebende Wirkung), ist die gesamte Vollstreckung unzulässig.
