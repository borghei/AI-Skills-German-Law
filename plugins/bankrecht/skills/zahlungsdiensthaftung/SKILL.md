---
name: zahlungsdiensthaftung
description: "Verteilt die Haftung bei nicht autorisierten Zahlungen: Autorisierung (§ 675j BGB), Erstattung (§ 675u BGB), Kundenhaftung bei grober Fahrlässigkeit (§ 675v BGB), starke Kundenauthentifizierung. Use when nach Phishing, Kartenmissbrauch oder Fremdabbuchung Geld vom Konto weg ist."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /bankrecht:zahlungsdiensthaftung

## Zweck

Bei nicht autorisierten Zahlungen (Phishing, Kartenmissbrauch, Kontomanipulation) stellt sich die Frage, wer den Schaden trägt. Das Gesetz weist das Risiko grundsätzlich dem Zahlungsdienstleister zu (§ 675u BGB) und lässt eine Kundenhaftung nur unter engen Voraussetzungen zu (§ 675v BGB).

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob der Kunde die Zahlung autorisiert hat und ob ihm grobe Fahrlässigkeit vorzuwerfen ist. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Hergang (Phishing, verlorene Karte, Drittzugriff, Social Engineering):** er entscheidet, ob eine Autorisierung nach § 675j BGB vorliegt und ob der Kunde grob fahrlässig handelte.
- **Eingesetzte Authentifizierung:** hat die Bank keine starke Kundenauthentifizierung verlangt, haftet der Kunde nach § 675v BGB grundsätzlich nicht.
- **Zeitpunkt der Anzeige:** die unverzügliche Anzeige nach § 675l BGB und die Erstattungsfrist begrenzen den Anspruch.

Hilfreich, aber nicht entscheidend: Art des Zahlungsvorgangs (Überweisung, Lastschrift, Kartenzahlung, Online-Banking), sonstiges Verhalten des Kunden (Sorgfaltspflichten).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Anwendungsbereich (§ 675c BGB)

[§ 675c BGB](https://www.gesetze-im-internet.de/bgb/__675c.html): Auf Zahlungsdienste und den Zahlungsdiensterahmenvertrag sind die §§ 663 ff. BGB sowie die besonderen §§ 675c–676c BGB anwendbar. Klärung von Zahler, Zahlungsempfänger und Zahlungsdienstleister.

### 2. Autorisierung (§ 675j BGB)

[§ 675j BGB](https://www.gesetze-im-internet.de/bgb/__675j.html): Ein Zahlungsvorgang ist nur wirksam, wenn der Zahler ihm zugestimmt hat. Fehlt die Zustimmung, liegt ein **nicht autorisierter Zahlungsvorgang** vor. Beweislast: Der Zahlungsdienstleister muss die Autorisierung und die ordnungsgemäße Aufzeichnung nachweisen (§ 675w BGB); die Aufzeichnung allein genügt nicht.

### 3. Erstattungsanspruch (§ 675u BGB)

[§ 675u BGB](https://www.gesetze-im-internet.de/bgb/__675u.html): Bei einem nicht autorisierten Zahlungsvorgang hat der Zahlungsdienstleister

- **keinen Anspruch** auf Erstattung seiner Aufwendungen und
- den Zahlungsbetrag **unverzüglich**, spätestens bis zum Ende des folgenden Geschäftstags nach Kenntnis, zu erstatten und das Konto wieder auf den Stand ohne Belastung zu bringen.

### 4. Kundenhaftung (§ 675v BGB)

[§ 675v BGB](https://www.gesetze-im-internet.de/bgb/__675v.html): Ausnahmsweise haftet der Zahler:

- **bis 50 EUR** bei Nutzung eines verlorenen, gestohlenen oder missbräuchlich verwendeten Zahlungsinstruments (Abs. 1)
- **in voller Höhe** bei betrügerischem Handeln oder bei Vorsatz bzw. grobe Fahrlässigkeit bei der Verletzung der Sorgfalts-/Anzeigepflichten (Abs. 3)
- **keine Haftung**, wenn der Zahlungsdienstleister keine **starke Kundenauthentifizierung** verlangt hat (Abs. 4), sofern der Zahler nicht betrügerisch handelte
- **keine Haftung** für Verfügungen nach der Verlustanzeige (§ 675l BGB)

### 5. Sorgfalts- und Anzeigepflichten (§ 675l BGB)

[§ 675l BGB](https://www.gesetze-im-internet.de/bgb/__675l.html): Geheimhaltung der personalisierten Sicherheitsmerkmale (PIN, TAN) und unverzügliche Anzeige bei Verlust/Missbrauch. Maßstab der groben Fahrlässigkeit: Weitergabe von TAN an Dritte trotz Warnhinweisen wiegt schwer; bloßes Phishing-Opfer ohne Sorgfaltsverstoß haftet nicht.

## Risiken / typische Fehler

- **Autorisierung ungeprüft unterstellt** — die Bank trägt die Beweislast nach § 675w BGB; die bloße Aufzeichnung der Authentifizierung beweist die Autorisierung nicht.
- **Erstattungsfrist missachtet** — der Erstattungsanspruch nach § 675u BGB ist unverzüglich zu erfüllen; verspätete Erstattung begründet Verzug.
- **Grobe Fahrlässigkeit vorschnell angenommen** — die Hürde des § 675v BGB ist hoch; Social Engineering ohne Sorgfaltsverstoß genügt nicht.
- **Starke Kundenauthentifizierung übersehen** — fehlt sie, entfällt die Kundenhaftung ganz (§ 675v Abs. 4 BGB).
- **Anzeigezeitpunkt nicht dokumentiert** — nach der Verlustanzeige (§ 675l BGB) haftet der Zahler nicht mehr; ungesicherte Aktenzeichen als `[unverifiziert – prüfen]` kennzeichnen.

## Quellen

- [§ 675c BGB](https://www.gesetze-im-internet.de/bgb/__675c.html), [§ 675j BGB](https://www.gesetze-im-internet.de/bgb/__675j.html), [§ 675l BGB](https://www.gesetze-im-internet.de/bgb/__675l.html)
- [§ 675u BGB](https://www.gesetze-im-internet.de/bgb/__675u.html), [§ 675v BGB](https://www.gesetze-im-internet.de/bgb/__675v.html), [§ 675w BGB](https://www.gesetze-im-internet.de/bgb/__675w.html)
- [Richtlinie (EU) 2015/2366 (PSD2)](https://eur-lex.europa.eu/eli/dir/2015/2366/oj)
- BGH, Urt. v. 26.01.2016 – XI ZR 91/14 (Anscheinsbeweis Online-Banking) `[unverifiziert – prüfen]`

## Ausgabeformat

```
ZAHLUNGSDIENST-HAFTUNG — <Mandat> — <Datum>

I.    Anwendungsbereich § 675c BGB        [Zahlungsdienst ✓]
II.   Autorisierung § 675j BGB            [autorisiert / nicht autorisiert]
      Beweislast § 675w BGB:              [Bank / erfüllt?]
III.  Erstattungsanspruch § 675u BGB
      Anspruch dem Grunde nach:           [✓ / 🔴]
      Frist (Ende Folge-Geschäftstag):    <…>
IV.   Kundenhaftung § 675v BGB
      Verlust/Diebstahl bis 50 EUR:       [N/A / einschlägig]
      Grobe Fahrlässigkeit / Vorsatz:     [✓ / nein]
      Starke Kundenauthentifizierung:     [vorhanden / fehlt → keine Haftung]
      Anzeige § 675l BGB:                 <Zeitpunkt>

Ergebnis Haftungsverteilung: <…>
```
