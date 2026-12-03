---
name: abstammung-vaterschaftsanfechtung
description: "Prüft Vaterschaft nach §§ 1592 ff. BGB: Anerkennung, Feststellung § 1600d, Anfechtung § 1600 mit Frist § 1600b, Rechte des leiblichen Vaters nach der Reform 2026, Klärungsanspruch § 1598a, Scheinvaterregress. Use when die rechtliche Vaterschaft begründet, angefochten oder geklärt werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:abstammung-vaterschaftsanfechtung

## Zweck

Abstammungsrecht ist 2026 zweimal geändert worden. Seit dem 01.04.2026 kann der leibliche Vater die Vaterschaft eines anderen Mannes trotz bestehender sozial-familiärer Beziehung häufiger anfechten, und mit Zustimmung des rechtlichen Vaters die Vaterschaft sogar direkt anerkennen. Seit dem 29.07.2026 braucht eine Anerkennung in aufenthaltsrechtlich relevanten Fällen die Zustimmung der Ausländerbehörde. Der Skill prüft, wer Vater ist, wer anfechten kann, ob die Zwei-Jahres-Frist läuft und welcher Weg am schnellsten zur gewünschten Zuordnung führt.

> **Rechtsstand: Dezember 2026.** Geltend: Gesetz zur Umsetzung des Urteils des BVerfG zur Vaterschaftsanfechtung v. 29.03.2026 (BGBl. 2026 I Nr. 83), in Kraft seit **01.04.2026** (Neufassung § 1600 BGB, neuer § 1595a BGB, § 185a FamFG); Anlass: BVerfG, Urt. v. 09.04.2024 – [1 BvR 2017/21](https://www.bverfg.de/e/rs20240409_1bvr201721.html). Gesetz zur besseren Verhinderung missbräuchlicher Anerkennungen der Vaterschaft v. 21.07.2026 (BGBl. 2026 I Nr. 221), in Kraft seit **29.07.2026** (§ 1597a BGB aufgehoben, § 1598 Abs. 1 S. 2 BGB: Zustimmung der Ausländerbehörde nach § 85a AufenthG). Nicht geltend: Kabinettsentwurf zur Kindschaftsrechtsreform v. 18.11.2026 (gemeinsame Sorge durch Anerkennung).

## Zuerst klären

Am stärksten bestimmen die Grundlage der bestehenden Vaterschaft, die Rolle des Mandanten und der Zeitpunkt der Kenntnis das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Rechtliche Vaterschaft:** Ehe mit der Mutter bei Geburt (§ 1592 Nr. 1), Anerkennung (Nr. 2), gerichtliche Feststellung (Nr. 3) oder keine.
- **Rolle des Mandanten:** rechtlicher Vater, mutmaßlich leiblicher Vater, Mutter, Kind (Alter).
- **Kenntnis:** wann wurden Umstände bekannt, die gegen die Vaterschaft sprechen (Beginn der Zwei-Jahres-Frist)?
- **Sozial-familiäre Beziehung:** Lebt oder lebte der rechtliche Vater mit dem Kind zusammen, seit wann besteht die Vaterschaft, bemüht sich der leibliche Vater um Kontakt?

Hilfreich, aber nicht entscheidend: Samenspende mit Einwilligung, Staatsangehörigkeit und Aufenthaltsstatus, bisherige Gutachten, laufende Unterhaltszahlungen.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Wer ist Vater? ([§ 1592 BGB](https://www.gesetze-im-internet.de/bgb/__1592.html))

1. Ehemann der Mutter bei Geburt; nach dem Tod des Ehemanns § 1593 BGB.
2. Wer die Vaterschaft **anerkannt** hat: öffentliche Beurkundung (Jugendamt, Standesamt, Notar), Zustimmung der Mutter und des Kindes (§ 1595 BGB) ([§§ 1594–1597 BGB](https://www.gesetze-im-internet.de/bgb/__1594.html)); vor der Geburt zulässig; unwirksam, solange die Vaterschaft eines anderen Mannes besteht (§ 1594 Abs. 2 BGB), Ausnahme jetzt § 1595a BGB.
3. Gerichtliche **Feststellung** ([§ 1600d BGB](https://www.gesetze-im-internet.de/bgb/__1600d.html)): wenn keine Vaterschaft nach Nr. 1, 2 besteht; Vermutung für den Mann, der in der Empfängniszeit (300. bis 181. Tag vor der Geburt) beigewohnt hat. In der Praxis entscheidet das Abstammungsgutachten.

**Wirksamkeit der Anerkennung** ([§ 1598 BGB](https://www.gesetze-im-internet.de/bgb/__1598.html)): nur bei Formfehlern nach §§ 1594–1597 BGB unwirksam und seit 29.07.2026 auch, wenn die nach § 85a AufenthG erforderliche **Zustimmung der Ausländerbehörde** fehlt; Heilung nach fünf Jahren Eintragung im Personenstandsregister.

### 2. Anerkennung trotz bestehender Vaterschaft ([§ 1595a BGB](https://www.gesetze-im-internet.de/bgb/__1595a.html))

Seit 01.04.2026: Der **leibliche Vater** kann die Vaterschaft wirksam anerkennen, obwohl die Vaterschaft eines anderen Mannes nach § 1592 Nr. 1, 2 oder § 1593 BGB besteht, wenn dieser **zustimmt** (neben den Zustimmungen nach § 1595 BGB). Er wird dann **rückwirkend ab Geburt** Vater, ohne gerichtliches Anfechtungsverfahren. Erster Prüfschritt bei Einvernehmen aller Beteiligten.

### 3. Anfechtung ([§ 1600 BGB](https://www.gesetze-im-internet.de/bgb/__1600.html))

**Berechtigte**: rechtlicher Vater, Mann mit eidesstattlicher Versicherung der Beiwohnung (nur wenn er der leibliche Vater ist), Mutter, Kind.

**Leiblicher Vater** (§ 1600 Abs. 1 S. 1 Nr. 2):

- Volljähriges Kind: ausgeschlossen, wenn das Kind **widerspricht** (Abs. 2).
- Minderjähriges Kind: ausgeschlossen bei **sozial-familiärer Beziehung** zum rechtlichen Vater (Abs. 3 S. 1), **außer** (Abs. 3 S. 2)
  1. auch zum leiblichen Vater besteht eine sozial-familiäre Beziehung,
  2. sie bestand früher und endete aus Gründen, die er nicht zu vertreten hat,
  3. er hat sich ernsthaft und erfolglos um sie bemüht,
  4. der Ausschluss wäre aus anderen, nicht zu vertretenden Gründen grob unbillig.
- **Rückausnahme** (Abs. 3 S. 3): Anfechtung bleibt ausgeschlossen, wenn der Fortbestand der bisherigen Vaterschaft für das **Kindeswohl erforderlich** ist.
- Sozial-familiäre Beziehung = tatsächliche Verantwortung, in der Regel bei längerem Zusammenleben; in der Regel **noch nicht**, wenn die Vaterschaft vor weniger als einem Jahr begründet wurde (Abs. 5).
- Früher rechtskräftig abgewiesene Anfechtungen: **Wiederaufnahme** über Restitutionsantrag ([§ 185a FamFG](https://www.gesetze-im-internet.de/famfg/__185a.html), § 1600 Abs. 4 BGB).

**Ausschluss für rechtlichen Vater und Mutter** (Abs. 6): Wissen um die fehlende Abstammung bei Anerkennung bzw. Zustimmung; Zeugung durch **Samenspende** eines Dritten mit Einwilligung beider.

**Rechtsfolge**: Vaterschaft entfällt rückwirkend ab Geburt ([§ 1599 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__1599.html)); bei erfolgreicher Anfechtung durch den leiblichen Vater wird seine Vaterschaft zugleich festgestellt (§ 182 Abs. 1 FamFG).

### 4. Frist ([§ 1600b BGB](https://www.gesetze-im-internet.de/bgb/__1600b.html))

- **Zwei Jahre** ab Kenntnis der Umstände, die gegen die Vaterschaft sprechen; eine sozial-familiäre Beziehung hindert den Fristlauf **nicht**.
- Nicht vor Geburt und nicht vor Wirksamwerden der Anerkennung. Minderjährige Anfechtungsberechtigte: Frist nicht vor Volljährigkeit und eigener Kenntnis, endet nicht vor Vollendung des 21. Lebensjahrs (gilt nicht bei Anfechtung durch den gesetzlichen Vertreter).
- **Hemmung** durch Verfahren nach § 1598a Abs. 2 BGB oder Anfechtungsverfahren (§ 1600b Abs. 4).
- Berechnung: `python -m scripts.legal_calc.cli frist --ereignis <Kenntnis> --menge 2 --einheit jahre`.

### 5. Klärung ohne Anfechtung ([§ 1598a BGB](https://www.gesetze-im-internet.de/bgb/__1598a.html))

Vater, Mutter und Kind können voneinander die Einwilligung in eine **genetische Abstammungsuntersuchung** verlangen; das Familiengericht ersetzt die Einwilligung. Keine Frist, keine Statusänderung. Heimliche Tests sind unzulässig und im Anfechtungsverfahren nicht verwertbar `[unverifiziert – prüfen]`; legaler Weg ist § 1598a BGB. Danach läuft die Anfechtungsfrist.

### 6. Verfahren (§§ 169 ff. FamFG)

- Antrag mit Angabe der Umstände, die gegen die Vaterschaft sprechen, und des Zeitpunkts ihrer Kenntnis ([§ 171 FamFG](https://www.gesetze-im-internet.de/famfg/__171.html)): sog. **Anfangsverdacht** schlüssig darlegen.
- Amtsermittlung, Abstammungsgutachten, Beteiligung des Kindes (Ergänzungspfleger oder Verfahrensbeistand).
- Verfahrenswert: Feststellung und Anfechtung **3.000 EUR**, sonst 1.000 EUR ([§ 47 FamGKG](https://www.gesetze-im-internet.de/famgkg/__47.html)).

### 7. Folgen

- **Unterhalt**: Mit Rückwirkung der Anfechtung entfällt die Unterhaltspflicht des Scheinvaters; sein Regressanspruch gegen den leiblichen Vater geht nach [§ 1607 Abs. 3 BGB](https://www.gesetze-im-internet.de/bgb/__1607.html) über, setzt aber dessen festgestellte Vaterschaft voraus. Ein gesetzlicher Auskunftsanspruch des Scheinvaters gegen die Mutter über den mutmaßlichen Vater ist nicht kodifiziert `[unverifiziert – prüfen]`; der Übergang darf nicht zum Nachteil des Kindes geltend gemacht werden (§ 1607 Abs. 4 BGB).
- **Sorge und Umgang**: Rechte des leiblichen, nicht rechtlichen Vaters auf Umgang und Auskunft (§ 1686a BGB): `/familienrecht:sorgerecht-umgang`.
- **Name, Staatsangehörigkeit, Erbrecht** ändern sich mit der Zuordnung.

## Ausgabeformat

```
ABSTAMMUNG / VATERSCHAFT — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 (Reform 01.04.2026, Anerkennungsmissbrauch 29.07.2026)

I.    Bestehende Vaterschaft        [§ 1592 Nr. 1 / Nr. 2 / Nr. 3 / keine] seit <Datum>
II.   Ziel / Rolle Mandant          [Anerkennung / § 1595a / Feststellung / Anfechtung / Klärung § 1598a]
III.  Anfechtungsberechtigung       <§ 1600 Abs. 1 Nr. …>
      Sozial-familiäre Beziehung:    [ja / nein / < 1 Jahr]  Ausnahme Abs. 3 S. 2 Nr. …: <…>
      Kindeswohl-Rückausnahme:       <…>
      Ausschluss Abs. 6:             [Kenntnis / Samenspende / —]
IV.   Frist § 1600b                  Kenntnis <Datum> → Fristende <Datum> · Hemmung: <…>
V.    Verfahren                      Antrag § 171 FamFG · Anfangsverdacht · Gutachten · Wert 3.000 EUR
VI.   Folgen                         Unterhalt / Regress § 1607 Abs. 3 / Umgang / Name

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Zwei-Jahres-Frist versäumt**: läuft ab Kenntnis, auch während einer sozial-familiären Beziehung.
- **Altes Recht angewendet**: Anfechtung des leiblichen Vaters bei sozial-familiärer Beziehung seit 01.04.2026 nicht mehr generell ausgeschlossen.
- **§ 1595a BGB übersehen**: bei Einvernehmen Anerkennung ohne Gerichtsverfahren möglich.
- **Kindeswohl-Rückausnahme nicht geprüft** (§ 1600 Abs. 3 S. 3 BGB).
- **Anfangsverdacht nicht dargelegt**: Antrag unschlüssig (§ 171 Abs. 2 FamFG).
- **Heimlicher DNA-Test als Beweis angeboten**: stattdessen § 1598a BGB.
- **Zustimmung der Ausländerbehörde vergessen** (§ 1598 Abs. 1 S. 2 BGB seit 29.07.2026).
- **Anfechtung trotz Samenspende mit Einwilligung** (§ 1600 Abs. 6 BGB).

## Quellen

### Statute

- [§ 1592 BGB](https://www.gesetze-im-internet.de/bgb/__1592.html), [§ 1594 BGB](https://www.gesetze-im-internet.de/bgb/__1594.html), [§ 1595a BGB](https://www.gesetze-im-internet.de/bgb/__1595a.html), [§ 1597 BGB](https://www.gesetze-im-internet.de/bgb/__1597.html), [§ 1598 BGB](https://www.gesetze-im-internet.de/bgb/__1598.html), [§ 1598a BGB](https://www.gesetze-im-internet.de/bgb/__1598a.html), [§ 1599 BGB](https://www.gesetze-im-internet.de/bgb/__1599.html)
- [§ 1600 BGB](https://www.gesetze-im-internet.de/bgb/__1600.html), [§ 1600b BGB](https://www.gesetze-im-internet.de/bgb/__1600b.html), [§ 1600d BGB](https://www.gesetze-im-internet.de/bgb/__1600d.html), [§ 1607 BGB](https://www.gesetze-im-internet.de/bgb/__1607.html), [§ 1686a BGB](https://www.gesetze-im-internet.de/bgb/__1686a.html)
- [§§ 169, 171, 182, 185a FamFG](https://www.gesetze-im-internet.de/famfg/__171.html)
- [§ 47 FamGKG](https://www.gesetze-im-internet.de/famgkg/__47.html)

### Gesetzgebung

- Gesetz zur Umsetzung des Urteils des BVerfG zur Vaterschaftsanfechtung v. 29.03.2026, BGBl. 2026 I Nr. 83 (in Kraft 01.04.2026)
- Gesetz zur besseren Verhinderung missbräuchlicher Anerkennungen der Vaterschaft v. 21.07.2026, BGBl. 2026 I Nr. 221 (in Kraft 29.07.2026)

### Rechtsprechung

- BVerfG, Urt. v. 09.04.2024 – 1 BvR 2017/21 (Elternrecht des leiblichen Vaters), [bverfg.de](https://www.bverfg.de/e/rs20240409_1bvr201721.html)

### Kommentare

- Wellenhofer, in: MüKoBGB, 9. Aufl., § 1600 `[unverifiziert – prüfen]`
