---
name: domainrecht
description: "Bewertet Domainstreitigkeiten: Namensrecht (§ 12 BGB), Unternehmenskennzeichen (§§ 5, 15 MarkenG), Marke (§ 14 MarkenG), Priorität, Gleichnamigkeit, DENIC-Dispute, Domain-Grabbing. Use when jemand die Wunsch-Domain blockiert oder eine Domain herausgegeben, gelöscht oder verteidigt werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /it-recht:domainrecht

## Zweck

Domainstreitigkeiten betreffen die Kollision einer registrierten Internet-Domain mit Namens-, Kennzeichen- oder Markenrechten Dritter. Dieser Skill ordnet den Sachverhalt den richtigen Anspruchsgrundlagen zu — **§ 12 BGB** (Namensrecht), **§ 5 MarkenG** und **§ 15 MarkenG** (geschäftliche Bezeichnung), **§ 14 MarkenG** (eingetragene Marke) — klärt die Priorität, bestimmt Unterlassungs-, Löschungs- und Übertragungsfolgen und bewertet den sichernden DENIC-Dispute-Eintrag.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, wer das prioritätsältere Kennzeichenrecht hat. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Eigene Kennzeichenposition (Marke, Unternehmenskennzeichen, Name, Gebietskörperschaft):** sie bestimmt die Anspruchsgrundlage und ihre Reichweite.
- **Prioritätszeitpunkte beider Seiten:** das ältere Recht setzt sich grundsätzlich durch; eine frühere Domainregistrierung allein begründet kein Kennzeichenrecht.
- **Tatsächliche Nutzung und eigenes Interesse des Inhabers:** Gleichnamigkeit oder berechtigtes Interesse schließen Ansprüche oft aus; reines Verkaufsangebot deutet auf Domain-Grabbing.

Hilfreich, aber nicht entscheidend: streitige Domain (Second-Level, TLD) und Registrierungsdatum, Rolle des Mandanten (Inhaber oder Anspruchsteller).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Kennzeichenposition feststellen

| Grundlage | Schutzgegenstand | Voraussetzung |
|---|---|---|
| **§ 12 BGB** | bürgerlicher Name, Firma, Vereins-/Gebietsname | Namensanmaßung / Zuordnungsverwirrung |
| **§ 5 MarkenG** | geschäftliche Bezeichnung (Unternehmenskennzeichen, Werktitel) | Benutzung im Geschäftsverkehr, Kennzeichnungskraft |
| **§ 15 MarkenG** | Schutz der geschäftlichen Bezeichnung | Verwechslungsgefahr / Bekanntheitsschutz |
| **§ 14 MarkenG** | eingetragene Marke | Identität/Ähnlichkeit + Waren-/Dienstleistungsähnlichkeit |

§ 12 BGB bleibt neben dem Kennzeichenschutz anwendbar, soweit Folgen begehrt werden, die das Markenrecht nicht trägt (z. B. Löschung der Registrierung als solche).

### 2. Verletzungsprüfung

- Verwechslungsgefahr: Zeichenähnlichkeit × Branchen-/Warennähe × Kennzeichnungskraft.
- Bei nur privater oder branchenfremder Nutzung: keine Verletzung der geschäftlichen Bezeichnung, aber u. U. Namensanmaßung nach § 12 BGB.

### 3. Priorität und Gleichnamigkeit

- Grundsatz: Prioritätsälteres Recht setzt sich durch.
- Recht der Gleichnamigen: Bei berechtigtem eigenem Interesse kann der Erstregistrierende die Domain behalten (Ausnahme bei überragender Bekanntheit der Gegenseite).

### 4. Rechtsfolgen

- **Unterlassung** der kennzeichenverletzenden Nutzung.
- **Löschung / Verzicht** auf die Domain — aber **kein** allgemeiner Anspruch auf Übertragung (BGH).
- **DENIC-Dispute-Eintrag**: sperrt die Übertragung an Dritte und sichert dem Antragsteller die Anwartschaft auf die Domain bei Freiwerden.
- Schadensersatz / Auskunft bei Verschulden.

### 5. Domain-Grabbing

Registrierung ohne eigenes Interesse, allein um den Kennzeicheninhaber zu behindern oder die Domain teuer zu veräußern: sittenwidrige Behinderung (§ 826 BGB, § 4 Nr. 4 UWG) neben Kennzeichenansprüchen.

## Risiken / typische Fehler

- **Domain-Grabbing** übersehen — missbräuchliche Registrierung erfordert eigene Anspruchsbegründung (§ 826 BGB / UWG) neben § 12 BGB.
- **DENIC-Dispute** versäumt — ohne Eintrag kann der Inhaber die Domain während des Streits an Dritte übertragen und den Anspruch leerlaufen lassen.
- **Übertragung statt Löschung** verlangt — die Rechtsprechung gewährt regelmäßig nur Verzicht/Löschung, keinen Übertragungsanspruch; falscher Antrag scheitert.
- **Verwechslungsgefahr** fehlerhaft bejaht — bei fehlender Branchennähe greift § 15 MarkenG nicht; nur § 12 BGB kann tragen.

## Ausgabeformat

```
DOMAINRECHT — <Domain> — <Datum>

I.    Kennzeichenposition
      Anspruchsteller:            [§ 14 MarkenG / §§ 5,15 MarkenG / § 12 BGB]
      Inhaber-Interesse:          [keins / gleichnamig / branchenfremd]
II.   Verletzung
      Verwechslungsgefahr:        [✓ / ✗]   Begründung: <…>
III.  Priorität
      Älteres Recht:              [Anspruchsteller / Inhaber]
      Gleichnamigkeit:            [relevant / nein]
IV.   Rechtsfolgen
      Unterlassung:               [✓ / ✗]
      Löschung/Verzicht:          [✓ / ✗]   (kein Übertragungsanspruch)
      DENIC-Dispute:              [empfohlen / gesetzt]
V.    Domain-Grabbing:            [ja (§ 826 BGB / UWG) / nein]

Handlungsempfehlung:              <…>
```

## Quellen

- [§ 12 BGB](https://www.gesetze-im-internet.de/bgb/__12.html) (Namensrecht)
- [§ 5 MarkenG](https://www.gesetze-im-internet.de/markeng/__5.html), [§ 15 MarkenG](https://www.gesetze-im-internet.de/markeng/__15.html) (geschäftliche Bezeichnung)
- [§ 14 MarkenG](https://www.gesetze-im-internet.de/markeng/__14.html) (eingetragene Marke)
- [§ 826 BGB](https://www.gesetze-im-internet.de/bgb/__826.html), [§ 4 UWG](https://www.gesetze-im-internet.de/uwg_2004/__4.html) (Behinderung)
- DENIC-Domainbedingungen / DENIC-Dispute-Verfahren
- BGH, Urt. v. 22.11.2001 – I ZR 138/99, BGHZ 149, 191 = GRUR 2002, 622 – „shell.de" (Namensrecht vs. Domain), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=2001-11-22&Aktenzeichen=I%20ZR%20138/99)
- BGH, Urt. v. 17.05.2001 – I ZR 251/99, BGHZ 148, 13 = GRUR 2001, 1038 – „ambiente.de" (Prüfungspflichten der DENIC nur bei offenkundiger Rechtsverletzung), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=2001-05-17&Aktenzeichen=I%20ZR%20251/99)
- BGH „afilias.de" (Haftung DENIC, Übertragung) `[unverifiziert – prüfen]` — Az und Datum nicht ermittelbar; dejure indexiert keine Entscheidungsnamen, Fundstelle in juris/Beck-Online prüfen
