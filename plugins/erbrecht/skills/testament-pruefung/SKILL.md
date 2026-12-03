---
name: testament-pruefung
description: "Prüft ein Testament auf Formwirksamkeit (§ 2247 eigenhändig, § 2232 notariell), Testierfähigkeit § 2229, Auslegung §§ 133, 2084, Anfechtung §§ 2078 ff. BGB und Pflichtteilsfolgen. Use when ein Testament auf Wirksamkeit, Auslegung, Anfechtbarkeit oder Pflichtteilsfolgen geprüft werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:testament-pruefung

## Zweck

Ein Testament entscheidet über große Vermögen und besteht oft aus einem Blatt Papier. Angriffspunkte sind Formfehler, Testierunfähigkeit, Auslegungsstreit und Anfechtung; die Gegenseite verteidigt mit dem Wortlaut und der Vermutung der Testierfähigkeit. Der Skill prüft formelle und materielle Wirksamkeit und zeigt, welche Ansprüche bei Wirksamkeit bleiben (Pflichtteil).

> **Rechtsstand: Dezember 2026.** Das Gesetz zur Einführung einer elektronischen Präsenzbeurkundung vom 10.12.2025 (BGBl. 2025 I Nr. 320) hat zum 29.12.2025 u. a. die Nottestamente (§§ 2249, 2250 BGB) angepasst; das eigenhändige Testament bleibt an die Handschrift gebunden. Gestaltung neuer Testamente: `/erbrecht:testamentsgestaltung-berliner-testament`.

## Zuerst klären

Am stärksten bestimmen Testamentsform und der Gesundheitszustand bei Errichtung das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Testamentstyp und Original:** eigenhändig, notariell, gemeinschaftlich oder Erbvertrag; liegt das Original vor (Kopie genügt nur mit Nachweis der Errichtung).
- **Errichtungsdatum und frühere oder spätere Verfügungen:** Widerruf, Bindung durch gemeinschaftliches Testament oder Erbvertrag.
- **Medizinische Lage bei Errichtung:** Diagnosen, Behandlungsunterlagen, Zeugen; Grundlage jeder Testierunfähigkeitsprüfung.
- **Kenntnisdatum des Anfechtenden:** Jahresfrist des § 2082 BGB.

Hilfreich, aber nicht entscheidend: Lebensumstände und Beziehungen des Erblassers (Auslegung), Pflichtteilsberechtigte, Eröffnungsprotokoll des Nachlassgerichts.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Testamentstyp

| Typ | Form | Norm |
|---|---|---|
| Eigenhändig | gesamter Text eigenhändig geschrieben und unterschrieben | [§ 2247 BGB](https://www.gesetze-im-internet.de/bgb/__2247.html) |
| Notariell | Erklärung gegenüber dem Notar oder Übergabe einer Schrift | [§ 2232 BGB](https://www.gesetze-im-internet.de/bgb/__2232.html) |
| Gemeinschaftlich (nur Ehegatten) | ein Ehegatte schreibt, der andere unterzeichnet mit | [§§ 2265, 2267 BGB](https://www.gesetze-im-internet.de/bgb/__2267.html) |
| Erbvertrag | notariell bei gleichzeitiger Anwesenheit | [§ 2274 BGB](https://www.gesetze-im-internet.de/bgb/__2274.html), § 2276 BGB |
| Nottestament | Bürgermeister mit zwei Zeugen (§ 2249); drei Zeugen (§ 2250); Seetestament (§ 2251); gilt nur drei Monate (§ 2252) | [§§ 2249–2252 BGB](https://www.gesetze-im-internet.de/bgb/__2249.html) |

### 2. Formelle Wirksamkeit eigenhändiges Testament (§ 2247 BGB)

- **Gesamter Text eigenhändig geschrieben** (kein Computerausdruck, keine fremde Hand, kein Diktat). Ein maschinenschriftlicher Text mit Unterschrift ist formnichtig.
- **Unterschrift** soll Vor- und Familiennamen enthalten; eine andere Unterzeichnung genügt, wenn sie Urheberschaft und Ernstlichkeit feststellen lässt (§ 2247 Abs. 3 BGB). Sie muss den Text räumlich abschließen; Nachträge unter der Unterschrift brauchen eine eigene.
- **Zeit und Ort** sollen angegeben werden; fehlen sie, ist das Testament nur bei Zweifeln über die Gültigkeit unwirksam, wenn sich die Zeit nicht anderweit feststellen lässt (§ 2247 Abs. 5 BGB).
- **Minderjährige** und Leseunkundige können nicht eigenhändig testieren (§ 2247 Abs. 4 BGB; § 2233 BGB).

### 3. Testierfähigkeit ([§ 2229 BGB](https://www.gesetze-im-internet.de/bgb/__2229.html))

- Ab **16 Jahren**, ohne Zustimmung des gesetzlichen Vertreters; bis 18 nur notariell (§ 2233 Abs. 1 BGB).
- **Testierunfähig** ist, wer wegen krankhafter Störung der Geistestätigkeit, Geistesschwäche oder Bewusstseinsstörung nicht einsehen kann, was er erklärt, und nicht nach dieser Einsicht handeln kann (§ 2229 Abs. 4 BGB).
- Testierfähigkeit ist der **Regelfall**; die Feststellungslast für die Testierunfähigkeit trägt, wer sich auf sie beruft. Eine Demenzdiagnose allein genügt nicht; maßgeblich ist der Zustand im **Errichtungszeitpunkt**, regelmäßig festgestellt durch ein psychiatrisches Sachverständigengutachten auf Grundlage der Behandlungsunterlagen. Behauptete „lichte Momente" bei feststehender dauerhafter Testierunfähigkeit muss beweisen, wer aus dem Testament Rechte herleitet.
- Prozessual: Einwand im Erbscheinsverfahren (Amtsermittlung, § 26 FamFG) oder im streitigen Verfahren (Erbenfeststellungsklage).

### 4. Auslegung (§§ 133, 2084 BGB)

- Maßgeblich ist der **wirkliche Wille des Erblassers**, nicht der buchstäbliche Wortlaut (§ 133 BGB); Umstände außerhalb der Urkunde sind heranzuziehen.
- Ergänzende Auslegung und Ergebnis müssen in der Urkunde **angedeutet** sein (Andeutungstheorie).
- **§ 2084 BGB**: Bei mehreren möglichen Auslegungen gilt die, mit der die Verfügung Erfolg hat.
- Auslegungsregeln: § 2069 BGB (Abkömmlinge eines weggefallenen Abkömmlings), § 2087 BGB (Erbeinsetzung vs. Vermächtnis bei Zuwendung einzelner Gegenstände), § 2077 BGB (Unwirksamkeit bei Scheidung).

### 5. Wechselwirkung mit Pflichtteil ([§§ 2303 ff. BGB](https://www.gesetze-im-internet.de/bgb/__2303.html))

- Enterbte Abkömmlinge, Eltern und Ehegatten haben den Pflichtteil: die Hälfte des gesetzlichen Erbteils als Geldanspruch.
- Lebzeitige Schenkungen der letzten zehn Jahre lösen die **Pflichtteilsergänzung** nach § 2325 BGB mit Abschmelzung aus (Berechnung: `/erbrecht:pflichtteil-pruefung`).
- Ein **Pflichtteilsverzicht** bedarf der notariellen Beurkundung (§§ 2346 Abs. 2, 2348 BGB). Eine **Pflichtteilsstrafklausel** im gemeinschaftlichen Testament ist dagegen auch eigenhändig wirksam.

### 6. Anfechtung (§§ 2078 ff. BGB)

- **Inhalts- und Motivirrtum** sowie **Drohung** (§ 2078 BGB).
- **Übergehung eines Pflichtteilsberechtigten** (§ 2079 BGB), der bei Errichtung unbekannt war oder erst später pflichtteilsberechtigt wurde (z. B. neue Ehe, Geburt).
- Anfechtungsberechtigt ist, wem die Aufhebung unmittelbar zustatten käme (§ 2080 BGB); Erklärung gegenüber dem **Nachlassgericht** (§ 2081 BGB).
- **Anfechtungsfrist**: ein Jahr ab Kenntnis des Anfechtungsgrundes, ausgeschlossen 30 Jahre nach dem Erbfall ([§ 2082 BGB](https://www.gesetze-im-internet.de/bgb/__2082.html)). Deterministisch: `python -m scripts.legal_calc.cli frist --ereignis <Kenntnis> --menge 1 --einheit jahre`.
- Testierunfähigkeit ist kein Anfechtungsgrund, sondern führt zur Nichtigkeit; beides getrennt prüfen.

### 7. Widerruf und Bindung

- Widerruf durch neues Testament (§ 2254, § 2258 BGB), Vernichtung oder Veränderung in Widerrufsabsicht (§ 2255 BGB, Vermutung bei Vernichtung durch den Erblasser), Rücknahme eines notariellen Testaments aus amtlicher Verwahrung (§ 2256 BGB).
- **Bindung**: wechselbezügliche Verfügungen im gemeinschaftlichen Testament (§§ 2270, 2271 BGB) und vertragsmäßige Verfügungen im Erbvertrag (§ 2289 BGB) machen spätere abweichende Testamente unwirksam.

### 8. Erbschein und Vollzug

Erbscheinsantrag beim Nachlassgericht (§ 2353 BGB, §§ 352 ff. FamFG; Ablauf: `/erbrecht:erbschein-nachlasszeugnis`). Ein notarielles Testament mit Eröffnungsprotokoll ersetzt für das Grundbuch regelmäßig den Erbschein (§ 35 Abs. 1 S. 2 GBO).

## Ausgabeformat

```
TESTAMENT-PRÜFUNG — <Mandat / Az. Nachlassgericht> — <Datum>
Rechtsstand: Dezember 2026

I.    Testamentstyp                  [eigenhändig / notariell / gemeinschaftlich / Erbvertrag]
II.   Formelle Wirksamkeit
      Eigenhändig vollständig:        [✓ / 🔴]
      Unterschrift (§ 2247 Abs. 3):   [✓ / ausreichend / 🔴]
      Datum / Ort:                    [angegeben / fehlend, aber feststellbar]
III.  Testierfähigkeit § 2229
      Anknüpfungstatsachen:           <Diagnosen, Zeitpunkt, Zeugen>
      Beweislage / Gutachten:         <…>
IV.   Auslegung
      Streitige Klauseln:             <…>
      Wille / Andeutung im Text:      <…>
V.    Pflichtteil
      Berechtigte:                    <…>
      Pflichtteilsergänzung § 2325:   [anwendbar / nicht]
VI.   Anfechtung (§§ 2078 ff.)        Grund: <…> · Anfechtungsfrist bis: <Datum>
VII.  Widerruf / Bindung              <…>
VIII. Wirksamkeit insgesamt           [✓ / 🟡 / 🔴]

Empfehlung: <Verteidigung / Anfechtung / Erbscheinsverfahren / Beratung Erblasser>
```

## Risiken / typische Fehler

- **Maschinenschriftliches „eigenhändiges" Testament**: formnichtig.
- **Unterschrift nur mit Initialen oder Kosenamen**: wirksam nur, wenn Urheberschaft und Ernstlichkeit feststehen; Streitrisiko.
- **Testierfähigkeit aus Diagnose allein verneint**: entscheidend ist der Zustand bei Errichtung; ohne belastbare Anknüpfungstatsachen bleibt es bei der Vermutung der Testierfähigkeit.
- **Anfechtungsfrist § 2082 BGB übersehen**: ein Jahr ab Kenntnis.
- **Anfechtung gegenüber dem falschen Adressaten** erklärt: Nachlassgericht, nicht der Begünstigte (§ 2081 BGB).
- **Pflichtteilsergänzung § 2325 außer Acht**: Schenkungen der letzten zehn Jahre.
- **Bindung durch gemeinschaftliches Testament oder Erbvertrag übersehen**: das spätere Testament ist insoweit unwirksam.
- **Auslegung gegen den Erblasserwillen**: § 133 BGB vor Wortlaut.

## Quellen

### Statute

- [§§ 2229, 2232, 2233, 2247 BGB](https://www.gesetze-im-internet.de/bgb/__2247.html) (Testierfähigkeit, Formen)
- [§§ 2249–2252 BGB](https://www.gesetze-im-internet.de/bgb/__2249.html) (Nottestamente)
- [§§ 2253–2258 BGB](https://www.gesetze-im-internet.de/bgb/__2253.html) (Widerruf)
- [§§ 2078, 2079, 2080, 2081, 2082, 2084 BGB](https://www.gesetze-im-internet.de/bgb/__2078.html) (Anfechtung, Auslegung)
- [§§ 2265–2271 BGB](https://www.gesetze-im-internet.de/bgb/__2270.html), [§§ 2274 ff. BGB](https://www.gesetze-im-internet.de/bgb/__2274.html) (gemeinschaftliches Testament, Erbvertrag)
- [§§ 2303, 2325 BGB](https://www.gesetze-im-internet.de/bgb/__2303.html) (Pflichtteil)
- [§ 2353 BGB](https://www.gesetze-im-internet.de/bgb/__2353.html), [§§ 352 ff. FamFG](https://www.gesetze-im-internet.de/famfg/__352.html) (Erbschein)
- [§ 35 GBO](https://www.gesetze-im-internet.de/gbo/__35.html) (Nachweis der Erbfolge im Grundbuch)

### Kommentare

- Leipold, in: MüKoBGB, 9. Aufl. 2023, § 2247 Rn. 1 ff.
- Sticherling, in: Burandt / Rojahn, Erbrecht, 4. Aufl. 2023
- Damrau / Tanck, Praxiskommentar Erbrecht
