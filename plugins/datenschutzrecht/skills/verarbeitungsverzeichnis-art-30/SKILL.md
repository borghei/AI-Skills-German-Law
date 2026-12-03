---
name: verarbeitungsverzeichnis-art-30
description: "Erstellt oder prüft das Verzeichnis von Verarbeitungstätigkeiten nach Art. 30 DSGVO samt Löschkonzept (Art. 17): Pflicht und Ausnahme Abs. 5, Pflichtangaben, Löschfristen. Use when ein Unternehmen sein VVT aufbaut, aktualisiert oder die geplante KMU-Ausnahme bewerten will."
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

# /datenschutzrecht:verarbeitungsverzeichnis-art-30

## Zweck

Das Verzeichnis ist das erste Dokument, das eine Aufsichtsbehörde anfordert, und die Grundlage für Informationspflichten, Auskünfte und Löschung. Der Skill baut es so auf, dass jede Tätigkeit eine Rechtsgrundlage, Empfänger, Drittlandbezug und eine konkrete Löschfrist hat, und bewertet nüchtern, ob die geplante Erweiterung der Ausnahme nach Art. 30 Abs. 5 schon trägt.

> **Rechtsstand: Dezember 2026.** Art. 30 DSGVO gilt in der bisherigen Fassung: Ausnahme für Organisationen mit weniger als 250 Beschäftigten nur, wenn die Verarbeitung kein Risiko birgt, nicht nur gelegentlich erfolgt **und** keine Art. 9/10-Daten betrifft – praktisch greift sie kaum. Das **Omnibus-IV-Paket** (Verfahren 2025/0130(COD)) soll die Ausnahme auf Organisationen mit weniger als 1.000 Beschäftigten ausdehnen, sofern keine Verarbeitung mit hohem Risiko vorliegt; nach Fachberichten hat das Europäische Parlament am 24.11.2026 zugestimmt, die förmliche Annahme durch den Rat und die Verkündung stehen aus `[unverifiziert – Stand und Wortlaut im Amtsblatt prüfen]`. Bis zum Inkrafttreten bleibt das VVT Pflicht.

## Zuerst klären

Am stärksten bestimmen Größe und Tätigkeitsprofil der Organisation das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Beschäftigtenzahl und Konzernzugehörigkeit:** bestimmt die heutige und die geplante Ausnahme.
- **Rolle (Verantwortlicher, Auftragsverarbeiter oder beides):** verlangt ein oder zwei Verzeichnisse (Art. 30 Abs. 1 und Abs. 2).
- **Bestehende Dokumentation (Prozesse, Systeme, Dienstleister, Aufbewahrungspflichten):** ist der Rohstoff; ohne sie wird das VVT eine Liste von Vermutungen.

Hilfreich, aber nicht entscheidend: Organigramm, IT-Asset-Liste, AV-Verträge, Branchenvorgaben zur Aufbewahrung.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Pflicht und Ausnahme ([Art. 30 Abs. 5 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

- **Heute:** Ausnahme nur unter 250 Beschäftigten und nur, wenn die Verarbeitung kein Risiko birgt, **nur gelegentlich** erfolgt und keine besonderen Kategorien (Art. 9) oder Strafdaten (Art. 10) umfasst. Lohnabrechnung und Kundendatenpflege sind nicht gelegentlich → praktisch jedes Unternehmen ist pflichtig.
- **Geplant (Omnibus IV, nicht in Kraft):** Ausnahme unter 1.000 Beschäftigten, wenn keine Verarbeitung mit voraussichtlich hohem Risiko vorliegt. Auch dann bleiben DSFA, Informationspflichten und Löschung zu erfüllen – das VVT als Arbeitsgrundlage ist praktisch weiter nötig.

### 2. Pflichtangaben für Verantwortliche (Art. 30 Abs. 1 lit. a–g)

| lit. | Angabe | Praxis |
|---|---|---|
| a | Name, Kontaktdaten, Vertreter, DSB | einmal je Verzeichnis |
| b | Zwecke | pro Tätigkeit, konkret („Lohnabrechnung“, nicht „HR“) |
| c | Kategorien Betroffener und Daten | inkl. Art. 9-Daten kennzeichnen |
| d | Kategorien von Empfängern | intern und extern, Drittland |
| e | Drittlandübermittlungen mit Garantien | Instrument nennen (DPF, SCC) |
| f | vorgesehene Löschfristen | konkrete Frist + Startereignis |
| g | allgemeine Beschreibung der TOM | Verweis auf TOM-Dokument |

Nicht Pflicht, aber empfohlen: **Rechtsgrundlage** je Tätigkeit, Systeme, Verantwortliche Fachabteilung, DSFA-Status. Auftragsverarbeiter: Verzeichnis nach Art. 30 Abs. 2 (Auftraggeber, Kategorien, Drittland, TOM).

### 3. Löschkonzept (Art. 5 Abs. 1 lit. e, Art. 17 DSGVO)

- Je Datenart: Regellöschfrist, Startereignis, Aufbewahrungspflicht als Grund für Sperrung statt Löschung (Art. 17 Abs. 3 lit. b; [§ 35 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__35.html) bei nicht automatisierter Verarbeitung).
- Typische gesetzliche Fristen: Buchungsbelege und Rechnungen acht Jahre, Handelsbücher, Jahresabschlüsse und Inventare zehn Jahre, Handels- und Geschäftsbriefe sechs Jahre ([§ 257 HGB](https://www.gesetze-im-internet.de/hgb/__257.html), [§ 147 AO](https://www.gesetze-im-internet.de/ao_1977/__147.html); § 257 Abs. 4 HGB in der aktuellen Fassung geprüft). Für Kredit-, Versicherungs- und Wertpapierinstitute gelten Abweichungen (§ 257 Abs. 4 S. 2 HGB).
- Bewerberdaten: Abschluss des Verfahrens plus Frist für AGG-Ansprüche.
- Umsetzung: Löschroutinen in Systemen, Protokoll der Löschläufe, Ausnahmen (Rechtsstreit, Legal Hold).

### 4. Pflege

- Änderung bei neuen Tools, Dienstleistern, Zwecken; Freigabe durch Fachbereich, Prüfung durch DSB.
- Schriftlich oder elektronisch (Art. 30 Abs. 3); Vorlage an die Behörde auf Anfrage (Art. 30 Abs. 4).

## Ausgabeformat

```
VERZEICHNIS VON VERARBEITUNGSTÄTIGKEITEN — <Organisation> — Stand <Datum>

0.  Pflichtprüfung Art. 30 Abs. 5     [pflichtig / ausgenommen – Begründung]
    Omnibus IV (nicht in Kraft)        voraussichtlich ausgenommen? [ja / nein / offen]
1.  Stammdaten                         Verantwortlicher, Vertreter, DSB
2.  Tätigkeiten (je Zeile)
    Nr | Tätigkeit | Zweck | Rechtsgrundlage | Betroffene | Datenkategorien (Art. 9?) |
    Empfänger | Drittland + Garantie | Löschfrist + Start | System | DSFA? | TOM-Verweis
3.  Löschkonzept                       Datenart | Frist | Rechtsgrund | Routine | Protokoll
4.  Lücken / Maßnahmen                 <…>
```

## Risiken / typische Fehler

- **Ausnahme nach Art. 30 Abs. 5 zu weit** gelesen (unter 250 Beschäftigte = keine Pflicht) → fehlendes VVT, Bußgeld nach Art. 83 Abs. 4 DSGVO.
- **Omnibus IV als geltendes Recht** behandelt, bevor es verkündet ist.
- **Löschfristen** als „gesetzliche Fristen“ ohne konkrete Zahl und Startereignis.
- **Zwecke zu grob** („Marketing“) → Informationspflichten und Auskünfte werden ungenau.
- **Drittland ohne Garantie** eingetragen → das VVT dokumentiert den Verstoß.
- **Nicht gepflegt:** Neue Tools fehlen; bei Prüfung fällt die Diskrepanz zur Realität auf.

## Quellen

### Statute

- [Art. 5 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 17 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 30 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 83 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- [§ 35 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__35.html)
- [§ 257 HGB](https://www.gesetze-im-internet.de/hgb/__257.html), [§ 147 AO](https://www.gesetze-im-internet.de/ao_1977/__147.html)

### Gesetzgebung (Entwurf, nicht in Kraft)

- Omnibus IV, Vorschlag der Kommission vom 21.05.2025, Verfahren 2025/0130(COD); Abstimmung im Europäischen Parlament am 24.11.2026 nach Fachberichten, Ratsbeschluss ausstehend `[unverifiziert – prüfen]`

### Leitlinien

- DSK, Hinweise zum Verzeichnis von Verarbeitungstätigkeiten, Art. 30 DSGVO, https://www.datenschutzkonferenz-online.de/
- DIN 66398 (Leitlinie Löschkonzept)
