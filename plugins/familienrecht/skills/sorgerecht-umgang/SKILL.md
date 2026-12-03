---
name: sorgerecht-umgang
description: "Prüft elterliche Sorge und Umgang nach Trennung: Alleinsorge § 1671, gemeinsame Sorge nicht verheirateter Eltern § 1626a, Umgang § 1684 BGB, Wechselmodell, Verfahren §§ 155 ff. FamFG. Use when Eltern über Sorgerecht, Aufenthalt des Kindes, Umgangsregelung oder Umgangsausschluss streiten."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:sorgerecht-umgang

## Zweck

Sorge- und Umgangsverfahren entscheiden sich am Kindeswohl, aber verloren werden sie oft am Verfahren: am versäumten frühen Termin, an fehlender Kindesanhörung, an einer Umgangsvereinbarung ohne vollstreckbaren Inhalt. Der Skill trennt Sorge (wer entscheidet) von Umgang (wer das Kind wann sieht), ordnet die Prüfungsmaßstäbe und zeigt die verfahrensrechtlichen Hebel des FamFG.

> **Rechtsstand: Dezember 2026.** Geltend: §§ 1626 ff., 1684 ff. BGB in der Fassung vor der Kindschaftsrechtsreform. **Nicht geltend:** Regierungsentwurf zur Modernisierung des Kindschaftsrechts, vom Bundeskabinett am 18.11.2026 beschlossen (Referentenentwurf v. 11.05.2026): ausdrückliche Kindeswohlkriterien, Umgangsausschluss bei häuslicher Gewalt gegen den anderen Elternteil, Mitsprache ab 14 Jahren bei Sorgeerklärungen, gemeinsame Sorge durch übereinstimmende Vaterschaftsanerkennung. Eine Bundestagsdrucksache war am 03.12.2026 nicht ermittelt. Ab 01.07.2027 kann das Familiengericht nach § 1a GewSchG eine elektronische Aufenthaltsüberwachung anordnen (G v. 02.07.2026, BGBl. 2026 I Nr. 198).

## Zuerst klären

Am stärksten bestimmen die bestehende Sorgerechtslage und die Konfliktlage der Eltern das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Sorgerechtslage:** verheiratet, Sorgeerklärungen, gerichtliche Übertragung oder Alleinsorge der Mutter (§ 1626a Abs. 3 BGB).
- **Was genau begehrt wird:** Alleinsorge, Teilbereich (Aufenthaltsbestimmung, Gesundheit, Schule), Einzelentscheidung (§ 1628 BGB), Umgangsregelung oder Umgangsausschluss.
- **Alter und Wille des Kindes, bisheriges Betreuungsmodell:** Kontinuität und Bindungen tragen die Kindeswohlprüfung; ab 14 Jahren Widerspruchsrecht nach § 1671 Abs. 1 S. 2 Nr. 1 BGB.
- **Gewalt, Kindeswohlgefährdung, Eilbedürftigkeit:** führen zu § 1666 BGB, einstweiliger Anordnung oder Gewaltschutz.

Hilfreich, aber nicht entscheidend: Jugendamtsberichte, Kita- oder Schulberichte, bisherige Vereinbarungen, Kommunikationsverlauf der Eltern.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Sorge und Umgang trennen

| Frage | Norm | Maßstab |
|---|---|---|
| Wer entscheidet? (elterliche Sorge) | §§ 1626, 1626a, 1671, 1628 BGB | Kindeswohl, § 1697a BGB |
| Wer sieht das Kind wann? (Umgang) | §§ 1684–1686a BGB | Umgang mit beiden Eltern dient in der Regel dem Kindeswohl (§ 1626 Abs. 3 BGB) |
| Staatlicher Eingriff | §§ 1666, 1666a BGB | Kindeswohlgefährdung, Verhältnismäßigkeit |

### 2. Sorgerechtslage feststellen

- **Verheiratete Eltern**: gemeinsame Sorge ab Geburt; sie bleibt nach Trennung und Scheidung bestehen.
- **Nicht verheiratete Eltern** ([§ 1626a BGB](https://www.gesetze-im-internet.de/bgb/__1626a.html)): gemeinsame Sorge durch Sorgeerklärungen, Heirat oder gerichtliche Übertragung. Gerichtliche Übertragung, wenn sie dem Kindeswohl **nicht widerspricht** (negative Kindeswohlprüfung, gesetzliche Vermutung nach Abs. 2 S. 2); vereinfachtes Verfahren nach [§ 155a FamFG](https://www.gesetze-im-internet.de/famfg/__155a.html). Sonst Alleinsorge der Mutter.

### 3. Alleinsorge bei Getrenntleben ([§ 1671 BGB](https://www.gesetze-im-internet.de/bgb/__1671.html))

Dem Antrag ist stattzugeben, soweit

1. der andere Elternteil **zustimmt**, es sei denn, das Kind hat das 14. Lebensjahr vollendet und widerspricht, oder
2. die Aufhebung der gemeinsamen Sorge und die Übertragung auf den Antragsteller dem Kindeswohl **am besten entspricht** (doppelte Kindeswohlprüfung).

Prüfkriterien: Förderungsprinzip, Kontinuität, Bindungen, Kindeswille, Bindungstoleranz, Kooperationsfähigkeit der Eltern. **Teilübertragung** vor vollständiger Alleinsorge (Verhältnismäßigkeit), typischerweise das Aufenthaltsbestimmungsrecht. Bei Streit über eine **einzelne Angelegenheit** genügt die Übertragung der Entscheidungsbefugnis nach [§ 1628 BGB](https://www.gesetze-im-internet.de/bgb/__1628.html) (Schulwahl, Impfung, Umzug).

Im Alltag bei gemeinsamer Sorge ([§ 1687 BGB](https://www.gesetze-im-internet.de/bgb/__1687.html)): Angelegenheiten von erheblicher Bedeutung nur im Einvernehmen; Angelegenheiten des täglichen Lebens entscheidet der Elternteil, bei dem sich das Kind gewöhnlich aufhält.

### 4. Umgang ([§ 1684 BGB](https://www.gesetze-im-internet.de/bgb/__1684.html))

- Recht des Kindes auf Umgang mit jedem Elternteil; Pflicht und Recht der Eltern (Abs. 1). **Wohlverhaltenspflicht** (Abs. 2).
- Das Gericht regelt Umfang und Ausübung (Abs. 3), bei erheblicher Verletzung der Wohlverhaltenspflicht auch durch befristete **Umgangspflegschaft**.
- **Einschränkung oder Ausschluss** (Abs. 4): soweit zum Kindeswohl erforderlich; für längere Zeit oder auf Dauer nur bei sonst drohender **Kindeswohlgefährdung**. Mildere Mittel zuerst: begleiteter Umgang mit mitwirkungsbereitem Dritten.
- Umgang anderer Bezugspersonen (Großeltern, Geschwister, sozial-familiäre Beziehung): [§ 1685 BGB](https://www.gesetze-im-internet.de/bgb/__1685.html); leiblicher, nicht rechtlicher Vater: [§ 1686a BGB](https://www.gesetze-im-internet.de/bgb/__1686a.html). Auskunftsanspruch: § 1686 BGB.

### 5. Wechselmodell

Das Gesetz kennt das Wechselmodell bislang nicht ausdrücklich. Das Familiengericht kann ein **paritätisches Wechselmodell als Umgangsregelung** auch gegen den Willen eines Elternteils anordnen, wenn es dem Kindeswohl im Einzelfall am besten entspricht; es setzt Kommunikations- und Kooperationsfähigkeit der Eltern voraus und liegt bei erheblich konfliktbelasteter Elternbeziehung in der Regel nicht im Kindesinteresse (BGH, Beschl. v. 01.02.2017 – XII ZB 601/15, BGHZ 214, 31, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=01.02.2017&Aktenzeichen=XII%20ZB%20601/15)). Unterhaltsfolgen: `/familienrecht:kindesunterhalt`.

### 6. Verfahren (§§ 151 ff. FamFG)

- **Vorrang- und Beschleunigungsgebot** ([§ 155 FamFG](https://www.gesetze-im-internet.de/famfg/__155.html)) für Aufenthalt, Umgang, Herausgabe und Kindeswohlgefährdung: Erörterungstermin spätestens **einen Monat** nach Verfahrensbeginn, Anhörung des Jugendamts, Verlegung nur aus zwingenden Gründen. Bei Verzögerung **Beschleunigungsrüge** (§ 155b FamFG).
- Hinwirken auf **Einvernehmen** und Erörterung einer **einstweiligen Anordnung**, wenn keine Einigung gelingt (§ 156 Abs. 1, 3 FamFG); gerichtlich gebilligter Vergleich nach § 156 Abs. 2 FamFG.
- **Verfahrensbeistand** für das Kind (§ 158 FamFG), **persönliche Anhörung des Kindes** unabhängig vom Alter (§ 159 FamFG); Absehen nur aus schwerwiegenden Gründen.
- **Abänderung** bestehender Regelungen nur aus triftigen, das Kindeswohl nachhaltig berührenden Gründen ([§ 1696 BGB](https://www.gesetze-im-internet.de/bgb/__1696.html)).
- **Durchsetzung** von Umgangstiteln: Vermittlungsverfahren (§ 165 FamFG), **Ordnungsgeld bis 25.000 EUR** oder Ordnungshaft ([§ 89 FamFG](https://www.gesetze-im-internet.de/famfg/__89.html)); der Titel muss Zeit, Ort, Übergabe konkret regeln und auf die Folgen der Zuwiderhandlung hinweisen (§ 89 Abs. 2 FamFG).
- Verfahrenswert regelmäßig **5.000 EUR** (§ 45 FamGKG); Kosten und VKH: `/familienrecht:verfahrenskostenhilfe-verfahrenswert`.

### 7. Gewalt und Kindeswohlgefährdung

Häusliche Gewalt gegen den anderen Elternteil ist schon nach geltendem Recht bei Kindeswohl und Umgangsausschluss (§ 1684 Abs. 4 BGB) zu berücksichtigen; der Kabinettsentwurf vom 18.11.2026 will dies ausdrücklich regeln. Bei Gefährdung: Maßnahmen nach [§ 1666 BGB](https://www.gesetze-im-internet.de/bgb/__1666.html), Erörterung nach § 157 FamFG; Schutz des Elternteils über `/familienrecht:gewaltschutz`.

## Ausgabeformat

```
SORGE- UND UMGANGSPRÜFUNG — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 (KiMoG: Regierungsentwurf, nicht in Kraft)

I.    Sorgerechtslage              [gemeinsam / Alleinsorge Mutter § 1626a Abs. 3 / gerichtlich]
II.   Begehren                     [Alleinsorge § 1671 / Teilbereich / § 1628 / Umgang § 1684 / Ausschluss]
III.  Kindeswohlprüfung
      Kontinuität / Bindungen:      <…>
      Kindeswille (Alter):          <…>  Widerspruch ab 14: [ja / nein]
      Förderung / Bindungstoleranz: <…>
      Kooperationsfähigkeit:        <…>
IV.   Umgang
      Vorgeschlagene Regelung:      <Tage, Zeiten, Übergabe, Ferien, Feiertage>
      Einschränkung / Begleitung:   [keine / begleitet / Ausschluss: Gefährdung?]
      Wechselmodell:                [geeignet / ungeeignet — Begründung]
V.    Verfahren
      Antrag / Eilantrag:           <…>
      Frühtermin (§ 155 Abs. 2):    <spätestens …>
      Verfahrensbeistand / Anhörung: <…>
      Vollstreckbarkeit (§ 89):     [Titel konkret ✓ / 🔴]
VI.   Risiken                       <…>

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Sorge und Umgang vermischt**: Alleinsorge regelt keinen Umgang; ein Umgangsstreit rechtfertigt allein keine Alleinsorge.
- **Vollständige Alleinsorge beantragt**, wo eine Teilübertragung oder § 1628 BGB genügt: Antrag scheitert an der Verhältnismäßigkeit.
- **Widerspruch des 14-jährigen Kindes übersehen** (§ 1671 Abs. 1 S. 2 Nr. 1 BGB).
- **Umgangsvereinbarung nicht vollstreckbar**: ohne konkrete Zeiten, Übergabemodalitäten und Folgenhinweis kein Ordnungsgeld.
- **Umgangsausschluss ohne Gefährdungsprüfung**: auf Dauer nur bei sonst drohender Kindeswohlgefährdung; begleiteter Umgang geht vor.
- **Wechselmodell bei hochstrittigen Eltern beantragt**: in der Regel nicht im Kindesinteresse.
- **Kindschaftsrechtsreform als geltendes Recht dargestellt**: am 03.12.2026 nur Kabinettsentwurf.
- **Beschleunigungsrüge nicht erhoben**: Verzögerung schafft Fakten (Kontinuität beim betreuenden Elternteil).

## Quellen

### Statute

- [§ 1626 BGB](https://www.gesetze-im-internet.de/bgb/__1626.html), [§ 1626a BGB](https://www.gesetze-im-internet.de/bgb/__1626a.html), [§ 1628 BGB](https://www.gesetze-im-internet.de/bgb/__1628.html), [§ 1671 BGB](https://www.gesetze-im-internet.de/bgb/__1671.html), [§ 1687 BGB](https://www.gesetze-im-internet.de/bgb/__1687.html) (elterliche Sorge)
- [§ 1684 BGB](https://www.gesetze-im-internet.de/bgb/__1684.html), [§ 1685 BGB](https://www.gesetze-im-internet.de/bgb/__1685.html), [§ 1686 BGB](https://www.gesetze-im-internet.de/bgb/__1686.html), [§ 1686a BGB](https://www.gesetze-im-internet.de/bgb/__1686a.html) (Umgang, Auskunft)
- [§ 1666 BGB](https://www.gesetze-im-internet.de/bgb/__1666.html), [§ 1696 BGB](https://www.gesetze-im-internet.de/bgb/__1696.html), [§ 1697a BGB](https://www.gesetze-im-internet.de/bgb/__1697a.html)
- [§§ 151, 155, 155a, 155b, 156, 158, 159, 165 FamFG](https://www.gesetze-im-internet.de/famfg/__155.html), [§ 89 FamFG](https://www.gesetze-im-internet.de/famfg/__89.html)
- [§ 45 FamGKG](https://www.gesetze-im-internet.de/famgkg/__45.html) (Verfahrenswert)

### Gesetzgebung

- Regierungsentwurf zur Modernisierung des Kindschaftsrechts, Kabinettsbeschluss v. 18.11.2026, [bundesregierung.de](https://www.bundesregierung.de/breg-de/aktuelles/reform-kindschaftsrecht-2461272) (Entwurf, nicht in Kraft)

### Rechtsprechung

- BGH, Beschl. v. 01.02.2017 – XII ZB 601/15, BGHZ 214, 31 (Wechselmodell als Umgangsregelung), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=01.02.2017&Aktenzeichen=XII%20ZB%20601/15)

### Kommentare

- Hennemann, in: MüKoBGB, 9. Aufl., § 1671 `[unverifiziert – prüfen]`
- Schwab, Familienrecht, 32. Aufl. 2024
