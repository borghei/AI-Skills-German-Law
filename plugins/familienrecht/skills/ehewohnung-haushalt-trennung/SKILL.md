---
name: ehewohnung-haushalt-trennung
description: "Regelt Ehewohnung und Haushalt bei Trennung und Scheidung: Zuweisung § 1361b, Haushaltsgegenstände § 1361a, endgültige Regelung §§ 1568a, 1568b BGB, Nutzungsentschädigung, Verfahren §§ 200 ff. FamFG. Use when Ehegatten nach der Trennung über die Wohnung, das Familienheim oder Hausrat streiten."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /familienrecht:ehewohnung-haushalt-trennung

## Zweck

Die Trennung beginnt meist mit der Frage, wer in der Wohnung bleibt. Wer vorschnell auszieht, verliert nach sechs Monaten sein Nutzungsrecht; wer bleibt, schuldet unter Umständen Nutzungsentschädigung; wer die Mietvertragsfrage nicht binnen eines Jahres nach der Scheidung rechtshängig macht, verliert den Anspruch auf Eintritt in den Mietvertrag. Der Skill trennt vorläufige Regelungen während des Getrenntlebens von der endgültigen Regelung bei Scheidung.

> **Rechtsstand: Dezember 2026.** §§ 1361a, 1361b, 1568a, 1568b BGB unverändert. Gewalt in der Wohnung: Wohnungsüberlassung auch nach § 2 GewSchG (`/familienrecht:gewaltschutz`); ab 01.07.2027 zusätzlich elektronische Aufenthaltsüberwachung nach § 1a GewSchG.

## Zuerst klären

Am stärksten bestimmen Getrenntleben oder Scheidung, die Eigentums- oder Mietlage und Gewalt in der Wohnung das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Phase:** Getrenntleben (§§ 1361a, 1361b BGB, vorläufig) oder anlässlich der Scheidung (§§ 1568a, 1568b BGB, endgültig).
- **Rechtsverhältnis an der Wohnung:** Alleineigentum, Miteigentum, gemeinsamer oder alleiniger Mietvertrag, Dienstwohnung.
- **Auszug und Rückkehrabsicht:** Datum des Auszugs; bekundete Rückkehrabsicht innerhalb von sechs Monaten (§ 1361b Abs. 4 BGB).
- **Gewalt, Drohungen, Kinder im Haushalt:** begründen die unbillige Härte und in der Regel die Zuweisung der gesamten Wohnung.

Hilfreich, aber nicht entscheidend: Lasten der Wohnung (Kredit, Miete, Nebenkosten), Liste der Haushaltsgegenstände mit Eigentumslage, Wohnungsmarkt, Einkommen.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Phase und Anspruchsgrundlage

| Phase | Wohnung | Haushalt | Wirkung |
|---|---|---|---|
| Getrenntleben (§ 1567 BGB, auch innerhalb der Wohnung) | [§ 1361b BGB](https://www.gesetze-im-internet.de/bgb/__1361b.html) | [§ 1361a BGB](https://www.gesetze-im-internet.de/bgb/__1361a.html) | vorläufige Nutzungsregelung, Eigentum unberührt |
| Scheidung | [§ 1568a BGB](https://www.gesetze-im-internet.de/bgb/__1568a.html) | [§ 1568b BGB](https://www.gesetze-im-internet.de/bgb/__1568b.html) | endgültige Regelung, Mietvertrag, Übereignung |
| Gewalt (auch ohne Ehe) | § 2 GewSchG | – | befristete Überlassung |

### 2. Wohnungszuweisung bei Getrenntleben (§ 1361b BGB)

- Anspruch auf Überlassung der Wohnung oder eines Teils, soweit dies unter Berücksichtigung der Belange des anderen **notwendig ist, um eine unbillige Härte zu vermeiden** (Abs. 1). Eine unbillige Härte kann auch in einer Beeinträchtigung des **Wohls im Haushalt lebender Kinder** liegen.
- Eigentum, Erbbaurecht oder Nießbrauch des anderen Ehegatten sind **besonders zu berücksichtigen** (Abs. 1 S. 3), sperren die Zuweisung aber nicht.
- **Gewalt oder Drohung** (Abs. 2): in der Regel ist die **gesamte Wohnung** zu überlassen; ausgeschlossen nur, wenn keine weiteren Verletzungen zu besorgen sind und das Zusammenleben trotz Schwere der Tat zumutbar ist.
- **Wohlverhaltenspflicht und Nutzungsvergütung** (Abs. 3): der weichende Ehegatte hat alles zu unterlassen, was die Nutzung vereitelt; er kann eine Vergütung verlangen, soweit dies der Billigkeit entspricht. Bei der Unterhaltsberechnung bereits berücksichtigter Wohnwert schließt eine doppelte Vergütung aus.
- **Sechs-Monats-Vermutung** (Abs. 4): Wer ausgezogen ist und binnen sechs Monaten keine ernstliche Rückkehrabsicht **bekundet**, hat das alleinige Nutzungsrecht unwiderleglich überlassen. Rückkehrabsicht deshalb nachweisbar (schriftlich) erklären. Frist berechnen: `python -m scripts.legal_calc.cli frist --ereignis <Auszug> --menge 6 --einheit monate`.

### 3. Haushaltsgegenstände bei Getrenntleben (§ 1361a BGB)

- Eigene Gegenstände kann jeder herausverlangen, muss sie aber dem anderen zum Gebrauch überlassen, soweit dieser sie für einen abgesonderten Haushalt benötigt und es der Billigkeit entspricht.
- Gemeinsame Gegenstände werden nach Billigkeit verteilt; Eigentum bleibt unberührt, Vergütung möglich.
- Haushaltsgegenstände sind alle zum gemeinsamen Haushalt bestimmten Gegenstände, auch das Familienauto bei überwiegend familiärer Nutzung; Gegenstände des persönlichen Gebrauchs und Wertanlagen nicht.

### 4. Endgültige Regelung bei Scheidung

**Ehewohnung** ([§ 1568a BGB](https://www.gesetze-im-internet.de/bgb/__1568a.html)):

- Überlassung an den Ehegatten, der unter Berücksichtigung des Kindeswohls und der Lebensverhältnisse **stärker auf die Wohnung angewiesen** ist oder wenn es aus anderen Gründen der Billigkeit entspricht (Abs. 1).
- Steht die Wohnung im Eigentum des anderen, nur zur Vermeidung einer **unbilligen Härte** (Abs. 2).
- **Mietwohnung**: Der berechtigte Ehegatte tritt mit Zugang der Mitteilung an den Vermieter bzw. mit Rechtskraft der Entscheidung an die Stelle des anderen in das Mietverhältnis ein oder setzt es allein fort (Abs. 3).
- Besteht kein Mietverhältnis, kann ein Mietverhältnis zu ortsüblichen Bedingungen begründet werden (Abs. 5).
- **Ausschlussfrist** (Abs. 6): Der Anspruch auf Eintritt in das Mietverhältnis oder seine Begründung **erlischt ein Jahr nach Rechtskraft der Scheidung**, wenn er nicht vorher rechtshängig gemacht ist.

**Haushaltsgegenstände** ([§ 1568b BGB](https://www.gesetze-im-internet.de/bgb/__1568b.html)): Überlassung und **Übereignung** gemeinsamer Gegenstände an den stärker angewiesenen Ehegatten gegen angemessene Ausgleichszahlung; während der Ehe angeschaffte Gegenstände gelten als gemeinsames Eigentum, wenn das Alleineigentum nicht feststeht.

### 5. Abgrenzung zu Zugewinn und Gesamtschuld

- Gemeinsame Haushaltsgegenstände, die nach § 1568b BGB verteilt werden, gehören nicht in den Zugewinnausgleich; Haushaltsgegenstände im Alleineigentum und die Immobilie dagegen schon `[unverifiziert – prüfen]` (`/familienrecht:scheidung-zugewinnausgleich`).
- Gemeinsame Kreditraten: Gesamtschuldnerausgleich (§ 426 BGB) neben der Nutzungsvergütung; nach der Trennung ändert sich die bisherige Lastentragung regelmäßig.
- Miteigentum ohne Einigung: notfalls Teilungsversteigerung (§ 180 ZVG), nach der Scheidung ohne familienrechtliche Sperre; vorher § 1365 BGB beachten.

### 6. Verfahren (§§ 200 ff. FamFG)

- Ehewohnungs- und Haushaltssachen ([§ 200 FamFG](https://www.gesetze-im-internet.de/famfg/__200.html)); Einleitung durch **Antrag** eines Ehegatten (§ 203 FamFG), in Haushaltssachen mit Liste der begehrten Gegenstände.
- Jugendamt anhören, wenn Kinder im Haushalt leben (§ 205 FamFG); Vermieter beteiligen (§ 204 FamFG).
- **Einstweilige Anordnung** bei Dringlichkeit (§§ 49 ff. FamFG).
- Endentscheidung wird mit **Rechtskraft** wirksam; das Gericht soll in Ehewohnungssachen nach § 1361b BGB die sofortige Wirksamkeit anordnen (§ 209 Abs. 2 FamFG). Anordnungen zur Durchführung (Räumungsfrist, Herausgabe) mit treffen (§ 209 Abs. 1 FamFG).
- Verfahrenswerte ([§ 48 FamGKG](https://www.gesetze-im-internet.de/famgkg/__48.html)): Ehewohnung 4.000 EUR (§ 1361b) bzw. 5.000 EUR (§ 1568a); Haushalt 2.000 EUR (§ 1361a) bzw. 3.000 EUR (§ 1568b).

## Ausgabeformat

```
EHEWOHNUNG / HAUSHALT — <Mandat> — <Datum>
Rechtsstand: Dezember 2026

I.    Phase                          [Getrenntleben § 1361a/b / Scheidung § 1568a/b]
II.   Wohnung
      Rechtsverhältnis:              [Eigentum … / Miete … / Dienstwohnung]
      Unbillige Härte / Gewalt:      <Tatsachen, Kinder>
      Antrag:                        [ganze Wohnung / Teil / Vergütung]
      Sechs-Monats-Vermutung:        Auszug <Datum> · Rückkehrabsicht bekundet: [ja / nein] · Frist bis <Datum>
      Mietvertrag (§ 1568a Abs. 3/5): <…>  Ausschlussfrist (Abs. 6) bis <Datum>
III.  Haushaltsgegenstände
      Gegenstand | Eigentum | begehrt von | Billigkeit | Ausgleichszahlung
IV.   Nutzungsvergütung / Lasten     <EUR, Verhältnis zum Unterhalt, Gesamtschuld>
V.    Verfahren                      [Hauptsache / einstweilige Anordnung] · Verfahrenswert § 48 FamGKG
VI.   Risiken                        <…>

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Auszug ohne bekundete Rückkehrabsicht**: nach sechs Monaten unwiderleglich vermutete Überlassung (§ 1361b Abs. 4 BGB).
- **Jahresfrist des § 1568a Abs. 6 BGB versäumt**: Anspruch auf Eintritt in den Mietvertrag erlischt.
- **Nutzungsvergütung doppelt verlangt**, obwohl der Wohnwert schon im Unterhalt berücksichtigt ist.
- **Eigentum als Ausschlussgrund behandelt**: es ist nur besonders zu berücksichtigen (§ 1361b Abs. 1 S. 3 BGB).
- **Gewalt nicht vorgetragen**: verschenkt die Regelvermutung der Zuweisung der gesamten Wohnung (§ 1361b Abs. 2 BGB).
- **Sofortige Wirksamkeit nicht beantragt**: ohne Anordnung wirkt die Entscheidung erst mit Rechtskraft.
- **Hausrat im Zugewinn doppelt erfasst** oder Alleineigentum fälschlich nach § 1568b BGB verteilt.

## Quellen

### Statute

- [§ 1361a BGB](https://www.gesetze-im-internet.de/bgb/__1361a.html), [§ 1361b BGB](https://www.gesetze-im-internet.de/bgb/__1361b.html), [§ 1567 BGB](https://www.gesetze-im-internet.de/bgb/__1567.html)
- [§ 1568a BGB](https://www.gesetze-im-internet.de/bgb/__1568a.html), [§ 1568b BGB](https://www.gesetze-im-internet.de/bgb/__1568b.html)
- [§ 2 GewSchG](https://www.gesetze-im-internet.de/gewschg/__2.html)
- [§§ 200–209 FamFG](https://www.gesetze-im-internet.de/famfg/__200.html)
- [§ 48 FamGKG](https://www.gesetze-im-internet.de/famgkg/__48.html)

### Kommentare

- Götz / Brudermüller, Die gemeinsame Wohnung `[unverifiziert – prüfen]`
- Schwab, Familienrecht, 32. Aufl. 2024
