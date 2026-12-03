---
name: dora-drittparteienrisiko
description: "Steuert das IKT-Drittparteienrisiko nach DORA: Informationsregister (Art. 28 DORA), Vertragsmindestinhalte (Art. 30 DORA), Ausstiegsstrategie, Konzentrationsrisiko. Use when ein Finanzinstitut IKT-Dienstleister oder Cloud-Verträge prüfen, ein Register aufbauen oder Altverträge nachziehen will."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /dora:dora-drittparteienrisiko

## Zweck

DORA macht das **IKT-Drittparteienrisiko** zur eigenständigen Steuerungsaufgabe: Auslagerungen an IKT-Dienstleister dürfen die operationale Resilienz nicht aushöhlen. Bestehende Auslagerungsverträge sind selten DORA-konform — es fehlen Audit-Rechte, Ausstiegsstrategien und Subunternehmer-Regelungen.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob ein Dienst eine kritische oder wichtige Funktion stützt. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Kritische oder wichtige Funktion je Dienst:** nur dann greifen die Zusatzinhalte des Art. 30 Abs. 3 DORA (Audit-Rechte, Ausstiegsstrategie, volle SLA) und die Meldung an die Behörde.
- **Bestehende Verträge:** die Gap-Liste hängt davon ab, welche Mindestinhalte (Audit-Rechte, Kündigung, Subunternehmer) schon geregelt sind.
- **Konzentration bei einem Anbieter:** mehrere kritische Funktionen bei einem Hyperscaler verschieben die Risikobewertung und machen die Exit-Planung dringlich.

Hilfreich, aber nicht entscheidend: vollständige Liste der IKT-Drittdienstleister und Leistungen, Standort der Leistungserbringung und Datenverarbeitung (Drittland?), vorhandene Ausstiegsstrategien.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Allgemeine Prinzipien und Informationsregister (Art. 28 DORA)

- IKT-Drittparteienrisiko ist integraler Teil des IKT-Risikomanagement-Rahmens.
- **Informationsregister** aller vertraglichen Vereinbarungen — getrennt nach Funktionen, die kritische oder wichtige Funktionen stützen.
- Vorab-**Due-Diligence**, Bewertung des **Konzentrationsrisikos**, dokumentierte **Ausstiegsstrategie** für kritische Funktionen.
- Meldung neuer Vereinbarungen über kritische Funktionen an die zuständige Behörde.

### 2. Wesentliche Vertragsbestimmungen (Art. 30 DORA)

Mindestinhalte für **alle** IKT-Verträge (Art. 30 Abs. 2 DORA): Leistungsbeschreibung, Standort der Datenverarbeitung, Datenschutz/-sicherheit, Zugang/Wiederherstellung bei Insolvenz, Kooperation mit Aufsicht, Kündigungsrechte.

Zusätzliche Inhalte für **kritische oder wichtige Funktionen** (Art. 30 Abs. 3 DORA):

| Pflichtinhalt | Inhalt |
|---|---|
| Service-Level | vollständige SLA mit Zielwerten |
| Business Continuity | Notfall- und Wiederanlaufpläne des Anbieters |
| Audit-Rechte | uneingeschränkte Prüf- und Zugangsrechte |
| Ausstiegsstrategie | geordneter Exit ohne Geschäftsunterbrechung |
| Subunternehmer | Bedingungen für Weiterverlagerung |

### 3. Kritische IKT-Drittdienstleister / Überwachungsrahmen

- Die ESA benennen **kritische IKT-Drittdienstleister**; diese unterliegen einem direkten unionsweiten **Überwachungsrahmen** (federführender Überwacher, Empfehlungen).
- Finanzunternehmen bleiben für ihre Auslagerung verantwortlich, auch wenn der Anbieter überwacht wird.

### 4. Verzahnung

- Register und Vertragslücken fließen in die Gap-Analyse des IKT-Rahmens und die Resilienztests (TLPT-Scope) zurück.

## Risiken / typische Fehler

- **Informationsregister** unvollständig — es muss **alle** IKT-Vereinbarungen erfassen, nicht nur die kritischen; lückenhafte Register sind ein häufiger Prüfbefund.
- **Ausstiegsstrategie** fehlt — für kritische Funktionen ist ein dokumentierter, geordneter Exit zwingend.
- **Konzentrationsrisiko** ignoriert — mehrere kritische Funktionen bei einem Anbieter (z. B. ein Hyperscaler) erhöhen das Systemrisiko.
- **Vertragsmindestinhalte** des Art. 30 DORA nicht nachgezogen — Altverträge ohne Audit-Rechte und Subunternehmer-Klauseln sind nicht DORA-konform.

## Quellen

### Statute

- [VO (EU) 2022/2554 (DORA)](https://eur-lex.europa.eu/eli/reg/2022/2554/oj) — Art. 28 DORA, Art. 30 DORA, Art. 31–44 (Überwachungsrahmen)
- ITS zum Informationsregister (Durchführungsverordnung der ESA)
- [BaFin — Mindestvertragsinhalte DORA](https://www.bafin.de/DE/unternehmen-maerkte/aufsicht/alle-unternehmen/dora/ueberblick/ueberblick_node.html)

### Sekundärliteratur

- Maume/Maute/Fromberger, DORA-Kommentar
- Gleiss Lutz, „DORA — ICT risk compliance obligations"

## Ausgabeformat

```
DORA-DRITTPARTEIENRISIKO — <Mandant> — <Datum>

I.    Informationsregister (Art. 28 DORA)   [vollständig / Lücken]
      kritische/wichtige Funktion?           je Anbieter [Ja/Nein]
II.   Due-Diligence / Konzentrationsrisiko   [bewertet / offen]
III.  Vertragsprüfung (Art. 30 DORA)
      Mindestinhalte Abs. 2                  [erfüllt / Gap-Liste]
      Zusatzinhalte Abs. 3 (krit. Funktion)  [Audit-Rechte / Ausstiegsstrategie / SLA]
IV.   Überwachungsrahmen                      [kritischer IKT-Drittdienstleister? Ja/Nein]
V.    Ausstiegsstrategie                       [dokumentiert / fehlt]

Nachbesserungsbedarf:
  Vertrag <Anbieter>: <fehlende Klauseln>
Nächster Schritt: <…>
```
