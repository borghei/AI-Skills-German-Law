---
name: berufung-zpo
description: "Prüft die Berufung gegen ein Zivilurteil: Beschwer über 1.000 EUR oder Zulassung (§ 511 ZPO), Berufungsgründe (§ 513 ZPO), Monatsfrist (§ 517 ZPO), Begründung binnen zwei Monaten (§ 520 ZPO). Use when ein Zivilprozess in erster Instanz verloren wurde und die nächste Instanz erwogen wird."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /prozessrecht:berufung-zpo

## Zweck

Die Berufung ist das ordentliche Rechtsmittel gegen erstinstanzliche Endurteile. Sie prüft das Urteil auf Rechtsfehler und auf neue oder zu Unrecht gewürdigte Tatsachen, ist aber an enge Zulässigkeitsschranken gebunden: Beschwer, Frist, Begründung. Eine versäumte Frist oder eine unzureichende Begründung führt zur Verwerfung der Berufung als unzulässig — ohne jede Sachprüfung.

> **Rechtsstand: Dezember 2026.** Seit 01.01.2026 liegt die Berufungssumme bei **über 1.000 EUR** (vorher 600 EUR), geändert durch das Gesetz zur Änderung des Zuständigkeitsstreitwerts der Amtsgerichte, zum Ausbau der Spezialisierung der Justiz in Zivilsachen sowie zur Änderung weiterer prozessualer Regelungen (BGBl. 2025 I Nr. 318 `[unverifiziert – prüfen]`). Übergang nach § 47 EGZPO: § 511 ZPO a.F. gilt weiter, wenn die angefochtene Entscheidung bis 31.12.2025 verkündet bzw. der Geschäftsstelle übergeben oder die mündliche Verhandlung bis dahin geschlossen wurde.

## Zuerst klären

Am stärksten bestimmt das Ergebnis der Zeitpunkt der Zustellung des vollständigen Urteils, weil daran beide Fristen hängen. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zustellung des vollständigen Urteils:** ab ihr laufen ein Monat für die Einlegung und zwei Monate für die Begründung.
- **Höhe der Beschwer oder Zulassung:** bis 1.000 EUR ohne Zulassung ist die Berufung nicht statthaft (für Entscheidungen bis 31.12.2025: 600 EUR).
- **Gerügte Fehler und neuer Vortrag:** neue Tatsachen sind nur unter § 531 ZPO zuzulassen; die Begründung muss konkrete Fehler benennen.

Hilfreich, aber nicht entscheidend: erstinstanzliches Urteil (Gericht, Datum, Tenor), Berufungsantrag (Umfang der Anfechtung).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Statthaftigkeit und Berufungssumme ([§ 511 ZPO](https://www.gesetze-im-internet.de/zpo/__511.html))

- Die Berufung ist statthaft gegen die im ersten Rechtszug erlassenen Endurteile (§ 511 Abs. 1 ZPO).
- Zusätzlich erforderlich (§ 511 Abs. 2 ZPO):
  - Wert des Beschwerdegegenstands **über 1.000 EUR** (§ 511 Abs. 2 Nr. 1 ZPO; bis 31.12.2025: über 600 EUR, Übergangsrecht § 47 EGZPO), **oder**
  - **Zulassung** der Berufung durch das Gericht des ersten Rechtszugs (§ 511 Abs. 2 Nr. 2, Abs. 4 ZPO).
- Maßgeblich ist die **Beschwer** der Partei, also der Wert ihres Unterliegens.

### 2. Berufungsgründe ([§ 513 ZPO](https://www.gesetze-im-internet.de/zpo/__513.html))

- Die Berufung kann nur darauf gestützt werden, dass die Entscheidung auf einer **Rechtsverletzung** (§ 546 ZPO) beruht **oder** die nach § 529 ZPO zugrunde zu legenden **Tatsachen** eine andere Entscheidung rechtfertigen (§ 513 Abs. 1 ZPO).
- Die örtliche Zuständigkeit des Erstgerichts kann grundsätzlich nicht gerügt werden (§ 513 Abs. 2 ZPO).

### 3. Berufungsfrist ([§ 517 ZPO](https://www.gesetze-im-internet.de/zpo/__517.html))

- Die Berufungsfrist beträgt **einen Monat**; sie ist eine **Notfrist** und beginnt mit der **Zustellung des vollständigen Urteils**, spätestens fünf Monate nach Verkündung (§ 517 ZPO).
- Einlegung durch Berufungsschrift beim **Berufungsgericht** (§ 519 ZPO).

### 4. Berufungsbegründung ([§ 520 ZPO](https://www.gesetze-im-internet.de/zpo/__520.html))

- Die Begründungsfrist beträgt **zwei Monate** ab Zustellung des vollständigen Urteils (§ 520 Abs. 2 ZPO), verlängerbar.
- Die Begründung muss enthalten (§ 520 Abs. 3 ZPO): den **bestimmten Berufungsantrag**, die Bezeichnung der Umstände, aus denen sich die Rechtsverletzung ergibt, und die Bezeichnung konkreter Anhaltspunkte für Zweifel an den Tatsachenfeststellungen.

## Risiken

- **Berufungssumme nicht erreicht** — bei Beschwer bis 1.000 EUR ist die Berufung ohne Zulassung nach § 511 ZPO unstatthaft.
- **Berufungsfrist versäumt** — die einmonatige Notfrist (§ 517 ZPO) läuft ab Zustellung; danach wird das Urteil rechtskräftig.
- **Begründung unzureichend** — fehlt der bestimmte Berufungsantrag oder die konkrete Auseinandersetzung mit dem Urteil (§ 520 Abs. 3 ZPO), wird die Berufung verworfen.
- **Neuer Vortrag präkludiert** — neue Angriffs- und Verteidigungsmittel sind nur unter den engen Voraussetzungen des § 531 ZPO zuzulassen.

## Ausgabeformat

```
BERUFUNG — <Mandat> — <Datum>

An das <Berufungsgericht>

Angefochtenes Urteil: <Gericht, Datum, Az.>
Zustellung des vollständigen Urteils am: <Datum>
Beschwer der Partei: <EUR>

I.   Statthaftigkeit (§ 511 ZPO)
     [ ] Beschwer über 1.000 EUR   [ ] Zulassung durch Erstgericht

II.  Fristen
     Berufungsfrist (ein Monat, Notfrist, § 517 ZPO): bis <Datum>
     Begründungsfrist (zwei Monate, § 520 Abs. 2 ZPO): bis <Datum>

III. Berufungsantrag (§ 520 Abs. 3 ZPO)
     <bestimmter Antrag, Umfang der Anfechtung>

IV.  Berufungsgründe (§ 513 ZPO)
     1. Rechtsverletzung: <Norm, fehlerhafte Anwendung>
     2. Tatsachen (§ 529 ZPO): <konkrete Anhaltspunkte für Zweifel>

V.   Neuer Vortrag (§ 531 ZPO)
     <Zulassungsgrund, falls einschlägig>

<Datum>, <Unterschrift Rechtsanwalt>
```

## Quellen

### Statute

- [§ 511 ZPO](https://www.gesetze-im-internet.de/zpo/__511.html), [§ 513 ZPO](https://www.gesetze-im-internet.de/zpo/__513.html), [§ 517 ZPO](https://www.gesetze-im-internet.de/zpo/__517.html), [§ 520 ZPO](https://www.gesetze-im-internet.de/zpo/__520.html)
- [§ 519 ZPO](https://www.gesetze-im-internet.de/zpo/__519.html), [§ 529 ZPO](https://www.gesetze-im-internet.de/zpo/__529.html), [§ 531 ZPO](https://www.gesetze-im-internet.de/zpo/__531.html)

### Kommentare

- Heßler, in: Zöller, ZPO, 36. Aufl. 2025, § 511 Rn. 1 ff.
- Ball, in: Musielak / Voit, ZPO, 22. Aufl. 2025, § 520 Rn. 1 ff.

### Rechtsprechung

- BGH, Beschl. v. 23.10.2012 – XI ZB 25/11 (Anforderungen an die Berufungsbegründung) `[unverifiziert – prüfen]`
