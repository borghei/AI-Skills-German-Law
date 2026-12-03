---
name: ehevertrag-scheidungsfolgen
description: "Gestaltet und prüft Eheverträge und Scheidungsfolgenvereinbarungen: Form §§ 1410, 1585c BGB, § 7 VersAusglG, Kernbereichslehre mit Inhalts- und Ausübungskontrolle §§ 138, 242 BGB. Use when ein Ehevertrag entworfen, auf Wirksamkeit geprüft oder eine Scheidungsfolgenregelung beurkundet werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:ehevertrag-scheidungsfolgen

## Zweck

Eheverträge scheitern selten an der Form und oft an der Kontrolle: Ein Vertrag, der bei Abschluss fair wirkte, kann sittenwidrig sein oder später nach § 242 BGB angepasst werden, wenn ein Kind kommt und ein Ehegatte die Erwerbstätigkeit aufgibt. Der Skill prüft Form, Kernbereich, Gesamtwürdigung und Ausübungskontrolle und gibt Gestaltungsbausteine, die einer späteren Kontrolle standhalten.

> **Rechtsstand: Dezember 2026.** Maßstab bleibt die Kernbereichslehre seit BGH, Urt. v. 11.02.2004 – [XII ZR 265/02](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=11.02.2004&Aktenzeichen=XII%20ZR%20265/02). Keine Gesetzesänderung zu §§ 1408 ff., 1585c BGB anhängig. Grundstücksübertragungen zwischen geschiedenen Ehegatten im Rahmen der Vermögensauseinandersetzung sind grunderwerbsteuerfrei (§ 3 Nr. 5 GrEStG).

## Zuerst klären

Am stärksten bestimmen die Lebensplanung bei Vertragsschluss und die Verhandlungslage das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zeitpunkt:** vor der Ehe, während intakter Ehe oder im Scheidungsverfahren; davon hängen Form und Kontrolldichte ab.
- **Kinderwunsch und Rollenverteilung:** ein Verzicht auf Betreuungsunterhalt oder Versorgungsausgleich ist nur haltbar, wenn kein ehebedingter Nachteil entsteht oder er kompensiert wird.
- **Einkommen, Vermögen, Unternehmen beider Seiten:** Anlass für Gütertrennung oder modifizierte Zugewinngemeinschaft.
- **Verhandlungslage:** Schwangerschaft, Aufenthaltsstatus, wirtschaftliche Abhängigkeit, Zeitdruck vor der Hochzeit (subjektive Unterlegenheit).

Hilfreich, aber nicht entscheidend: Entwurfsverlauf und Zeitpunkt der Übersendung, Sprachkenntnisse, bestehende Verträge, Auslandsbezug (EuGüVO).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Form

| Regelung | Form | Norm |
|---|---|---|
| Güterrecht (Ehevertrag) | Niederschrift eines Notars bei gleichzeitiger Anwesenheit beider Teile | [§ 1410 BGB](https://www.gesetze-im-internet.de/bgb/__1410.html) |
| Nachehelicher Unterhalt vor Rechtskraft der Scheidung | notarielle Beurkundung oder Protokoll im Eheverfahren | [§ 1585c BGB](https://www.gesetze-im-internet.de/bgb/__1585c.html), § 127a BGB |
| Versorgungsausgleich vor Rechtskraft der Entscheidung | notarielle Beurkundung, gerichtliches Protokoll, im Ehevertrag § 1410 | [§ 7 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__7.html) |
| Zugewinn während des Scheidungsverfahrens | notarielle Beurkundung oder Protokoll | § 1378 Abs. 3 S. 2 BGB |
| Grundstücke | notarielle Beurkundung | § 311b BGB |

Kindesunterhalt kann für die Zukunft **nicht** erlassen werden ([§ 1614 BGB](https://www.gesetze-im-internet.de/bgb/__1614.html)); Freistellungsvereinbarungen zwischen den Eltern wirken nur im Innenverhältnis. Auch auf Trennungsunterhalt kann für die Zukunft nicht verzichtet werden (§§ 1361 Abs. 4, 1360a Abs. 3, 1614 BGB).

### 2. Kernbereichslehre

Die Vertragsfreiheit ([§ 1408 BGB](https://www.gesetze-im-internet.de/bgb/__1408.html)) endet, wo der Vertrag den **Kernbereich** der Scheidungsfolgen ohne Rechtfertigung abbedingt. Je näher am Kernbereich, desto strenger die Kontrolle (BGH, Urt. v. 11.02.2004 – XII ZR 265/02, BGHZ 158, 81 = NJW 2004, 930, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=11.02.2004&Aktenzeichen=XII%20ZR%20265/02)):

| Rang | Scheidungsfolge |
|---|---|
| 1 | Betreuungsunterhalt (§ 1570 BGB) |
| 2 | Unterhalt wegen Alters oder Krankheit (§§ 1571, 1572 BGB), **Versorgungsausgleich** |
| 3 | Unterhalt wegen Erwerbslosigkeit (§ 1573 Abs. 1 BGB) |
| 4 | Krankenvorsorge- und Altersvorsorgeunterhalt |
| 5 | Aufstockungs- und Ausbildungsunterhalt (§§ 1573 Abs. 2, 1575 BGB) |
| 6 | **Zugewinnausgleich** (am weitesten disponibel) |

### 3. Wirksamkeitskontrolle ([§ 138 BGB](https://www.gesetze-im-internet.de/bgb/__138.html))

Bezogen auf den **Zeitpunkt des Vertragsschlusses**:

- **Objektiv**: offenkundig einseitige Lastenverteilung, die durch die individuelle Gestaltung der Lebensverhältnisse nicht gerechtfertigt ist, insbesondere Verzicht auf Kernbereichsfolgen ohne Kompensation bei geplanter Familienphase.
- **Subjektiv**: Ausnutzen einer **unterlegenen Verhandlungsposition** (Schwangerschaft allein genügt nicht, ist aber gewichtiges Indiz; Aufenthaltsabhängigkeit; Vorlage kurz vor der Hochzeit).
- **Gesamtwürdigung**: Auch Einzelregelungen, die je für sich hinnehmbar wären, können zusammen die Sittenwidrigkeit des ganzen Vertrags begründen. Eine salvatorische Klausel rettet einen insgesamt sittenwidrigen Vertrag nicht.
- Rechtsfolge: Nichtigkeit (einzelner Klauseln oder des Ganzen); an ihre Stelle tritt die gesetzliche Regelung.

### 4. Ausübungskontrolle ([§ 242 BGB](https://www.gesetze-im-internet.de/bgb/__242.html))

Bezogen auf den **Zeitpunkt des Scheiterns**: Weicht die tatsächliche Lebensgestaltung von der bei Vertragsschluss zugrunde gelegten Planung ab (z. B. Kind entgegen der Planung, Erwerbsaufgabe), darf sich der begünstigte Ehegatte nicht auf den Ausschluss berufen, soweit er dem anderen einen **ehebedingten Nachteil** aufbürdet. Rechtsfolge ist keine Nichtigkeit, sondern **Anpassung**: regelmäßig Ausgleich der ehebedingten Nachteile, nicht volle gesetzliche Teilhabe. Für den Versorgungsausgleich ausdrücklich: [§ 8 Abs. 1 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__8.html).

### 5. Gestaltungsbausteine

- **Modifizierte Zugewinngemeinschaft**: Zugewinnausgleich nur bei Scheidung ausschließen oder Betriebsvermögen herausnehmen; Erbrecht nach § 1371 Abs. 1 BGB und erbschaftsteuerlicher Vorteil (§ 5 ErbStG) bleiben erhalten. Gegenüber reiner **Gütertrennung** (§ 1414 BGB) meist vorzugswürdig.
- **Unterhalt**: Höchstbeträge, Befristungen, Bedarfskorrekturen statt Totalverzicht; Betreuungsunterhalt ausdrücklich unberührt lassen oder Kompensation für Kinderphasen vorsehen.
- **Versorgungsausgleich**: Ausschluss nur mit Ausgleich (Lebensversicherung, Immobilie, Beitragszahlung zur Rentenversicherung) oder auflösend bedingt für den Fall von Kindern.
- **Rücktrittsrechte und Anpassungsklauseln** für Kinder, Erwerbsunterbrechung, Krankheit.
- **Präambel** mit Lebensplanung und Motiven: Grundlage der Ausübungskontrolle.
- **Verfahren**: Entwurf rechtzeitig vor dem Beurkundungstermin übersenden, getrennte anwaltliche Beratung dokumentieren.

### 6. Scheidungsfolgenvereinbarung

Gesamtregelung im Trennungsjahr oder Scheidungsverfahren: Zugewinn, Ehegatten- und Kindesunterhalt (nur im Rahmen des § 1614 BGB), Versorgungsausgleich (§§ 6–8 VersAusglG), Ehewohnung und Haushalt, Immobilien, Steuern (Zusammenveranlagung, begrenztes Realsplitting), Kosten. Beurkundung oder **Protokollierung im Verbund** nach § 127a BGB (Anwaltszwang beider Seiten, § 114 FamFG). Eine Einigung über Folgesachen ermöglicht die einvernehmliche Scheidung nach § 1566 Abs. 1 BGB.

## Ausgabeformat

```
EHEVERTRAG / SCHEIDUNGSFOLGENVEREINBARUNG — <Mandat> — <Datum>
Rechtsstand: Dezember 2026

I.    Vertragsart / Zeitpunkt       [vorehelich / während der Ehe / Scheidungsfolgen]
II.   Form                          [§ 1410 / § 1585c / § 7 VersAusglG / § 127a — ✓ / 🔴]
III.  Regelungen nach Kernbereich
      Rang | Regelung | Abweichung vom Gesetz | Kompensation | Bewertung
IV.   Wirksamkeitskontrolle § 138 (Vertragsschluss)
      Objektive Einseitigkeit:      <…>
      Subjektive Unterlegenheit:    <…>
      Gesamtwürdigung:              [wirksam / teilnichtig / nichtig]
V.    Ausübungskontrolle § 242 (Scheitern)
      Abweichung von Lebensplanung: <…>
      Ehebedingte Nachteile:        <EUR / Versorgungslücke>
      Anpassung:                    <…>
VI.   Gestaltungsvorschlag / Klauseln  <…>
VII.  Steuern / Kosten              <GrESt § 3 Nr. 5 GrEStG, Notarkosten, Verfahrenswert>

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Totalverzicht auf Betreuungsunterhalt** bei Kinderwunsch: Kernbereich Rang 1, regelmäßig nicht haltbar.
- **Ausschluss des Versorgungsausgleichs ohne Kompensation** bei Rollenverteilung mit Erwerbsverzicht.
- **Gesamtwürdigung übersehen**: mehrere einseitige Klauseln machen den ganzen Vertrag nichtig; salvatorische Klausel hilft nicht.
- **Ausübungskontrolle nicht eingeplant**: ohne Anpassungsklausel entscheidet später das Gericht.
- **Formfehler**: Unterhaltsverzicht vor Rechtskraft ohne Beurkundung; Ehevertrag ohne gleichzeitige Anwesenheit.
- **Verzicht auf künftigen Kindesunterhalt oder Trennungsunterhalt** vereinbart: unwirksam (§ 1614 BGB).
- **Reine Gütertrennung gewählt**, obwohl modifizierte Zugewinngemeinschaft genügt hätte: erbrechtlicher und erbschaftsteuerlicher Nachteil.
- **Entwurf am Hochzeitsvorabend vorgelegt**: starkes Indiz für Unterlegenheit.

## Quellen

### Statute

- [§ 1408 BGB](https://www.gesetze-im-internet.de/bgb/__1408.html), [§ 1410 BGB](https://www.gesetze-im-internet.de/bgb/__1410.html), [§ 1414 BGB](https://www.gesetze-im-internet.de/bgb/__1414.html) (Ehevertrag, Form, Gütertrennung)
- [§ 1585c BGB](https://www.gesetze-im-internet.de/bgb/__1585c.html) (Unterhaltsvereinbarungen), [§ 1614 BGB](https://www.gesetze-im-internet.de/bgb/__1614.html) (kein Verzicht für die Zukunft)
- [§ 138 BGB](https://www.gesetze-im-internet.de/bgb/__138.html), [§ 242 BGB](https://www.gesetze-im-internet.de/bgb/__242.html), [§ 127a BGB](https://www.gesetze-im-internet.de/bgb/__127a.html)
- [§ 1378 BGB](https://www.gesetze-im-internet.de/bgb/__1378.html) (Vereinbarung über Zugewinn im Scheidungsverfahren)
- [§§ 6–8 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__6.html)
- [§ 3 GrEStG](https://www.gesetze-im-internet.de/grestg_1983/__3.html) (Nr. 5: Erwerb durch früheren Ehegatten)

### Rechtsprechung

- BGH, Urt. v. 11.02.2004 – XII ZR 265/02, BGHZ 158, 81 = NJW 2004, 930 (Kernbereichslehre, Inhalts- und Ausübungskontrolle), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=11.02.2004&Aktenzeichen=XII%20ZR%20265/02)
- Spätere Konkretisierungen (Gesamtwürdigung, subjektive Unterlegenheit) in der Rechtsprechung des XII. Zivilsenats `[unverifiziert – prüfen]` (Suchbegriff juris: „Ehevertrag Gesamtwürdigung subjektive Imparität")

### Kommentare

- Bergschneider, Verträge in Familiensachen
- Langenfeld / Milzer, Handbuch der Eheverträge und Scheidungsvereinbarungen
