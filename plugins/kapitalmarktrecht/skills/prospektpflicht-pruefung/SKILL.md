---
name: prospektpflicht-pruefung
description: "Prüft die Prospektpflicht nach Prospekt-VO (EU) 2017/1129 und WpPG: Auslöser, Ausnahmen, Wertpapier-Informationsblatt (§ 4 WpPG), BaFin-Billigung, Nachtrag, Prospekthaftung. Use when ein Unternehmen Wertpapiere öffentlich anbieten, an die Börse bringen oder Prospekthaftung prüfen will."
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

# /kapitalmarktrecht:prospektpflicht-pruefung

## Zweck

Der Skill prüft, ob für eine geplante Emission oder Zulassung ein **Wertpapierprospekt** nach der unmittelbar anwendbaren **Prospekt-VO (EU) 2017/1129** erforderlich ist, identifiziert einschlägige **Ausnahmen** (Art. 1 IV, Art. 3 Abs. 2 Prospekt-VO mit Wertpapier-Informationsblatt nach § 4 WpPG) und unterstützt bei Aufbau und Risikofaktoren-Katalog. Er adressiert das **BaFin-Billigungsverfahren** (Art. 20 Prospekt-VO) sowie die **Prospekthaftung** nach §§ 9–16 WpPG.

## Zuerst klären

Das Ergebnis hängt vor allem davon ab, ob ein öffentliches Angebot oder eine Zulassung vorliegt und ob eine Ausnahme greift. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Vorhaben (öffentliches Angebot, Zulassung zum regulierten Markt – Prime Standard, General Standard; Scale ist Freiverkehr –, Privatplatzierung):** bestimmt, ob Art. 3 Prospekt-VO auslöst und welcher Ausnahmenkatalog gilt.
- **Volumen, Mindeststückelung und Anlegerkreis (qualifizierte / nicht-qualifizierte Anleger):** entscheiden über die Ausnahmen nach Art. 1 IV und die Schwelle nach Art. 3 Abs. 2 Prospekt-VO mit Wertpapier-Informationsblatt nach § 4 WpPG.
- **Emittent (Rechtsform, Sitz, EU-Heimatstaat iSv Art. 2 lit. m Prospekt-VO) und Wertpapiergattung (Aktie, Schuldverschreibung, Wandelanleihe, Hybridkapital):** bestimmen zuständige Behörde, Prospektinhalt und die Abgrenzung zu KAGB und VermAnlG.

Hilfreich, aber nicht entscheidend: Bilanzkennzahlen, Zeitachse (Pricing-Termin, Listing), bestehende Finanzinformationen (geprüfte Konzernabschlüsse, Zwischenabschluss).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Trigger der Prospektpflicht (Art. 3 Prospekt-VO)

Ein Prospekt ist erforderlich für:
- **(a) ein öffentliches Angebot** von Wertpapieren in der Union (Art. 3 I), und/oder
- **(b) die Zulassung zum Handel an einem geregelten Markt** mit Sitz oder Tätigkeit in der Union (Art. 3 III).

**Öffentliches Angebot** = Mitteilung an Personen, die ausreichende Informationen enthält, um über Kauf/Zeichnung zu entscheiden (Art. 2 lit. d Prospekt-VO).

### 2. Ausnahmen vom Prospektzwang

#### a) Art. 1 IV Prospekt-VO (öffentliches Angebot)

| lit. | Ausnahme |
|---|---|
| a | Angebot ausschließlich an **qualifizierte Anleger** (Art. 2 lit. e iVm MiFID II) |
| b | Angebot an **weniger als 150 nicht-qualifizierte Anleger pro EWR-Staat** |
| c | Mindeststückelung **≥ 100.000 EUR** je Anleger |
| d | Mindestnominalbetrag der Wertpapiere **≥ 100.000 EUR** |
| e | Gesamtgegenwert in der Union **unter 1 Mio. EUR** in 12 Monaten |
| i | Mitarbeiter-/Organmitgliederprogramme (mit Informationsdokument) |

#### b) Art. 1 V Prospekt-VO (Zulassung zum regulierten Markt; "regulierter Markt" iSv MiFID II)

Z. B. Aktien, die für weniger als 20 % der Aktien derselben Gattung in 12 Monaten zugelassen werden (Art. 1 V lit. a).

#### c) Art. 3 Abs. 2 Prospekt-VO iVm § 4 WpPG – Kleinemissionen mit Wertpapier-Informationsblatt

§ 3 WpPG (frühere nationale 8-Mio.-Schwelle) ist mit Wirkung zum 05.06.2026 ersatzlos weggefallen (Art. 16 Standortfördergesetz, BGBl. 2026 I Nr. 33). Die Schwelle folgt seit 05.06.2026 unmittelbar aus Art. 3 Abs. 2 lit. b Prospekt-VO idF der VO (EU) 2024/2809 (Listing Act): weniger als 12 Mio. EUR Gesamtgegenwert je Emittent oder Anbieter in 12 Monaten. Die Option einer 5-Mio.-Schwelle (Art. 3 Abs. 2a) hat Deutschland nicht ausgeübt. Wer die Ausnahme nach Art. 3 Abs. 2 in Anspruch nimmt, darf erst öffentlich anbieten, wenn ein **Wertpapier-Informationsblatt (WIB)** nach § 4 WpPG erstellt, bei der BaFin hinterlegt und veröffentlicht ist. Die BaFin entscheidet über die Gestattung binnen zehn Arbeitstagen (§ 4 Abs. 2 WpPG); veröffentlicht wird **mindestens einen Werktag vor dem öffentlichen Angebot** (§ 5 Abs. 3 WpPG). Kein WIB bei weniger als 100 000 EUR Gesamtgegenwert in 12 Monaten (§ 4 Abs. 1 S. 2 Nr. 1 WpPG). Die früheren Vertriebsbeschränkungen für WIB-Angebote (Vermittlung über ein Wertpapierdienstleistungsunternehmen, Einzelanlageschwellen, § 6 WpPG aF) sind mit dem Standortfördergesetz seit 10.02.2026 entfallen.

### 3. Inhalt des Prospekts (Art. 6 ff. Prospekt-VO)

- **Mindestinhalt:** wesentliche Informationen über den Emittenten und die angebotenen/zugelassenen Wertpapiere; Risikofaktoren; Finanzinformationen (geprüfte Konzernabschlüsse der letzten 2 oder 3 Jahre je nach Schema; ggf. ungeprüfter Zwischenabschluss); Geschäftsmodell; Management; Aktionärsstruktur; Mittelverwendung; rechtliche Verhältnisse.
- **Risikofaktoren (Art. 16):** spezifisch für den Emittenten und das Wertpapier; **wesentlich** (Eintrittswahrscheinlichkeit + Auswirkungsschwere); kategorienweise gruppiert, in der Reihenfolge der Wesentlichkeit. ESMA-Guidelines on Risk Factors (ESMA31-62-1293) sind verbindliche Auslegung.
- **Zusammenfassung (Art. 7 Prospekt-VO):** kurze, allgemeinverständliche Darstellung; **max. 7 DIN A4-Seiten**; standardisierte Reihenfolge (Einleitung, Wertpapier, Emittent, zentrale Risiken, Angebot).
- **Basisprospekt (Art. 8):** für Programme nicht-dividendenberechtigter Wertpapiere; Endgültige Bedingungen je Einzelemission.
- **Verantwortlichkeit (Art. 11 Prospekt-VO):** Emittent / Anbieter / Person, die Zulassung beantragt; ggf. Garant. Namentliche Benennung im Prospekt.

### 4. BaFin-Billigung (Art. 20 Prospekt-VO)

| Konstellation | BaFin-Frist |
|---|---|
| Folgeprospekt eines bekannten Emittenten | **10 Werktage** ab Antrag (Art. 20 II UAbs. 1) |
| Regulärer Prospekt | **20 Werktage** ab Antrag |
| Erstemittent ("Initial Public Offer" / erstmaliger Prospekt) | **20 Werktage**, verlängert auf eine zusätzliche Prüfschleife — in der Praxis **bis zu 30 Werktage** Gesamtdauer |
| Nachfrage / Nachreichungen | Fristverlängerung um 10 WT je Iteration |

Eine **Nachtragspflicht (Art. 23 Prospekt-VO)** entsteht, wenn nach Billigung und vor endgültigem Schluss des öffentlichen Angebots oder Beginn des Handels neue wesentliche Umstände oder wesentliche Unrichtigkeiten bekannt werden. Nachtrag muss von BaFin gebilligt werden; Anleger haben Widerrufsrecht (Art. 23 II — 2 Werktage nach Veröffentlichung des Nachtrags).

### 5. Prospekthaftung (§§ 9–16 WpPG)

- **§ 9 WpPG (fehlerhafter Börsenzulassungsprospekt):** Erwerber, die nach Veröffentlichung und **innerhalb von sechs Monaten nach erstmaliger Einführung** erworben haben, können von Prospektverantwortlichen und Veranlassern als Gesamtschuldnern die Übernahme der Wertpapiere gegen Erstattung des Erwerbspreises zuzüglich Kosten bzw. den Differenzschaden verlangen, wenn wesentliche Angaben unrichtig oder unvollständig sind.
- **§ 10 WpPG (sonstiger fehlerhafter Prospekt):** § 9 entsprechend; Sechsmonatsfrist ab dem ersten öffentlichen Angebot im Inland.
- **§ 11 WpPG (fehlerhaftes Wertpapier-Informationsblatt):** unrichtige oder irreführende Angaben oder fehlender Warnhinweis (§ 4 Abs. 4 WpPG); Sechsmonatsfrist ab dem ersten öffentlichen Angebot.
- **§ 12 WpPG (Haftungsausschluss):** keine Haftung, wenn der Verantwortliche die Unrichtigkeit nicht kannte und die Unkenntnis nicht auf grober Fahrlässigkeit beruht; weitere Ausschlüsse in Abs. 2 (u. a. Kenntnis des Erwerbers).
- **§ 14 WpPG (fehlender Prospekt)**; **§ 16 WpPG:** Haftungsbeschränkungen im Voraus unwirksam.
- **Verjährung:** keine Sonderverjährung im WpPG (die frühere 1-/3-Jahres-Frist ist entfallen); es gelten §§ 195, 199 BGB `[unverifiziert – §§ 13, 15 WpPG nicht ausgewertet]`.
- **Allgemeine Anspruchsgrundlagen** daneben: § 826 BGB (sittenwidrige Schädigung), § 823 II BGB iVm § 264a StGB (Kapitalanlagebetrug) — insb. für graue Kapitalmarktprodukte außerhalb WpPG.

### 6. Abgrenzung zu KAGB und VermAnlG

- **Investmentvermögen** iSv § 1 I KAGB (insb. Publikumsfonds): KAGB-Verkaufsprospekt + wesentliche Anlegerinformationen (PRIIPs-KID) statt Prospekt-VO.
- **Vermögensanlagen außerhalb Wertpapier** (insb. Nachrang-Darlehen, Genussrechte, partiarische Darlehen): **VermAnlG** mit VermögensanlagenInformationsblatt (VIB) und ggf. Verkaufsprospekt.
- **Schwarmfinanzierungsdienstleister:** VO (EU) 2020/1503 — eigene Regime.

## Quellen und Zitierweise

Verbindlich: [`../../../references/zitierweise.md`](https://github.com/borghei/AI-Skills-German-Law/blob/main/docs/references/zitierweise.md).

### Unmittelbar anwendbares Unionsrecht

- [VO (EU) 2017/1129 (Prospekt-VO)](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32017R1129) – Art. 1, 3, 6, 7, 8, 11, 16, 20, 23
- DelegierteVO (EU) 2019/980 (Format und Inhalt)
- ESMA Guidelines on Risk Factors under the Prospectus Regulation (ESMA31-62-1293)

### Deutsches Recht

- [WpPG](https://www.gesetze-im-internet.de/wppg/) – §§ 4, 5 (Wertpapier-Informationsblatt, Übermittlung und Veröffentlichung), 9–16 (Prospekthaftung); § 3 WpPG aF weggefallen
- VO (EU) 2024/2809 (Listing Act; Änderung der Prospekt-VO)
- [KAGB](https://www.gesetze-im-internet.de/kagb/) – §§ 1, 162 ff.
- [VermAnlG](https://www.gesetze-im-internet.de/vermanlg/) – Vermögensanlagen außerhalb Wertpapier
- BaFin Merkblatt zur Prospektprüfung / Wertpapier-Informationsblatt

### Kommentare

- Groß, Kapitalmarktrecht, 7. Aufl. 2022, § 6 WpPG / Prospekt-VO.
- Habersack, in: Habersack/Mülbert/Schlitt, Hdb. der Kapitalmarktinformation, 4. Aufl. 2024, § 13 Rn. 1 ff. (Prospekthaftung).
- Versteegen, in: Habersack/Mülbert/Schlitt, Unternehmensfinanzierung am Kapitalmarkt, 4. Aufl. 2024, § 7 Rn. 1 ff. (Prospekt-VO).
- Schwark/Zimmer, KapMRK, 5. Aufl. 2020, Art. 3 Prospekt-VO Rn. 1 ff.

### Rechtsprechung (`[unverifiziert – prüfen in juris/BGH-Datenbank]`)

1. BGH, Urt. v. 31.05.2011 – II ZR 141/09, BGHZ 190, 7 (Telekom III – Prospekthaftung)
2. BGH, Urt. v. 21.10.2014 – XI ZB 12/12, BGHZ 203, 1 (Musterverfahren KapMuG, Prospekthaftung Telekom)
3. BGH-Linie zur grauen Kapitalmarkthaftung (§ 826 BGB) – diverse Entscheidungen
4. BaFin-Verwaltungspraxis zum Wertpapier-Informationsblatt nach § 4 WpPG (Merkblätter und Q&As)

## Ausgabeformat

```
GUTACHTEN — Prospektpflicht und Prospekthaftung
Emittent: <anonymisiert>  |  Vorhaben: <IPO / Privatplatzierung / Anleihe>

I. Sachverhalt (knapp)
II. Frage(n)
III. Kurzantwort
     – Prospektpflicht: [ja / Ausnahme Art. 1 IV lit. … / Art. 3 Abs. 2 Prospekt-VO + WIB § 4 WpPG]
     – Empfehlung: [Vollprospekt / WIB / Privatplatzierungs-Vermerk]

IV. Rechtliche Bewertung
    1. Trigger der Prospektpflicht (Art. 3 Prospekt-VO)
    2. Ausnahmenkatalog
       a) Art. 1 IV Prospekt-VO
       b) Art. 3 Abs. 2 Prospekt-VO (Schwelle) + WIB § 4 WpPG
    3. Inhalt und Risikofaktoren (Art. 6, 7, 16)
    4. BaFin-Billigung (Art. 20) – Fristenplan
    5. Nachtragspflicht (Art. 23)
    6. Prospekthaftung §§ 9–16 WpPG

V. Prospekt-Outline (optional)
   1. Zusammenfassung (max. 7 Seiten)
   2. Risikofaktoren (spezifisch, in Wesentlichkeitsreihenfolge)
   3. Angaben zum Emittenten
   4. Angaben zu den Wertpapieren
   5. Finanzinformationen
   6. Angebot / Zulassung
   7. Verantwortlichkeitserklärung

VI. Fristtabelle
    - BaFin-Billigung 10 / 20 / 30 WT (Art. 20 Prospekt-VO)
    - WIB: BaFin-Gestattung 10 Arbeitstage (§ 4 Abs. 2 WpPG), Veröffentlichung mind. 1 WT vor Angebot (§ 5 Abs. 3 WpPG)
    - Nachtrag Widerrufsrecht 2 WT (Art. 23 II)
    - Prospekthaftung: Erwerb binnen 6 Monaten (§§ 9–11 WpPG); Verjährung §§ 195, 199 BGB

VII. Risiken / offene Punkte
     🟢 / 🟡 / 🔴 <Einstufung mit Begründung>

VIII. Quellenverzeichnis
```

## Risiken / typische Fehler

- **Falsche Annahme einer Privatplatzierungs-Ausnahme**, weil unter 150 Anleger pro EWR-Staat: ohne saubere Anlegerregister-Dokumentation greift die Ausnahme nicht.
- **Schwelle nach Art. 3 Abs. 2 Prospekt-VO überschritten**, wenn Folgeemissionen im 12-Monats-Zeitraum nicht zusammengerechnet werden.
- **Veraltetes Recht zitiert**: § 3 WpPG (8-Mio.-Schwelle) und die frühere 1-/3-Jahres-Verjährung der Prospekthaftung gelten nicht mehr.
- **Risikofaktoren generisch** (z. B. "allgemeines Marktrisiko") — ESMA-Guidelines verlangen Emittenten-Spezifität; BaFin verlangt Nachbesserung, verzögert Billigung.
- **Nachtragspflicht (Art. 23) verkannt** zwischen Billigung und Pricing/Listing — Folge: Haftungs-Exposition, Widerrufsrechte.
- **Verantwortlichkeitserklärung unklar**: Welche Personen unterzeichnen Art. 11? Vorstand des Emittenten? Garant? Konsortialführerinnen sind grds. nicht Prospektverantwortliche, können aber nach allg. Recht haften.
- **Abgrenzung KAGB / VermAnlG** verkannt — bei Investmentvermögen statt Prospekt-VO ist KAGB-Vertriebsregime einschlägig.
- **Anlage-/Bankberatungspflichten nach WpHG §§ 63 ff.** beim Vertrieb – Querverweis Plugin `bankrecht` (Geeignetheitsprüfung) und MiFID-II-Anker.
