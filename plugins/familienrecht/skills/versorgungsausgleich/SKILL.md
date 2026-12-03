---
name: versorgungsausgleich
description: "Prüft den Versorgungsausgleich nach VersAusglG: Ehezeit § 3, interne und externe Teilung §§ 10, 14, Geringfügigkeit § 18, Vereinbarungen §§ 6–8, Härte § 27, Abänderung § 225 FamFG. Use when Rentenanrechte bei Scheidung geteilt, eine Auskunft geprüft oder ein Ausschluss vereinbart werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:versorgungsausgleich

## Zweck

Der Versorgungsausgleich ist bei vielen Scheidungen der größte Vermögensposten, läuft aber von Amts wegen und wird deshalb selten geprüft. Fehler stecken in den Auskünften der Versorgungsträger, in übersehenen Anrechten, in der Wahl zwischen interner und externer Teilung und in Vereinbarungen, die der Inhaltskontrolle nicht standhalten. Der Skill prüft Ehezeit, Anrechte, Ausgleichsform, Ausnahmen und die spätere Abänderung.

> **Rechtsstand: Dezember 2026.** Geltend: VersAusglG in der Fassung ohne die Reform 2026. **Anhängig, nicht geltend:** Regierungsentwurf eines Gesetzes zur Änderung des Versorgungsausgleichsrechts, BT-Drs. 21/6510 v. 15.06.2026 (schuldrechtlicher Ausgleich für übergangene Anrechte, Einbeziehung von Kapitalzusagen beherrschender Gesellschafter-Geschäftsführer, Änderung der Geringfügigkeit, frühere Abänderungsanträge). Ein Gesetzesbeschluss war am 03.12.2026 nicht nachweisbar; Status vor Verwendung prüfen.

## Zuerst klären

Am stärksten bestimmen Ehezeit, vollständige Liste der Anrechte und eine etwaige Vereinbarung das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Heiratsdatum und Zustellung des Scheidungsantrags:** bestimmen die Ehezeit (§ 3 Abs. 1) und ob die Kurzehe-Regel (§ 3 Abs. 3) greift.
- **Alle Anrechte beider Ehegatten:** gesetzliche Rente, Beamtenversorgung, berufsständische Versorgung, Betriebsrenten (auch Direktzusagen, Unterstützungskassen), Riester/Rürup, private Rentenversicherungen, Auslandsanrechte.
- **Ehevertrag oder Scheidungsfolgenvereinbarung:** schließt den Ausgleich ganz oder teilweise aus, wenn er §§ 6–8 VersAusglG standhält.
- **Rentennähe und Gesundheit:** Rentenbezug, Erwerbsminderung, Lebenserwartung; relevant für §§ 19, 27, 37 VersAusglG.

Hilfreich, aber nicht entscheidend: Fragebogen V 10, Versicherungsverlauf, Auskünfte der Versorgungsträger mit Ehezeitanteil und Ausgleichswert.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Ehezeit und Kurzehe ([§ 3 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__3.html))

- Ehezeit: erster Tag des Heiratsmonats bis letzter Tag des Monats **vor Zustellung des Scheidungsantrags**.
- **Kurze Ehe**: Bei einer Ehezeit von **bis zu drei Jahren** findet ein Versorgungsausgleich nur auf **Antrag** eines Ehegatten statt (§ 3 Abs. 3).
- Bewertungsstichtag ist das Ende der Ehezeit; nachträgliche Änderungen mit Rückwirkung auf den Ehezeitanteil sind zu berücksichtigen (§ 5 Abs. 2).

### 2. Halbteilung der Anrechte ([§§ 1, 2 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__1.html))

Jedes in der Ehezeit erworbene Anrecht wird **einzeln** hälftig geteilt (Ausgleichswert = Hälfte des Ehezeitanteils), nicht saldiert. Auszugleichen sind Anrechte, die durch Arbeit oder Vermögen geschaffen wurden, der Absicherung im Alter oder bei Invalidität dienen und auf eine **Rente** gerichtet sind; betriebliche Anrechte und Anrechte nach dem Altersvorsorgeverträge-Zertifizierungsgesetz auch als Kapitalleistung (§ 2 Abs. 2). Private Kapitallebensversicherungen ohne Rentenoption fallen dagegen in den Zugewinn.

Der Versorgungsträger berechnet Ehezeitanteil und Ausgleichswert in seiner Bezugsgröße (Entgeltpunkte, Rentenbetrag, Kapitalwert) und gibt den **korrespondierenden Kapitalwert** an (§§ 5, 47 VersAusglG). Jede Auskunft prüfen: Ehezeit richtig, alle Zeiten erfasst, Kosten der Teilung angemessen (§ 13).

### 3. Ausgleichsform ([§ 9 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__9.html))

| Form | Norm | Wann |
|---|---|---|
| **Interne Teilung** | [§ 10](https://www.gesetze-im-internet.de/versausglg/__10.html) | Regelfall: Anrecht für den Berechtigten beim selben Versorgungsträger |
| **Externe Teilung** | [§ 14](https://www.gesetze-im-internet.de/versausglg/__14.html) | Vereinbarung von Berechtigtem und Versorgungsträger oder Verlangen des Versorgungsträgers bis 2 % (Rentenbetrag) bzw. 240 % (Kapitalwert) der monatlichen Bezugsgröße nach § 18 Abs. 1 SGB IV; Zielversorgung nach § 15 wählbar |
| Externe Teilung Direktzusage / Unterstützungskasse | [§ 17](https://www.gesetze-im-internet.de/versausglg/__17.html) | bis zur Beitragsbemessungsgrenze der allgemeinen Rentenversicherung |
| **Ausgleich nach der Scheidung** (schuldrechtlich) | [§§ 20 ff.](https://www.gesetze-im-internet.de/versausglg/__20.html) | fehlende Ausgleichsreife (§ 19), Vorbehalt durch Vereinbarung |

Die Begrenzung des § 17 VersAusglG ist mit dem Grundgesetz vereinbar, wenn das Gericht den Ausgleichswert so festsetzt, dass die ausgleichsberechtigte Person keine unangemessene Einbuße erleidet (BVerfG, Urt. v. 26.05.2020 – [1 BvL 5/18](https://www.bverfg.de/e/ls20200526_1bvl000518.html), Fußnote zu § 17 VersAusglG auf [gesetze-im-internet.de](https://www.gesetze-im-internet.de/versausglg/__17.html)).

### 4. Ausnahmen

- **Geringfügigkeit** ([§ 18 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__18.html)): Beiderseitige Anrechte gleicher Art mit geringer Differenz und einzelne Anrechte mit geringem Ausgleichswert sollen nicht ausgeglichen werden. Gering: höchstens 1 % (Rentenbetrag) bzw. 120 % (Kapitalwert) der monatlichen Bezugsgröße am Ende der Ehezeit. Soll-Vorschrift: bei Splitteranrechten mit Gewicht für den Berechtigten Ausgleich beantragen.
- **Fehlende Ausgleichsreife** ([§ 19](https://www.gesetze-im-internet.de/versausglg/__19.html)): verfallbare Betriebsrenten, Auslandsanrechte, unwirtschaftlicher Ausgleich; ggf. Sperre für inländische Anrechte (§ 19 Abs. 3).
- **Grobe Unbilligkeit** ([§ 27](https://www.gesetze-im-internet.de/versausglg/__27.html)): nur ausnahmsweise, wenn die gesamten Umstände eine Abweichung von der Halbteilung rechtfertigen (z. B. lange Trennung mit wirtschaftlicher Verselbständigung, gravierendes Fehlverhalten, krasses Versorgungsgefälle zulasten des Pflichtigen).

### 5. Vereinbarungen ([§§ 6–8 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__6.html))

- Ehegatten können den Ausgleich ganz oder teilweise ausschließen, in die Vermögensauseinandersetzung einbeziehen oder dem Ausgleich nach der Scheidung vorbehalten (§ 6 Abs. 1).
- **Form** (§ 7): vor Rechtskraft der Entscheidung notarielle Beurkundung oder gerichtliches Protokoll (§ 127a BGB); im Ehevertrag die Form des § 1410 BGB.
- **Inhalts- und Ausübungskontrolle** (§ 8 Abs. 1): Der Versorgungsausgleich gehört zum Kernbereich der Scheidungsfolgen; ein entschädigungsloser Ausschluss zulasten des Ehegatten, der wegen Kinderbetreuung keine eigene Versorgung aufbauen konnte, ist angreifbar (Prüfung: `/familienrecht:ehevertrag-scheidungsfolgen`).
- Bei wirksamer Vereinbarung ist das Gericht gebunden (§ 6 Abs. 2) und stellt in der Beschlussformel fest, dass insoweit kein Ausgleich stattfindet (§ 224 Abs. 3 FamFG).

### 6. Verfahren und Kosten

- Versorgungsausgleich ist Folgesache **von Amts wegen** im Verbund ([§ 137 Abs. 2 S. 2 FamFG](https://www.gesetze-im-internet.de/famfg/__137.html)), außer bei Kurzehe ohne Antrag.
- Entscheidung wird erst mit **Rechtskraft** wirksam und ist zu begründen ([§ 224 FamFG](https://www.gesetze-im-internet.de/famfg/__224.html)); Beschwerde prüft die Auskunft des Versorgungsträgers mit.
- Verfahrenswert: je Anrecht 10 % des Dreimonats-Nettoeinkommens beider Ehegatten, mindestens 1.000 EUR insgesamt ([§ 50 FamGKG](https://www.gesetze-im-internet.de/famgkg/__50.html)).

### 7. Nach der Scheidung

- **Abänderung** des Wertausgleichs nur für Regelsicherungssysteme (§ 32 VersAusglG) und bei wesentlicher Wertänderung ([§ 225 FamFG](https://www.gesetze-im-internet.de/famfg/__225.html)); Antrag frühestens zwölf Monate vor dem voraussichtlichen Leistungsbeginn ([§ 226 FamFG](https://www.gesetze-im-internet.de/famfg/__226.html)). Die Reform (BT-Drs. 21/6510) will diesen Zeitpunkt vorverlegen.
- **Anpassung wegen Unterhalt oder Tod** (§§ 33, 37 VersAusglG): Kürzung ausgesetzt, solange gesetzlicher Unterhalt geschuldet wird; Rückgängigmachung, wenn der Ausgleichsberechtigte stirbt und die Leistungen höchstens 36 Monate bezogen hat.
- **Übergangene Anrechte**: nach geltendem Recht nach Rechtskraft grundsätzlich nicht mehr ausgleichbar; deshalb alle Anrechte vor der Entscheidung vollständig erfassen.

## Ausgabeformat

```
VERSORGUNGSAUSGLEICH — <Mandat> — <Datum>
Rechtsstand: Dezember 2026 (Reform BT-Drs. 21/6510: Entwurf, nicht geltend)

I.    Ehezeit                       <01.MM.JJJJ – letzter Tag vor Zustellung>  Kurzehe § 3 Abs. 3: [ja / nein]
II.   Anrechte
      Nr. | Ehegatte | Träger | Art | Ehezeitanteil | Ausgleichswert | korresp. Kapitalwert | Teilung
      1   | …        | DRV    | gesetzl. RV | … EP | … EP | … EUR | intern § 10
III.  Ausgleichsform je Anrecht     [intern / extern § 14 / § 17 / schuldrechtlich §§ 20 ff.]
IV.   Ausnahmen
      Geringfügigkeit § 18:          <…>
      Ausgleichsreife § 19:          <…>
      Grobe Unbilligkeit § 27:       <…>
V.    Vereinbarung §§ 6–8           [keine / wirksam / angreifbar: Inhaltskontrolle]
VI.   Prüfung der Auskünfte         <Fehler, fehlende Anrechte, Teilungskosten>
VII.  Verfahrenswert § 50 FamGKG    <EUR>
VIII. Spätere Abänderung / Anpassung  <§§ 225, 226 FamFG; §§ 33, 37 VersAusglG>

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Anrecht übersehen** (Betriebsrente, Ausland, Riester): nach Rechtskraft nach geltendem Recht kaum noch korrigierbar.
- **Auskunft ungeprüft übernommen**: falsche Ehezeit, fehlende Zeiten, überhöhte Teilungskosten.
- **Saldierung statt Einzelteilung**: jedes Anrecht wird für sich geteilt.
- **Kurzehe-Antrag vergessen**: bis drei Jahre Ehezeit kein Ausgleich ohne Antrag.
- **Geringfügigkeit schematisch angewandt**: § 18 ist Soll-Vorschrift.
- **Ausschluss ohne Kompensation vereinbart**: Inhaltskontrolle nach § 8 VersAusglG; Form nach § 7 VersAusglG.
- **Reform als geltendes Recht behandelt**: BT-Drs. 21/6510 war am 03.12.2026 nicht verkündet.
- **Anpassung nach Tod des Berechtigten nicht beantragt** (§ 37 VersAusglG).

## Quellen

### Statute

- [§ 1 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__1.html), [§ 2 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__2.html), [§ 3 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__3.html), [§ 5 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__5.html)
- [§§ 6–8 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__8.html) (Vereinbarungen)
- [§ 9 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__9.html), [§ 10 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__10.html), [§ 14 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__14.html), [§ 17 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__17.html)
- [§ 18 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__18.html), [§ 19 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__19.html), [§ 27 VersAusglG](https://www.gesetze-im-internet.de/versausglg/__27.html)
- [§§ 137, 224–227 FamFG](https://www.gesetze-im-internet.de/famfg/__225.html)
- [§ 50 FamGKG](https://www.gesetze-im-internet.de/famgkg/__50.html)

### Gesetzgebung

- Gesetzentwurf der Bundesregierung zur Änderung des Versorgungsausgleichsrechts, BT-Drs. 21/6510, [dserver.bundestag.de](https://dserver.bundestag.de/btd/21/065/2106510.pdf); hib 496/2026 v. 18.06.2026 (Entwurf)

### Rechtsprechung

- BVerfG, Urt. v. 26.05.2020 – [1 BvL 5/18](https://www.bverfg.de/e/ls20200526_1bvl000518.html) (§ 17 VersAusglG verfassungskonform auszulegen), Nachweis in der Fußnote zu § 17 VersAusglG auf gesetze-im-internet.de

### Kommentare

- Borth, Versorgungsausgleich in anwaltlicher und familiengerichtlicher Praxis
- Ruland, Versorgungsausgleich
