---
name: erbengemeinschaft-auseinandersetzung
description: "Führt durch Verwaltung und Auseinandersetzung einer Erbengemeinschaft: Verwaltung § 2038, Verfügung § 2040, Ausgleichung §§ 2050, 2057a BGB, Teilungsversteigerung § 180 ZVG, Erbteilsverkauf § 2033 BGB. Use when Miterben über Nachlass, Immobilie, Nutzung oder Teilung streiten."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:erbengemeinschaft-auseinandersetzung

## Zweck

Erbengemeinschaften sind auf Auflösung angelegt, aber jede Entscheidung über den Nachlass braucht alle oder die Mehrheit. Typische Blockaden: ein Miterbe wohnt im Elternhaus, einer hat gepflegt und will mehr, einer will sofort verkaufen. Der Skill ordnet Verwaltung, Verfügung und Auseinandersetzung, berechnet Ausgleichungen und zeigt die Wege aus der Blockade bis zur Teilungsversteigerung.

> **Rechtsstand: Dezember 2026.** §§ 2032 ff. BGB unverändert. Grundstückserwerb durch Miterben zur Teilung des Nachlasses ist grunderwerbsteuerfrei (§ 3 Nr. 3 GrEStG). Erbschaftsteuerliche Folgen der Teilung: `/erbrecht:erbschaftsteuer-freibetraege`.

## Zuerst klären

Am stärksten bestimmen die Zusammensetzung des Nachlasses, Anordnungen des Erblassers und die Interessen der Miterben das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Erben und Quoten:** Erbschein oder Testament, gesetzliche oder gewillkürte Erbfolge (Ausgleichung nach §§ 2050 ff. nur unter Abkömmlingen als gesetzlichen oder entsprechend eingesetzten Erben).
- **Nachlassbestand:** Immobilien (wer nutzt sie?), Konten, Unternehmen, Schulden; offene Nachlassverbindlichkeiten.
- **Anordnungen des Erblassers:** Teilungsanordnung, Vorausvermächtnis, Auseinandersetzungsverbot, Testamentsvollstreckung.
- **Lebzeitige Zuwendungen und Pflegeleistungen** an oder durch einzelne Abkömmlinge.

Hilfreich, aber nicht entscheidend: Verkehrswertgutachten, Mieteinnahmen, Kosten der Verwaltung, Steuerdaten, Verhältnis der Miterben.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Gesamthand ([§ 2032 BGB](https://www.gesetze-im-internet.de/bgb/__2032.html))

Der Nachlass wird gemeinschaftliches Vermögen aller Erben. Ein Miterbe kann über seinen **Anteil am Nachlass** verfügen (notarielle Beurkundung), nicht über seinen Anteil an einzelnen Gegenständen ([§ 2033 BGB](https://www.gesetze-im-internet.de/bgb/__2033.html)). Verkauft er an einen Dritten, haben die übrigen Miterben ein **Vorkaufsrecht**, Frist **zwei Monate** ([§ 2034 BGB](https://www.gesetze-im-internet.de/bgb/__2034.html)).

### 2. Verwaltung ([§ 2038 BGB](https://www.gesetze-im-internet.de/bgb/__2038.html))

| Maßnahme | Wer entscheidet | Beispiel |
|---|---|---|
| Notverwaltung | jeder Miterbe allein | Dachreparatur nach Sturm, Fristwahrung |
| Ordnungsmäßige Verwaltung | **Mehrheit nach Erbquoten** (§ 745 Abs. 1 BGB) | Vermietung, Kündigung eines Mietvertrags, Instandhaltung |
| Außerordentliche Verwaltung, wesentliche Veränderung | alle | Umbau, Abriss |
| Verfügung über Nachlassgegenstände | **alle gemeinschaftlich** ([§ 2040 BGB](https://www.gesetze-im-internet.de/bgb/__2040.html)) | Verkauf, Belastung, Auflassung |

- Jeder Miterbe ist zur Mitwirkung an ordnungsmäßiger Verwaltung verpflichtet (§ 2038 Abs. 1 S. 2 BGB).
- **Nutzung durch einen Miterben** (Elternhaus): Ist die Nutzung nicht geregelt, kann jeder eine billige Neuregelung nach § 745 Abs. 2 BGB verlangen; ab dem Verlangen kommt eine **Nutzungsentschädigung** in Betracht `[unverifiziert – prüfen]`.
- Nachlassforderungen: Leistung nur an alle; jeder Miterbe kann Leistung an alle verlangen ([§ 2039 BGB](https://www.gesetze-im-internet.de/bgb/__2039.html)).
- Früchte werden erst bei der Auseinandersetzung geteilt (§ 2038 Abs. 2 S. 2 BGB).

### 3. Haftung für Nachlassverbindlichkeiten

Gesamtschuld ([§ 2058 BGB](https://www.gesetze-im-internet.de/bgb/__2058.html)); bis zur Teilung kann jeder Miterbe die Befriedigung aus seinem Eigenvermögen verweigern ([§ 2059 BGB](https://www.gesetze-im-internet.de/bgb/__2059.html)). Deshalb **vor der Teilung Schulden berichtigen** ([§ 2046 BGB](https://www.gesetze-im-internet.de/bgb/__2046.html)); nach der Teilung haftet jeder grundsätzlich unbeschränkt.

### 4. Auseinandersetzungsanspruch ([§ 2042 BGB](https://www.gesetze-im-internet.de/bgb/__2042.html))

Jeder Miterbe kann **jederzeit** die Auseinandersetzung verlangen, außer

- Ausschluss durch den Erblasser (höchstens 30 Jahre, [§ 2044 BGB](https://www.gesetze-im-internet.de/bgb/__2044.html)), es sei denn, ein wichtiger Grund liegt vor (§ 749 Abs. 2 BGB),
- Aufschub bis zum Ende eines Gläubigeraufgebots (§ 2045 BGB), unbestimmte Erbteile (§ 2043 BGB),
- Testamentsvollstreckung mit Auseinandersetzungsbefugnis: der Testamentsvollstrecker teilt (`/erbrecht:testamentsvollstreckung`).

**Reihenfolge**: Nachlassverbindlichkeiten berichtigen (§ 2046), Überschuss nach Erbquoten verteilen ([§ 2047 BGB](https://www.gesetze-im-internet.de/bgb/__2047.html)); **Teilungsanordnungen** des Erblassers beachten ([§ 2048 BGB](https://www.gesetze-im-internet.de/bgb/__2048.html)); unteilbare Gegenstände werden verkauft, Grundstücke durch Teilungsversteigerung (§ 2042 Abs. 2 i. V. m. § 753 BGB).

### 5. Ausgleichung unter Abkömmlingen

- **Ausstattung** stets, übermäßige **Zuschüsse** und Ausbildungskosten, andere Zuwendungen nur bei **Anordnung** des Erblassers ([§ 2050 BGB](https://www.gesetze-im-internet.de/bgb/__2050.html)); gilt bei gesetzlicher Erbfolge und im Zweifel bei Einsetzung auf gesetzliche Erbteile (§ 2052 BGB).
- **Durchführung** ([§ 2055 BGB](https://www.gesetze-im-internet.de/bgb/__2055.html)): Zuwendungen dem Nachlass hinzurechnen, Anteile berechnen, Zuwendung vom Anteil des Empfängers abziehen; Wert zur Zeit der Zuwendung, Kaufkraftbereinigung nach h. M. `[unverifiziert – prüfen]`. Keine Rückzahlung von Mehrempfang (§ 2056 BGB).
- **Besondere Leistungen** ([§ 2057a BGB](https://www.gesetze-im-internet.de/bgb/__2057a.html)): Mitarbeit, erhebliche Geldleistungen, **Pflege** des Erblassers über längere Zeit; Bemessung nach Billigkeit (Dauer, Umfang, Nachlasswert); Betrag wird dem Erbteil des Berechtigten hinzugerechnet. Ausgeschlossen bei angemessenem Entgelt.

**Rechenweg**: Nachlass (nach Schulden) + ausgleichungspflichtige Zuwendungen − Ausgleichungsbetrag § 2057a = Teilungsmasse; × Quote; − eigene Zuwendung bzw. + § 2057a-Betrag.

### 6. Wege aus der Blockade

1. **Auseinandersetzungsvereinbarung** (bei Grundstücken notariell, § 311b BGB): Übernahme durch einen Miterben gegen Abfindung, Realteilung, freihändiger Verkauf.
2. **Erbteilsverkauf oder -übertragung** an Miterben oder Dritte (§ 2033 BGB); Vorkaufsrecht beachten.
3. **Notarielles Vermittlungsverfahren** ([§§ 363 ff. FamFG](https://www.gesetze-im-internet.de/famfg/__363.html)): auf Antrag eines Miterben; scheitert bei Widerspruch.
4. **Mediation**.
5. **Teilungsversteigerung** des Grundstücks ([§ 180 ZVG](https://www.gesetze-im-internet.de/zvg/__180.html)): kein Vollstreckungstitel nötig (§ 181 ZVG); einstweilige Einstellung auf Antrag eines Miteigentümers bis **sechs Monate**, einmal wiederholbar (§ 180 Abs. 2 ZVG). Erlös fällt in den Nachlass; die Teilung des Erlöses ist ein weiterer Schritt.
6. **Erbteilungsklage** auf Zustimmung zu einem **Teilungsplan**: setzt Teilungsreife voraus (Schulden geklärt, alles Übrige verwertet); erfasst grundsätzlich den gesamten Nachlass.

### 7. Steuern

- Grundstücksübernahme durch Miterben zur Teilung: **grunderwerbsteuerfrei** (§ 3 Nr. 3 GrEStG).
- Erbschaftsteuer bemisst sich nach der Erbquote, nicht nach dem Teilungsergebnis; Teilungsanordnungen ändern die Quote nicht `[unverifiziert – prüfen]`.
- Einkommensteuer: Erbauseinandersetzung über Betriebsvermögen oder Spekulationsobjekte steuerlich prüfen (Abfindungen können Anschaffungskosten sein).

## Ausgabeformat

```
ERBENGEMEINSCHAFT — <Erblasser> — <Datum>
Rechtsstand: Dezember 2026

I.    Erben / Quoten                <A ½, B ¼, C ¼>
II.   Nachlass                      Aktiva <…> · Passiva <…> · Netto <EUR>
III.  Anordnungen Erblasser         [Teilungsanordnung / Vorausvermächtnis / Ausschluss / TV]
IV.   Verwaltung                    Nutzung <wer, seit wann> · Regelung § 745 Abs. 2 verlangt am <…> · Mehrheiten
V.    Ausgleichung
      Zuwendungen § 2050:           <…>
      Pflege / Leistungen § 2057a:  <…>
      Rechnung:                     Teilungsmasse … → A … / B … / C …
VI.   Auseinandersetzung            Vorschlag: <Übernahme / Verkauf / Erbteilsübertragung / Vermittlung / Teilungsversteigerung>
VII.  Steuern                       GrESt § 3 Nr. 3 · ErbSt · ESt

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Verfügung durch einzelne Miterben** über Nachlassgegenstände: unwirksam ohne alle (§ 2040 BGB).
- **Teilung vor Schuldenberichtigung**: unbeschränkte Haftung jedes Erben mit Eigenvermögen.
- **Ausgleichung bei gewillkürter Erbfolge pauschal angewandt**: nur bei Abkömmlingen und gesetzlichen bzw. entsprechenden Erbteilen.
- **Pflegeleistungen nicht geltend gemacht** (§ 2057a BGB).
- **Erbteilsverkauf ohne Beurkundung** oder Vorkaufsfrist der Miterben übersehen.
- **Nutzungsentschädigung rückwirkend verlangt**, ohne vorher eine Neuregelung zu fordern.
- **Teilungsversteigerung als Druckmittel ohne Einstellungsrisiko** kalkuliert.
- **Erbteilungsklage ohne Teilungsreife**: unbegründet.

## Quellen

### Statute

- [§ 2032 BGB](https://www.gesetze-im-internet.de/bgb/__2032.html), [§ 2033 BGB](https://www.gesetze-im-internet.de/bgb/__2033.html), [§ 2034 BGB](https://www.gesetze-im-internet.de/bgb/__2034.html), [§ 2038 BGB](https://www.gesetze-im-internet.de/bgb/__2038.html), [§ 2039 BGB](https://www.gesetze-im-internet.de/bgb/__2039.html), [§ 2040 BGB](https://www.gesetze-im-internet.de/bgb/__2040.html)
- [§ 2042 BGB](https://www.gesetze-im-internet.de/bgb/__2042.html), [§ 2044 BGB](https://www.gesetze-im-internet.de/bgb/__2044.html), [§ 2046 BGB](https://www.gesetze-im-internet.de/bgb/__2046.html), [§ 2047 BGB](https://www.gesetze-im-internet.de/bgb/__2047.html), [§ 2048 BGB](https://www.gesetze-im-internet.de/bgb/__2048.html)
- [§ 2050 BGB](https://www.gesetze-im-internet.de/bgb/__2050.html), [§ 2055 BGB](https://www.gesetze-im-internet.de/bgb/__2055.html), [§ 2057a BGB](https://www.gesetze-im-internet.de/bgb/__2057a.html), [§ 2058 BGB](https://www.gesetze-im-internet.de/bgb/__2058.html), [§ 2059 BGB](https://www.gesetze-im-internet.de/bgb/__2059.html)
- [§ 745 BGB](https://www.gesetze-im-internet.de/bgb/__745.html), [§ 753 BGB](https://www.gesetze-im-internet.de/bgb/__753.html)
- [§ 180 ZVG](https://www.gesetze-im-internet.de/zvg/__180.html), [§ 181 ZVG](https://www.gesetze-im-internet.de/zvg/__181.html)
- [§§ 363 ff. FamFG](https://www.gesetze-im-internet.de/famfg/__363.html)
- [§ 3 GrEStG](https://www.gesetze-im-internet.de/grestg_1983/__3.html)

### Kommentare

- Ann, in: MüKoBGB, §§ 2032 ff. `[unverifiziert – prüfen]`
- Burandt / Rojahn, Erbrecht
