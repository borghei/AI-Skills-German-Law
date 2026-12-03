---
name: buergschaft-pruefung
description: "Prüft eine Bürgschaft auf Wirksamkeit und Einreden: Schriftform (§ 766 BGB), Akzessorietät (§ 767 BGB), Vorausklage (§ 771 BGB), Sittenwidrigkeit bei Angehörigen (§ 138 BGB). Use when jemand als Bürge in Anspruch genommen wird oder für Partner oder Kind bürgen soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /bankrecht:buergschaft-pruefung

## Zweck

Bürgschaften scheitern in der Praxis häufig an der Form oder an der Sittenwidrigkeit. Die ständige Rechtsprechung kassiert Bürgschaften naher Angehöriger, die den Bürgen krass finanziell überfordern und allein aus emotionaler Verbundenheit übernommen wurden.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob die Bürgschaft formwirksam ist und den Bürgen krass finanziell überfordert. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Bürgschaftsurkunde (Wortlaut, Datum, Unterschrift):** fehlt die Schriftform des § 766 BGB, ist die Bürgschaft grundsätzlich unwirksam.
- **Beziehung zum Hauptschuldner und Einkommen und Vermögen des Bürgen bei Übernahme:** bei nahen Angehörigen und krasser Überforderung wird Sittenwidrigkeit nach § 138 BGB vermutet.
- **Art der Bürgschaft:** selbstschuldnerisch, Höchstbetrag oder global entscheidet über die Einrede der Vorausklage und den Haftungsumfang.

Hilfreich, aber nicht entscheidend: Hauptforderung (Gläubiger, Hauptschuldner, Betrag, Rechtsgrund), Mitwirkung des Gläubigers oder der Bank an der Übernahme.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Zustandekommen (§ 765 BGB)

[§ 765 BGB](https://www.gesetze-im-internet.de/bgb/__765.html): Durch den Bürgschaftsvertrag verpflichtet sich der Bürge gegenüber dem Gläubiger, für die Erfüllung der Verbindlichkeit eines Dritten einzustehen. Voraussetzung sind eine bestimmte oder bestimmbare Hauptforderung und ein wirksamer Bürgschaftsvertrag.

### 2. Schriftform (§ 766 BGB)

[§ 766 BGB](https://www.gesetze-im-internet.de/bgb/__766.html): Die Erteilung der Bürgschaftserklärung bedarf der **Schriftform**; elektronische Form ist ausgeschlossen. Prüfen:

- Eigenhändige Unterschrift des Bürgen auf der Urkunde
- Hinreichende Bezeichnung von Gläubiger, Hauptschuldner und verbürgter Forderung
- Bei Kaufleuten: Formfreiheit nach § 350 HGB
- Heilung durch Erfüllung (§ 766 S. 3 BGB)

### 3. Akzessorietät (§ 767 BGB)

[§ 767 BGB](https://www.gesetze-im-internet.de/bgb/__767.html): Die Bürgschaftsschuld richtet sich nach dem jeweiligen Bestand der Hauptforderung. Folgen:

- Erlischt/mindert sich die Hauptforderung, sinkt die Bürgenhaftung
- Keine Erweiterung durch nachträgliches Verhalten des Hauptschuldners (§ 767 Abs. 1 S. 3 BGB)
- Der Bürge kann Einreden des Hauptschuldners geltend machen (§ 768 BGB)

### 4. Einrede der Vorausklage (§ 771 BGB)

[§ 771 BGB](https://www.gesetze-im-internet.de/bgb/__771.html): Der gewöhnliche Bürge kann die Befriedigung verweigern, solange der Gläubiger nicht erfolglos gegen den Hauptschuldner vollstreckt hat. Bei **selbstschuldnerischer** Bürgschaft (§ 773 Abs. 1 Nr. 1 BGB) entfällt diese Einrede — häufiger Bankstandard.

### 5. Sittenwidrigkeit (§ 138 BGB)

[§ 138 BGB](https://www.gesetze-im-internet.de/bgb/__138.html): Eine Bürgschaft naher Angehöriger ist nichtig, wenn

- der Bürge durch die verbürgte Summe **krass finanziell überfordert** ist (Indiz: pfändbares Einkommen deckt nicht einmal die laufenden Zinsen) **und**
- die Bürgschaft allein aus emotionaler Verbundenheit übernommen wurde (widerlegliche Vermutung verwerflicher Gesinnung des Gläubigers).

Korrektiv: eigenes wirtschaftliches Interesse des Bürgen oder Vermögensverschiebung kann die Vermutung entkräften.

## Risiken / typische Fehler

- **Schriftform übersehen** — Formmangel nach § 766 BGB macht die Bürgschaft nichtig, sofern keine Heilung durch Erfüllung vorliegt.
- **Sittenwidrigkeit nicht geprüft** — bei naher Angehörigen-Bürgschaft mit krasser Überforderung ist § 138 BGB die wichtigste Verteidigung; das Einkommen bei Übernahme muss konkret ermittelt werden.
- **Akzessorietät verkannt** — Einwendungen gegen die Hauptforderung werden nicht in die Bürgenhaftung übertragen.
- **Einrede der Vorausklage übersehen** — bei gewöhnlicher Bürgschaft kann der Bürge nach § 771 BGB auf vorrangige Vollstreckung verweisen; selbstschuldnerische Klausel prüfen.
- **Globalbürgschaft/Übersicherung ignoriert** — überraschende Erweiterung auf künftige Forderungen kann nach §§ 305c, 307 BGB unwirksam sein; ungesicherte Aktenzeichen als `[unverifiziert – prüfen]` kennzeichnen.

## Quellen

- [§ 765 BGB](https://www.gesetze-im-internet.de/bgb/__765.html), [§ 766 BGB](https://www.gesetze-im-internet.de/bgb/__766.html), [§ 767 BGB](https://www.gesetze-im-internet.de/bgb/__767.html)
- [§ 768 BGB](https://www.gesetze-im-internet.de/bgb/__768.html), [§ 771 BGB](https://www.gesetze-im-internet.de/bgb/__771.html), [§ 773 BGB](https://www.gesetze-im-internet.de/bgb/__773.html)
- [§ 138 BGB](https://www.gesetze-im-internet.de/bgb/__138.html), [§ 350 HGB](https://www.gesetze-im-internet.de/hgb/__350.html)
- BGH, Urt. v. 25.01.2005 – XI ZR 325/03 (krasse Überforderung) `[unverifiziert – prüfen]`
- BVerfG, Beschl. v. 19.10.1993 – 1 BvR 567/89 (Bürgschaft naher Angehöriger) `[unverifiziert – prüfen]`

## Ausgabeformat

```
BÜRGSCHAFTS-PRÜFUNG — <Mandat> — <Datum>

I.    Zustandekommen § 765 BGB           [wirksam / 🔴]
II.   Schriftform § 766 BGB              [✓ / 🔴 Formmangel]
III.  Akzessorietät § 767 BGB
      Bestand Hauptforderung:            <…>
      Einwendungen § 768 BGB:            <…>
IV.   Einrede der Vorausklage § 771 BGB  [besteht / entfallen (selbstschuldnerisch)]
V.    Sittenwidrigkeit § 138 BGB
      Krasse Überforderung:              [✓ / nein]
      Emotionale Verbundenheit:          [✓ / nein]
      Ergebnis:                          [nichtig / wirksam]

Empfehlung / Verteidigungslinie: <…>
```
