---
name: drittlandtransfer
description: "Prüft Übermittlungen in Drittländer nach Kapitel V DSGVO: Angemessenheitsbeschluss (EU-US Data Privacy Framework), Standardvertragsklauseln mit Transfer Impact Assessment, Art. 49. Use when Daten an US-Cloud, Konzernfirmen oder Dienstleister außerhalb von EU/EWR gehen."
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

# /datenschutzrecht:drittlandtransfer

## Zweck

Drittlandtransfers stecken selten im Hauptvertrag, sondern im Support aus Indien, im Subunternehmer in den USA oder im Fernzugriff der Konzernmutter. Der Skill findet die Übermittlung, wählt das passende Instrument nach Kapitel V und prüft, ob es trägt, einschließlich des Ausfallszenarios, falls das Data Privacy Framework fällt.

> **Rechtsstand: Dezember 2026.** Der Angemessenheitsbeschluss zum EU-US Data Privacy Framework (Durchführungsbeschluss (EU) 2023/1795 vom 10.07.2023) gilt. Das EuG hat die Nichtigkeitsklage *Latombe* abgewiesen (EuG, Urt. v. 03.09.2025 – T-553/23, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuG&Datum=03.09.2025&Aktenzeichen=T-553/23)); das Rechtsmittel **C-703/25 P** ist beim EuGH anhängig (eingelegt 31.10.2025; Verhandlung, Schlussanträge oder Urteil bis Redaktionsschluss nicht ermittelt `[unverifiziert – Stand prüfen]`). Die Standardvertragsklauseln (Durchführungsbeschluss (EU) 2021/914) gelten unverändert.

## Zuerst klären

Am stärksten bestimmen Empfängerland und Zertifizierungsstatus des Empfängers das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Empfänger, Land und Rolle (Verantwortlicher, Auftragsverarbeiter, Unterauftragsverarbeiter):** bestimmt Instrument und SCC-Modul.
- **DPF-Zertifizierung des US-Empfängers (Eintrag auf dataprivacyframework.gov, erfasste Datenarten, HR-Daten ja/nein):** entscheidet, ob Art. 45 genügt.
- **Art des Zugriffs (Speicherung im Drittland, Fernzugriff, Support, Konzernzugriff) und Datenkategorien:** tragen das Transfer Impact Assessment.

Hilfreich, aber nicht entscheidend: Verschlüsselung und Schlüsselhoheit, bestehende SCC-Fassung, Liste der Unterauftragsverarbeiter.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Liegt eine Übermittlung vor?

Übermittlung im Sinne von Kapitel V liegt nach den EDPB-Leitlinien 05/2021 vor, wenn (1) ein Verantwortlicher oder Auftragsverarbeiter der DSGVO unterliegt, (2) Daten einem anderen Verantwortlichen oder Auftragsverarbeiter offenlegt oder zugänglich macht und (3) dieser in einem Drittland sitzt – auch wenn er selbst unter Art. 3 Abs. 2 DSGVO fällt. **Fernzugriff** (Support, Administration) ist Übermittlung. Speicherung in der EU bei einem US-Mutterkonzern ist keine Übermittlung, das Zugriffsrisiko (CLOUD Act) gehört aber in die Risikoprüfung nach Art. 32 und in die Auswahl nach Art. 28 Abs. 1.

### 2. Rechtmäßigkeit der Verarbeitung selbst

Kapitel V kommt **zusätzlich** zu Art. 6 (und ggf. Art. 9, Art. 28) – zweistufige Prüfung ([Art. 44 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)).

### 3. Instrument wählen (Reihenfolge)

| Stufe | Instrument | Voraussetzung | Prüfpunkt |
|---|---|---|---|
| 1 | Angemessenheitsbeschluss [Art. 45 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) | Land auf der Liste (u. a. Schweiz, UK, Japan, Südkorea, Kanada für kommerzielle Organisationen) bzw. US-Empfänger DPF-zertifiziert | Zertifizierung aktiv, Datenart erfasst, Weiterübermittlungen |
| 2 | Standardvertragsklauseln Art. 46 Abs. 2 lit. c | Richtiges Modul (1: V→V, 2: V→AV, 3: AV→AV, 4: AV→V), Anhänge ausgefüllt | **Transfer Impact Assessment** (Klausel 14), zusätzliche Maßnahmen |
| 3 | Verbindliche interne Datenschutzvorschriften (BCR) Art. 47 | Genehmigung durch federführende Behörde | Geltungsbereich im Konzern |
| 4 | Ausnahmen [Art. 49 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) | ausdrückliche Einwilligung nach Information über Risiken, Vertragserfüllung, Rechtsansprüche | nur gelegentlich, nicht für systematische Transfers |

### 4. Transfer Impact Assessment (bei Art. 46-Instrumenten)

Nach *Schrems II* müssen Exporteur und Importeur prüfen, ob Recht und Praxis des Drittlands die Garantien der SCC aushebeln (EuGH, Urt. v. 16.07.2020 – C-311/18, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=16.07.2020&Aktenzeichen=C-311/18): Privacy Shield ungültig, SCC gültig, aber mit Prüfpflicht). Sechs Schritte nach EDPB-Empfehlungen 01/2020:

1. Transfers kartieren (inkl. Weiterübermittlungen).
2. Instrument festlegen.
3. Recht und Praxis des Drittlands bewerten (Zugriffsbefugnisse von Behörden, Rechtsschutz) – für die USA berücksichtigt das TIA die Garantien der Executive Order 14086, die auch bei SCC-Transfers gelten.
4. Zusätzliche Maßnahmen: Ende-zu-Ende-Verschlüsselung mit Schlüssel beim Exporteur, Pseudonymisierung, Transparenzberichte, Anfechtungspflicht des Importeurs.
5. Verfahrensschritte (z. B. Genehmigung bei Ad-hoc-Klauseln).
6. Regelmäßige Neubewertung.

### 5. USA: Data Privacy Framework und Ausfallplan

- **Nur zertifizierte** US-Organisationen; die Zertifizierung muss die Datenart (HR-Daten gesondert) abdecken. Status vor jeder Neuvergabe prüfen.
- **Ausfallplan:** Für wesentliche US-Transfers SCC zusätzlich abschließen oder vertraglich vorbereiten („Fallback“). Fällt der Angemessenheitsbeschluss (Rechtsmittel C-703/25 P, oder Aufhebung durch die Kommission bei Wegfall der US-Garantien), tragen nur noch SCC mit TIA. ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-703/25))
- Institutionelle Garantien (Data Protection Review Court, PCLOB) beobachten; Änderungen in den USA sind TIA-relevant.

### 6. Behördenersuchen aus Drittländern

Urteile oder Verwaltungsentscheidungen eines Drittlands, die eine Übermittlung verlangen, sind nur über ein internationales Abkommen (Rechtshilfe) anerkannt ([Art. 48 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)). Die SCC verpflichten den Importeur, Ersuchen zu melden und anzufechten.

### 7. Dokumentation und Transparenz

- Informationspflichten Art. 13 Abs. 1 lit. f / Art. 14 Abs. 1 lit. f (Drittland, Garantie, Fundstelle).
- Verzeichnis der Verarbeitungstätigkeiten Art. 30 Abs. 1 lit. e.
- Auskunft nach Art. 15 Abs. 2 über die Garantien.

## Ausgabeformat

```
DRITTLANDTRANSFER-PRÜFUNG — <Mandant/System> — <Datum>

I.    Transfer-Landkarte
      Nr | Empfänger | Land | Rolle | Datenarten | Zugriffsart (Speicherung/Fernzugriff)
II.   Rechtsgrundlage der Verarbeitung (Art. 6/9)   <…>
III.  Instrument je Transfer
      Nr | Art. 45 (DPF/Land) | SCC Modul <…> | BCR | Art. 49   → [trägt / trägt nicht]
IV.   Transfer Impact Assessment                   [nicht erforderlich / Ergebnis: <…>]
      Zusätzliche Maßnahmen                         <Verschlüsselung, Schlüsselhoheit, …>
V.    Ausfallplan bei Wegfall des DPF               [SCC abgeschlossen / vorbereitet / fehlt]
VI.   Transparenz (Art. 13/14, Art. 30)             [✅ / ⚠️ <Lücke>]
VII.  Risiko und Empfehlung                         [🟢 / 🟡 / 🔴]
```

## Risiken / typische Fehler

- **Stiller Drittlandtransfer** über Support, Fernwartung oder Unterauftragsverarbeiter nicht erkannt.
- **DPF ohne Zertifizierungsprüfung** angenommen, oder HR-Daten an ein nur für Nicht-HR-Daten zertifiziertes Unternehmen.
- **SCC ohne TIA** oder mit falschem Modul → Übermittlung ohne wirksame Garantie.
- **Kein Ausfallplan:** Bei Ungültigerklärung des DPF stehen US-Transfers ohne Grundlage da.
- **Art. 49 als Dauerlösung** für systematische Transfers.
- **Bußgeld** nach Art. 83 Abs. 5 lit. c DSGVO (bis 20 Mio. EUR oder 4 % des weltweiten Jahresumsatzes) und Aussetzungsanordnung nach Art. 58 Abs. 2 lit. j.

## Quellen

### Statute und Rechtsakte

- [Art. 44 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) bis Art. 49 DSGVO, [Art. 58 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 83 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- Durchführungsbeschluss (EU) 2023/1795 (EU-US Data Privacy Framework), [EUR-Lex](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32023D1795)
- Durchführungsbeschluss (EU) 2021/914 (Standardvertragsklauseln), [EUR-Lex](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32021D0914)

### Leitlinien

- EDPB, Empfehlungen 01/2020 zu ergänzenden Maßnahmen, Version 2.0 (2021)
- EDPB, Leitlinien 05/2021 zum Zusammenspiel von Art. 3 und Kapitel V

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- EuG, Urt. v. 03.09.2025 – T-553/23, *Latombe/Kommission* (DPF bestätigt; Rechtsmittel C-703/25 P anhängig) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuG&Datum=03.09.2025&Aktenzeichen=T-553/23), [curia](https://curia.europa.eu/juris/liste.jsf?num=C-703/25))
- EuGH, Urt. v. 16.07.2020 – C-311/18, *Schrems II* ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=16.07.2020&Aktenzeichen=C-311/18))
