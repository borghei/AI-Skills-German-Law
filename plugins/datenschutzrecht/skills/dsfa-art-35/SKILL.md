---
name: dsfa-art-35
description: "Prüft, ob eine Datenschutz-Folgenabschätzung nach Art. 35 DSGVO nötig ist, und führt sie durch: Schwellwert, Beschreibung, Notwendigkeit, Risiken, Abhilfe, Konsultation nach Art. 36. Use when eine Verarbeitung mit KI, Überwachung, Scoring oder sensiblen Daten geplant ist."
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

# /datenschutzrecht:dsfa-art-35

## Zweck

Die DSFA wird oft entweder vergessen oder als Formular ohne Ergebnis abgeheftet. Beides ist angreifbar: Fehlt sie, ist das ein eigener Bußgeldtatbestand; ist sie leer, trägt sie im Streit nichts. Der Skill entscheidet zuerst, ob eine DSFA Pflicht ist, und baut dann eine DSFA, die Risiken konkret benennt, Maßnahmen zuordnet und das Restrisiko begründet bewertet.

> **Rechtsstand: Dezember 2026.** Art. 35, 36 DSGVO unverändert. Der Digital-Omnibus-Vorschlag der Kommission (19.11.2025) sieht EU-weit einheitliche Listen und ein Muster für die DSFA vor; er ist **nicht beschlossen** (Ratsmandat 21.10.2026, Parlament offen). Maßgeblich bleiben die Liste der DSK nach Art. 35 Abs. 4 DSGVO und die WP248-Leitlinien (vom EDPB übernommen). Bei KI-Systemen zusätzlich die Grundrechte-Folgenabschätzung nach Art. 27 KI-VO prüfen (Anwendungsbeginn für Hochrisiko-Pflichten nach dem KI-Omnibus, VO (EU) 2026/1744, gesondert prüfen).

## Zuerst klären

Am stärksten bestimmt die Beschreibung der Verarbeitung das Ergebnis: Zweck, Datenarten, Betroffene, Technik. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zweck und Ablauf der Verarbeitung (was passiert mit welchen Daten, durch wen):** ohne ihn lässt sich weder die Schwelle prüfen noch ein Risiko benennen.
- **Datenkategorien und Betroffene (Art. 9/10-Daten, Beschäftigte, Kinder, Patienten, Kunden):** treiben die Kriterien der Muss-Liste und die Schwere.
- **Technik und Dienstleister (KI-Modell, Cloud, Drittland, Profiling, automatisierte Entscheidung):** bestimmen Eintrittswahrscheinlichkeit und Maßnahmen.

Hilfreich, aber nicht entscheidend: Verzeichnis der Verarbeitungstätigkeiten, TOM-Dokumentation, Stellungnahme des Datenschutzbeauftragten, Betriebsvereinbarung.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Schwellwertprüfung: Ist eine DSFA Pflicht?

Pflicht, wenn eine Verarbeitung „voraussichtlich ein hohes Risiko“ für Rechte und Freiheiten zur Folge hat ([Art. 35 Abs. 1 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)). Prüfreihenfolge:

1. **Regelbeispiele Art. 35 Abs. 3:** (a) systematische und umfassende Bewertung persönlicher Aspekte mit Rechtswirkung oder ähnlich erheblicher Beeinträchtigung (Profiling, Scoring); (b) umfangreiche Verarbeitung besonderer Kategorien (Art. 9) oder von Strafdaten (Art. 10); (c) systematische umfangreiche Überwachung öffentlich zugänglicher Bereiche.
2. **Muss-Liste der DSK nach Art. 35 Abs. 4** (Liste der Verarbeitungstätigkeiten, für die eine DSFA durchzuführen ist; aktuelle Fassung auf datenschutzkonferenz-online.de prüfen). Typische Einträge: Scoring durch Auskunfteien, Ortung von Beschäftigten, umfangreiche Videoüberwachung, Einsatz von KI zur Interaktion mit Betroffenen oder Bewertung, Zusammenführung großer Datenbestände.
3. **WP248-Kriterien** (neun Kriterien: Bewertung/Scoring, automatisierte Entscheidung, systematische Überwachung, sensible Daten, große Menge, Abgleich von Datensätzen, schutzbedürftige Betroffene, innovative Technologie, Hinderung an Rechtsausübung). Faustregel der Aufsichtsbehörden: **ab zwei erfüllten Kriterien** in der Regel DSFA.
4. **Ausnahmen:** Verarbeitung auf einer Liste nach Art. 35 Abs. 5 (Vorgänge ohne DSFA-Pflicht; eine solche Liste der DSK ist nicht bekannt `[unverifiziert – prüfen]`), bereits im Gesetzgebungsverfahren durchgeführte DSFA (Art. 35 Abs. 10), oder eine bereits durchgeführte DSFA für ähnliche Vorgänge (Art. 35 Abs. 1 S. 2).

Ergebnis dokumentieren, auch wenn keine DSFA nötig ist (Rechenschaftspflicht Art. 5 Abs. 2, Art. 24).

### 2. Pflichtinhalt (Art. 35 Abs. 7 DSGVO)

| Baustein | Inhalt | Typische Lücke |
|---|---|---|
| a) Systematische Beschreibung | Zwecke, Datenflüsse, Systeme, Empfänger, Speicherfristen, berechtigtes Interesse | nur Produktname statt Datenfluss |
| b) Notwendigkeit und Verhältnismäßigkeit | Rechtsgrundlage Art. 6/9, Zweckbindung, Datenminimierung, Speicherbegrenzung, Betroffenenrechte | Rechtsgrundlage „Einwilligung“ im Arbeitsverhältnis ohne Freiwilligkeitsprüfung |
| c) Risikobewertung | Risiken für Rechte und Freiheiten der Betroffenen (nicht des Unternehmens): Diskriminierung, Identitätsdiebstahl, Rufschaden, Kontrollverlust, Einschüchterung | IT-Sicherheitsrisiken statt Betroffenenrisiken |
| d) Abhilfemaßnahmen | Garantien, TOM, Mechanismen zum Nachweis der Einhaltung | Maßnahmen ohne Zuordnung zum Risiko |

### 3. Risikomethode

- Jedes Risiko: Quelle, Ereignis, Folge für die betroffene Person.
- **Schwere** (gering, überschaubar, substanziell, groß) × **Eintrittswahrscheinlichkeit** (geringfügig, überschaubar, signifikant, hoch) – Methodik etwa nach DSK-Kurzpapier Nr. 18 (Risiko für die Rechte und Freiheiten natürlicher Personen).
- Risiko **vor** und **nach** Maßnahmen ausweisen; Restrisiko begründen.

### 4. Beteiligte

- **Datenschutzbeauftragter:** Rat einholen ist Pflicht (Art. 35 Abs. 2); seine Stellungnahme dokumentieren, Abweichung begründen.
- **Standpunkt der Betroffenen** oder ihrer Vertreter einholen, „gegebenenfalls“ (Art. 35 Abs. 9) – bei Beschäftigtendaten praktisch der Betriebsrat (Mitbestimmung nach § 87 Abs. 1 Nr. 6 BetrVG bei technischen Überwachungseinrichtungen separat).
- **Auftragsverarbeiter:** Unterstützungspflicht nach Art. 28 Abs. 3 lit. f.

### 5. Vorherige Konsultation (Art. 36 DSGVO)

Bleibt trotz Maßnahmen ein **hohes Restrisiko**, muss vor Beginn der Verarbeitung die Aufsichtsbehörde konsultiert werden. Die Behörde hat bis zu acht Wochen, verlängerbar um sechs Wochen (Art. 36 Abs. 2). Eine Verarbeitung mit hohem Restrisiko ohne Konsultation zu starten, ist ein eigener Verstoß.

### 6. Fortschreibung

Überprüfung bei Änderung des Risikos (Art. 35 Abs. 11): neues Modell, neuer Dienstleister, neue Datenquelle, neuer Zweck. Wiedervorlage im Kalender setzen, Richtwert jährlich.

## Ausgabeformat

```
DATENSCHUTZ-FOLGENABSCHÄTZUNG — <Verarbeitung> — <Version/Datum>

I.    Schwellwertprüfung
      Art. 35 Abs. 3 lit. a/b/c        [erfüllt: <…> / nein]
      DSK-Muss-Liste Nr. <…>           [erfüllt / nein]
      WP248-Kriterien                  <Anzahl>/9: <Liste>
      Ergebnis                         [DSFA Pflicht / nicht Pflicht – Begründung]
II.   Systematische Beschreibung       Zweck, Datenfluss, Systeme, Empfänger, Fristen
III.  Notwendigkeit und Verhältnismäßigkeit
      Rechtsgrundlage                  Art. 6 Abs. 1 lit. <…> / Art. 9 Abs. 2 lit. <…>
      Datenminimierung / Fristen       <…>
IV.   Risikobewertung (Tabelle)
      Nr | Risiko für Betroffene | Schwere | Wahrscheinlichkeit | Stufe vor Maßnahmen
V.    Abhilfemaßnahmen                 Nr | Maßnahme | adressiert Risiko | Verantwortlich | Frist
VI.   Restrisiko                       [niedrig / mittel / hoch] – Begründung
VII.  Stellungnahme DSB                <…>   Standpunkt Betroffene/BR: <…>
VIII. Vorherige Konsultation Art. 36   [nicht erforderlich / erforderlich – Antrag bis <…>]
IX.   Wiedervorlage                    <Datum, Auslöser>
```

## Risiken / typische Fehler

- **DSFA unterlassen** trotz Muss-Liste → Bußgeld nach [Art. 83 Abs. 4 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (bis 10 Mio. EUR oder 2 % des weltweiten Jahresumsatzes).
- **DSFA nach Start** der Verarbeitung: Art. 35 Abs. 1 verlangt sie „vorab“.
- **Unternehmensrisiken statt Betroffenenrisiken** bewertet → die DSFA verfehlt ihren Gegenstand.
- **Hohes Restrisiko ohne Konsultation** der Aufsichtsbehörde nach Art. 36 → eigener Verstoß.
- **DSB nicht beteiligt** oder Stellungnahme nicht dokumentiert.
- **Keine Fortschreibung** bei Modell- oder Dienstleisterwechsel.
- **Omnibus-Vorschlag als geltendes Recht** behandelt (EU-Liste, Muster) → bis zur Verabschiedung gilt die DSK-Liste.

## Quellen

### Statute

- [Art. 35 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 36 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 83 Abs. 4 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- [§ 38 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__38.html) (DSB-Pflicht bei DSFA-pflichtigen Verarbeitungen, unabhängig von der Personenzahl)
- [§ 87 BetrVG](https://www.gesetze-im-internet.de/betrvg/__87.html) (Abs. 1 Nr. 6)

### Leitlinien

- Artikel-29-Datenschutzgruppe, WP248 rev.01 (2017), Leitlinien zur DSFA, vom EDPB bestätigt
- DSK, Liste der Verarbeitungstätigkeiten, für die eine DSFA durchzuführen ist (Art. 35 Abs. 4 DSGVO), https://www.datenschutzkonferenz-online.de/
- DSK, Kurzpapier Nr. 5 (DSFA) und Nr. 18 (Risiko)
