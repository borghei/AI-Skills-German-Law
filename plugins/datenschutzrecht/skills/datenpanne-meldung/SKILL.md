---
name: datenpanne-meldung
description: "Führt durch die Meldung einer Datenpanne nach Art. 33 und 34 DSGVO: Vorliegen, Risikobewertung, 72-Stunden-Meldung, Benachrichtigung bei hohem Risiko, Dokumentation Art. 33 Abs. 5. Use when ein Sicherheitsvorfall mit personenbezogenen Daten bekannt wird und Fristen und Meldetexte gebraucht werden."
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

# /datenschutzrecht:datenpanne-meldung

## Zweck

Nach Kenntnis einer Datenpanne läuft eine kurze, harte Meldekette: Vorliegen prüfen → Risiko bewerten → binnen **72 Stunden** an die Aufsichtsbehörde melden (sofern ein Risiko besteht) → bei hohem Risiko zusätzlich die Betroffenen benachrichtigen → alles lückenlos dokumentieren. Dieser Skill führt den Verantwortlichen entlang dieser Kette, hält die Fristen nach und entwirft Melde- und Benachrichtigungstexte, ohne die Meldepflicht über- oder unterzubewerten.

> **Rechtsstand: Dezember 2026.** Art. 33, 34 DSGVO unverändert. Der Digital-Omnibus-Vorschlag der Kommission (19.11.2025) sieht u. a. eine Meldepflicht nur bei hohem Risiko und eine längere Frist vor; er ist **nicht beschlossen** (Ratsmandat 21.10.2026, Parlament offen) und gilt nicht. Parallele Meldepflichten nach dem BSIG (NIS2-Umsetzung) und DORA bleiben daneben bestehen.

## Zuerst klären

Am stärksten bestimmen der Zeitpunkt der Kenntnis und die Art der betroffenen Daten das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zeitpunkt der Kenntniserlangung (Datum, Uhrzeit, durch wen):** startet die 72-Stunden-Frist; wer zu lange nachfragt, verliert Zeit, also im Zweifel ab dem frühesten belegbaren Zeitpunkt rechnen.
- **Datenkategorien und Zahl der Betroffenen:** tragen die Risikobewertung und damit die Frage, ob auch Betroffene zu benachrichtigen sind.
- **Verschlüsselung und Eindämmung:** können das Risiko senken und die Benachrichtigung nach Art. 34 Abs. 3 entbehrlich machen.

Hilfreich, aber nicht entscheidend: beteiligter Auftragsverarbeiter, Forensikbericht, Branche (KRITIS, Finanzsektor) wegen paralleler Meldepflichten.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Vorliegen einer Datenpanne ([Art. 4 Nr. 12 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

Eine Verletzung des Schutzes personenbezogener Daten liegt vor bei **Vernichtung, Verlust, Veränderung** oder **unbefugter Offenlegung von bzw. unbefugtem Zugang** zu personenbezogenen Daten – ob unbeabsichtigt oder unrechtmäßig. Abzugrenzen von bloßen Beinahe-Vorfällen ohne Personenbezug. Auch ein Verlust der Verfügbarkeit (z. B. Ransomware-Verschlüsselung) ist erfasst.

### 2. Risikobewertung (kein / normales / hohes Risiko)

Maßstab ist das Risiko für die **Rechte und Freiheiten** der betroffenen Personen, abgeleitet aus Art und Sensibilität der Daten, Zahl der Betroffenen, Identifizierbarkeit und möglichen Folgen (Identitätsdiebstahl, Finanzschaden, Diskriminierung).

- **Kein Risiko** → keine Meldepflicht nach Art. 33 Abs. 1, aber Dokumentation (Schritt 5).
- **Normales Risiko** → Meldung an die Aufsichtsbehörde (Schritt 3), keine Benachrichtigung der Betroffenen.
- **Hohes Risiko** → Meldung **und** Benachrichtigung der Betroffenen (Schritt 4).

Zahlungs- oder Gesundheitsdaten und eine vierstellige Zahl Betroffener sprechen regelmäßig für ein **hohes Risiko**.

### 3. 72-Stunden-Meldung an die Aufsichtsbehörde ([Art. 33 Abs. 1 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

Die Meldung erfolgt **unverzüglich und möglichst binnen 72 Stunden** nach Kenntniserlangung – außer die Verletzung führt voraussichtlich **nicht** zu einem Risiko. Wird die Frist überschritten, ist die Verzögerung zu begründen.

Pflichtinhalt nach [Art. 33 Abs. 3 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679):

a) Art der Verletzung, soweit möglich mit Kategorien und ungefährer Zahl der betroffenen Personen sowie betroffenen Datensätze
b) Name und Kontaktdaten des Datenschutzbeauftragten oder einer sonstigen Anlaufstelle
c) wahrscheinliche Folgen der Verletzung
d) ergriffene oder vorgeschlagene Maßnahmen zur Behebung und Abmilderung

Liegen nicht alle Angaben vor, ist nach [Art. 33 Abs. 4 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) eine **phasenweise** (schrittweise nachzureichende) Meldung zulässig – die Frist darf nicht abgewartet werden, bis alle Details geklärt sind.

### 4. Benachrichtigung der Betroffenen ([Art. 34 Abs. 1 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

Bei **voraussichtlich hohem Risiko** sind die betroffenen Personen unverzüglich in klarer und einfacher Sprache zu benachrichtigen; inhaltlich mind. die Angaben aus Art. 33 Abs. 3 lit. b–d.

Ausnahmen nach Art. 34 Abs. 3 DSGVO – keine Benachrichtigung erforderlich, wenn:

- die Daten durch geeignete technische Maßnahmen (insb. **Verschlüsselung**) für Unbefugte unzugänglich sind,
- nachträgliche Maßnahmen das hohe Risiko aller Wahrscheinlichkeit nach abgewendet haben, oder
- die Benachrichtigung unverhältnismäßigen Aufwand erfordert (dann öffentliche Bekanntmachung).

### 5. Dokumentation ([Art. 33 Abs. 5 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

**Alle** Datenpannen sind zu dokumentieren – auch die nicht meldepflichtigen. Festzuhalten sind die mit der Verletzung zusammenhängenden Fakten, ihre Auswirkungen und die ergriffenen Abhilfemaßnahmen. Diese Dokumentationspflicht dient der Nachprüfbarkeit durch die Aufsichtsbehörde (Rechenschaftspflicht).

### 6. Sofortmaßnahmen / Eindämmung

Parallel zur Meldung: betroffene Systeme isolieren, Zugangsdaten zurücksetzen, Sicherheitslücke schließen, Forensik sichern. Diese Maßnahmen fließen als „ergriffene Maßnahmen“ in Art. 33 Abs. 3 lit. d und ggf. in die Ausnahme nach Art. 34 Abs. 3 ein.

### 7. Fristencheck

- **Fristbeginn**: Zeitpunkt der **Kenntniserlangung** des Verantwortlichen – nicht der bloße Vorfallszeitpunkt.
- Meldet ein **Auftragsverarbeiter**, beginnt die 72-Stunden-Frist des Verantwortlichen mit dessen Unterrichtung (Art. 33 Abs. 2).
- Der Auftragsverarbeiter muss dem Verantwortlichen **unverzüglich** melden (Art. 33 Abs. 2 DSGVO); AVV-Fristen dazu prüfen.
- Die 72 Stunden laufen **kalendarisch** (inkl. Wochenende/Feiertag) – eine am Freitagabend bekannt gewordene Panne ist regelmäßig bis Montagabend zu melden.

### 8. Verwendungsverbot und parallele Meldungen

- Eine Meldung nach Art. 33 oder Benachrichtigung nach Art. 34 darf in einem Bußgeldverfahren gegen den Meldepflichtigen nur mit dessen Zustimmung verwendet werden ([§ 43 Abs. 4 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__43.html)). Das schützt die Meldung selbst, nicht die übrigen Erkenntnisse der Behörde.
- Daneben prüfen: Meldepflichten nach BSIG (besonders wichtige und wichtige Einrichtungen), DORA (Finanzunternehmen), TKG, Strafanzeige bei Angriff.

## Ausgabeformat

```
DATENPANNE – Meldeentwurf — <Verantwortlicher> — <Datum>

0.  Sachverhalt              <Hergang, Datenkategorien, Zahl Betroffener>
1.  Vorliegen Art. 4 Nr. 12  [✅ Datenpanne / ❌ kein Personenbezug]
2.  Risikobewertung          [kein / normales / hohes Risiko]  Begründung: <…>

3.  Meldung Aufsichtsbehörde (Art. 33)
    Kenntniserlangung:       <Datum, Uhrzeit>
    Fristende (+72 Std.):    <Datum, Uhrzeit>
    a) Art der Verletzung    <…>
    b) Kontaktstelle / DSB   <…>
    c) wahrscheinliche Folgen<…>
    d) ergriffene Maßnahmen  <…>
    Phasenweise (Abs. 4)?    [ja / nein]

4.  Benachrichtigung Betroffene (Art. 34)
    Erforderlich?            [ja – hohes Risiko / nein]
    Ausnahme Abs. 3?         [Verschlüsselung / Risiko abgewendet / Aufwand]
    Entwurf:                 <…>

5.  Dokumentation (Art. 33 Abs. 5)  Ablage: <…>

Empfehlung: <…>
```

Entscheidungsbaum:

```
Datenpanne (Art. 4 Nr. 12)?
  └─ nein → keine Meldung, ggf. interne Notiz
  └─ ja → Risiko für Rechte/Freiheiten?
        ├─ kein Risiko    → keine Meldung, NUR Dokumentation (Art. 33 Abs. 5)
        ├─ normales Risiko→ Meldung Aufsichtsbehörde (Art. 33) + Dokumentation
        └─ hohes Risiko   → Meldung (Art. 33) + Benachrichtigung (Art. 34) + Dokumentation
                              └─ Ausnahme Art. 34 Abs. 3? → Benachrichtigung entbehrlich
```

## Risiken / typische Fehler

- **72-Stunden-Frist** verpasst, weil auf vollständige Aufklärung gewartet wird → stattdessen phasenweise melden (Art. 33 Abs. 4).
- **hohes Risiko** verkannt → unterbliebene Benachrichtigung der Betroffenen (Art. 34) → eigenständiger Verstoß.
- **Dokumentationspflicht** (Art. 33 Abs. 5) übersehen, auch wenn nicht gemeldet wird → fehlende Nachweisbarkeit gegenüber der Aufsichtsbehörde.
- Fristbeginn falsch angesetzt (Vorfall statt Kenntniserlangung).
- **Selbstbelastung überschätzt:** Aus Angst vor Bußgeldern nicht gemeldet, obwohl § 43 Abs. 4 BDSG die Verwendung der Meldung sperrt; die unterlassene Meldung ist der größere Verstoß.
- **Bußgeld** nach [Art. 83 Abs. 4 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) bei Verstoß gegen die Melde-, Benachrichtigungs- oder Dokumentationspflichten der Art. 33/34 (bis 10 Mio. EUR oder 2 % des weltweiten Jahresumsatzes).

## Quellen

### Statute

- [Art. 4 Nr. 12 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (Definition)
- [Art. 33 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (Meldung an die Aufsichtsbehörde)
- [Art. 34 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (Benachrichtigung der Betroffenen)
- [Art. 83 Abs. 4 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (Bußgeld)
- [§ 43 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__43.html) (Abs. 4: Verwendungsverbot)

### Leitlinien

- EDPB, Guidelines 9/2022 on personal data breach notification under GDPR, Version 2.0 (2023), https://edpb.europa.eu/
