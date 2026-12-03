---
name: gewaltschutz
description: "Prüft Schutzanordnungen nach dem Gewaltschutzgesetz: Kontakt- und Näherungsverbote § 1, Wohnungsüberlassung § 2 GewSchG, Eilverfahren § 214 FamFG, Strafbarkeit § 4, Folgen für den Umgang. Use when nach häuslicher Gewalt, Drohung oder Stalking eine gerichtliche Schutzanordnung beantragt werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:gewaltschutz

## Zweck

Gewaltschutz ist Eilrecht. Der Antrag muss am selben Tag stehen, glaubhaft gemacht und so konkret formuliert sein, dass ein Verstoß strafbar ist. Der Skill führt durch Anspruchsgrundlagen, Maßnahmenkatalog, Wohnungsüberlassung mit ihrer Drei-Monats-Frist, Eilverfahren und die Verbindung zu Umgang, Sorge und Ehewohnung.

> **Rechtsstand: Dezember 2026.** Gesetz zur Einführung der elektronischen Aufenthaltsüberwachung und der Täterarbeit im Gewaltschutzgesetz v. 02.07.2026 (BGBl. 2026 I Nr. 198): **§ 1a GewSchG** (elektronische Aufenthaltsüberwachung, „Fußfessel") und die Koordinierungsstellen nach § 1b GewSchG treten erst am **01.07.2027** in Kraft; bereits in Kraft seit 10.07.2026 ist nur die Verordnungsermächtigung der Länder (§ 1b Abs. 3). Begleitänderungen in BGB, FamFG und FamGKG ebenfalls ab 01.07.2027. Bis dahin: keine gerichtliche Fußfessel nach GewSchG.

## Zuerst klären

Am stärksten bestimmen die Art der Tat, die Wohnsituation und die Eilbedürftigkeit das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Tat:** vollendete Verletzung von Körper, Gesundheit, Freiheit oder sexueller Selbstbestimmung (§ 1 Abs. 1), Drohung (§ 1 Abs. 2 Nr. 1), Eindringen oder Nachstellung (§ 1 Abs. 2 Nr. 2); Datum der letzten Tat.
- **Gemeinsamer Haushalt:** auf Dauer angelegt? Eigentum oder Mietvertrag des Täters? Seit wann ist die Tat her (Drei-Monats-Frist des § 2 Abs. 3 Nr. 2)?
- **Kinder:** leben Kinder im Haushalt, besteht eine Umgangsregelung, ist das Kind selbst betroffen (§ 3 Abs. 1 GewSchG verweist dann auf das Sorgerecht)?
- **Beweise:** ärztliche Atteste, Fotos, Nachrichten, Polizeiprotokoll, Zeugen; polizeiliche Wegweisung und deren Dauer.

Hilfreich, aber nicht entscheidend: laufende Scheidungs- oder Unterhaltsverfahren, Aufenthaltsstatus, Waffenbesitz, frühere Anordnungen.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Schutzanordnungen ([§ 1 GewSchG](https://www.gesetze-im-internet.de/gewschg/__1.html))

Voraussetzung: vorsätzliche, widerrechtliche Verletzung (Abs. 1) oder Drohung, Eindringen in die Wohnung, unzumutbare Belästigung durch wiederholtes Nachstellen oder Verfolgen mit Fernkommunikationsmitteln (Abs. 2). Auch bei selbstverschuldetem Rausch (Abs. 3). Keine Ehe und kein gemeinsamer Haushalt erforderlich.

Maßnahmen (Katalog, nicht abschließend), **befristet** und verlängerbar:

1. Betretungsverbot der Wohnung
2. Näherungsverbot im bestimmten Umkreis der Wohnung (Meterangabe)
3. Verbot, bestimmte Orte aufzusuchen (Arbeitsplatz, Schule, Kita)
4. **Kontaktverbot** einschließlich Fernkommunikation (Telefon, Messenger, soziale Netzwerke, über Dritte)
5. Verbot, Zusammentreffen herbeizuführen; Ausnahme für berechtigte Interessen (Umgangsübergaben ausdrücklich regeln)

### 2. Wohnungsüberlassung ([§ 2 GewSchG](https://www.gesetze-im-internet.de/gewschg/__2.html))

- Anspruch bei Tat nach § 1 Abs. 1 und **auf Dauer angelegtem gemeinsamem Haushalt** (Abs. 1); bei bloßer Drohung nur zur Vermeidung einer unbilligen Härte, auch wegen des Kindeswohls (Abs. 6).
- **Befristung**: Ist der Täter allein oder mit einem Dritten Eigentümer oder Mieter, ist die Überlassung auf **höchstens sechs Monate** zu befristen; Verlängerung um höchstens weitere sechs Monate, wenn kein angemessener Ersatzwohnraum zu finden war (Abs. 2). Bei gemeinsamer Berechtigung kann die Befristung länger sein.
- **Ausschluss** (Abs. 3): keine Wiederholungsgefahr (außer bei Unzumutbarkeit wegen Schwere der Tat), **kein schriftliches Verlangen binnen drei Monaten nach der Tat**, besonders schwerwiegende Belange des Täters.
- Wohlverhaltenspflicht des Täters (Abs. 4), Nutzungsvergütung nach Billigkeit (Abs. 5).
- Zwischen Ehegatten konkurriert [§ 1361b Abs. 2 BGB](https://www.gesetze-im-internet.de/bgb/__1361b.html) (Regelzuweisung der gesamten Wohnung, keine Sechs-Monats-Befristung): `/familienrecht:ehewohnung-haushalt-trennung`.

Drei-Monats-Frist berechnen: `python -m scripts.legal_calc.cli frist --ereignis <Tattag> --menge 3 --einheit monate`.

### 3. Eilverfahren (§§ 210 ff. FamFG)

- Zuständig: **Familiengericht** (Gewaltschutzsache, [§ 210 FamFG](https://www.gesetze-im-internet.de/famfg/__210.html)); örtlich nach Wahl am Tatort, an der gemeinsamen Wohnung oder am gewöhnlichen Aufenthalt des Antragsgegners ([§ 211 FamFG](https://www.gesetze-im-internet.de/famfg/__211.html)). Kein Anwaltszwang.
- **Einstweilige Anordnung** ([§ 214 FamFG](https://www.gesetze-im-internet.de/famfg/__214.html)): dringendes Bedürfnis liegt in der Regel vor, wenn eine Tat nach § 1 GewSchG begangen wurde oder konkret zu erwarten ist. Glaubhaftmachung durch eidesstattliche Versicherung, Atteste, Fotos, Screenshots. Zustellung von Amts wegen, Vollziehung durch den Gerichtsvollzieher.
- **Vergleich**: Das Gericht soll einen Vergleich nach § 214a FamFG bestätigen, damit ein Verstoß strafbar ist.
- **Sofortige Wirksamkeit** und Vollstreckung vor Zustellung anordnen lassen ([§ 216 FamFG](https://www.gesetze-im-internet.de/famfg/__216.html)).
- Jugendamt: in Verfahren nach § 2 GewSchG auf Antrag beteiligt und anzuhören, wenn Kinder im Haushalt leben (§§ 212, 213 FamFG).
- Verfahrenswerte: § 1 GewSchG 3.000 EUR, § 2 GewSchG 4.000 EUR ([§ 49 FamGKG](https://www.gesetze-im-internet.de/famgkg/__49.html)); im Eilverfahren regelmäßig die Hälfte (§ 41 FamGKG). VKH: `/familienrecht:verfahrenskostenhilfe-verfahrenswert`.

### 4. Durchsetzung und Strafbarkeit

- Verstoß gegen eine vollstreckbare Anordnung nach § 1 GewSchG oder einen bestätigten Vergleich: **Freiheitsstrafe bis zu zwei Jahren** oder Geldstrafe ([§ 4 GewSchG](https://www.gesetze-im-internet.de/gewschg/__4.html)). Voraussetzung: konkrete, bestimmte Anordnung, die dem Täter bekannt ist.
- Daneben Ordnungsmittel nach § 96 FamFG i. V. m. § 890 ZPO; bei andauernder Zuwiderhandlung Hinzuziehung eines Gerichtsvollziehers (§ 96 Abs. 1 FamFG); mehrfache Einweisung in den Besitz bei Wohnungsregelungen (§ 96 Abs. 2 FamFG).
- Polizeirecht parallel: Wegweisung und Rückkehrverbot nach Landesrecht überbrücken die Zeit bis zur Gerichtsentscheidung.

### 5. Folgen für Kinder, Sorge und Umgang

- Ist das Kind selbst verletzt und der Täter sorgeberechtigt, greift nicht das GewSchG, sondern § 1666 BGB (§ 3 Abs. 1 GewSchG).
- Gewalt gegen den anderen Elternteil ist bei Umgang und Sorge zu berücksichtigen; Umgang begleitet oder ausgeschlossen (§ 1684 Abs. 4 BGB). Kontaktverbot und Umgangsregelung aufeinander abstimmen (Übergabe über Dritte): `/familienrecht:sorgerecht-umgang`.
- Ab 01.07.2027: elektronische Aufenthaltsüberwachung (§ 1a GewSchG) und Täterarbeit nach dem Gesetz v. 02.07.2026; Einzelheiten vor Anwendung am Gesetzestext prüfen, bis dahin nicht anwendbar.

## Ausgabeformat

```
GEWALTSCHUTZANTRAG — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 (§ 1a GewSchG erst ab 01.07.2027)

I.    Tat                            [§ 1 Abs. 1 / Abs. 2 Nr. 1 / Nr. 2a / Nr. 2b] · letzte Tat am <Datum>
II.   Glaubhaftmachung               <eV, Attest, Fotos, Nachrichten, Polizei>
III.  Maßnahmen § 1                  <Betreten / Umkreis … m / Orte / Kontakt / Zusammentreffen> · Befristung bis <Datum>
IV.   Wohnungsüberlassung § 2        gemeinsamer Haushalt [ja / nein] · Täter Eigentümer/Mieter [ja / nein]
      Schriftliches Verlangen:       [erfolgt am … / Frist läuft bis …]
      Befristung:                    <≤ 6 Monate + ≤ 6 Monate> · Alternativ § 1361b Abs. 2 BGB
V.    Verfahren                      Familiengericht <Ort> (§ 211) · eA § 214 · sofortige Wirksamkeit § 216
VI.   Kinder / Umgang                <Abstimmung mit Umgang, Jugendamt, § 1666>
VII.  Strafbarkeit / Durchsetzung    § 4 GewSchG · Polizei · Gerichtsvollzieher

Sofortmaßnahmen: <…>
```

## Risiken / typische Fehler

- **Drei-Monats-Frist versäumt**: Wohnungsüberlassung ausgeschlossen, wenn sie nicht binnen drei Monaten schriftlich vom Täter verlangt wurde (§ 2 Abs. 3 Nr. 2 GewSchG).
- **Anordnung zu unbestimmt** (kein Umkreis, keine Kommunikationswege): Verstoß nicht strafbar, nicht vollstreckbar.
- **Keine Befristung beantragt oder Fristende nicht notiert**: Schutz läuft unbemerkt aus; Verlängerung rechtzeitig beantragen.
- **Kontaktverbot ohne Ausnahme für Umgangsübergaben**: Kollision mit Umgangstitel.
- **Fußfessel nach § 1a GewSchG beantragt**: vor dem 01.07.2027 keine Rechtsgrundlage.
- **Kind als Opfer über GewSchG gegen Elternteil**: falscher Weg, § 3 Abs. 1 GewSchG verweist auf § 1666 BGB.
- **Sofortige Wirksamkeit nicht beantragt**.
- **Vergleich nicht gerichtlich bestätigt** (§ 214a FamFG): Verstoß nicht nach § 4 GewSchG strafbar.

## Quellen

### Statute

- [§ 1 GewSchG](https://www.gesetze-im-internet.de/gewschg/__1.html), [§ 2 GewSchG](https://www.gesetze-im-internet.de/gewschg/__2.html), [§ 3 GewSchG](https://www.gesetze-im-internet.de/gewschg/__3.html), [§ 4 GewSchG](https://www.gesetze-im-internet.de/gewschg/__4.html)
- [§ 1a GewSchG](https://www.gesetze-im-internet.de/gewschg/__1a.html), [§ 1b GewSchG](https://www.gesetze-im-internet.de/gewschg/__1b.html) (ab 01.07.2027; § 1b Abs. 3 seit 10.07.2026)
- [§§ 210, 211, 214, 214a, 216 FamFG](https://www.gesetze-im-internet.de/famfg/__214.html)
- [§ 1361b BGB](https://www.gesetze-im-internet.de/bgb/__1361b.html), [§ 1666 BGB](https://www.gesetze-im-internet.de/bgb/__1666.html), [§ 1684 BGB](https://www.gesetze-im-internet.de/bgb/__1684.html)
- [§ 49 FamGKG](https://www.gesetze-im-internet.de/famgkg/__49.html), [§ 41 FamGKG](https://www.gesetze-im-internet.de/famgkg/__41.html)

### Gesetzgebung

- Gesetz zur Einführung der elektronischen Aufenthaltsüberwachung und der Täterarbeit im Gewaltschutzgesetz v. 02.07.2026, BGBl. 2026 I Nr. 198 (Inkrafttreten im Wesentlichen 01.07.2027, Art. 10 Abs. 2)

### Kommentare

- Cirullies, Gewaltschutzgesetz `[unverifiziert – prüfen]`
- Schwab, Familienrecht, 32. Aufl. 2024
