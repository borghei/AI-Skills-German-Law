---
name: erbschein-nachlasszeugnis
description: "Bereitet Erbscheinsantrag und Europäisches Nachlasszeugnis vor: Angaben § 352 FamFG, gemeinschaftlicher Erbschein § 352a, Streit § 352e, Einziehung § 2361 BGB, Alternativen § 35 GBO, Kosten § 40 GNotKG. Use when Erben ihr Erbrecht gegenüber Grundbuchamt, Bank oder Behörden nachweisen müssen."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:erbschein-nachlasszeugnis

## Zweck

Nicht jeder Erbfall braucht einen Erbschein: Ein notarielles Testament mit Eröffnungsniederschrift genügt oft dem Grundbuchamt, und Banken dürfen einen Erbschein nicht ohne Weiteres verlangen. Wo er nötig ist, hängt die Dauer am vollständigen Antrag. Der Skill prüft, ob ein Erbschein oder ein Europäisches Nachlasszeugnis (ENZ) gebraucht wird, stellt den Antrag mit allen Pflichtangaben zusammen und zeigt den Weg bei streitigem Erbrecht und bei unrichtigen Erbscheinen.

> **Rechtsstand: Dezember 2026.** §§ 2353 ff. BGB, §§ 352 ff. FamFG unverändert. Eidesstattliche Versicherung zur Niederschrift des Nachlassgerichts oder eines Notars (§ 352 Abs. 3 FamFG); seit 29.12.2025 sind bestimmte notarielle Beurkundungen auch als elektronische Präsenzbeurkundung möglich (G v. 10.12.2025, BGBl. 2025 I Nr. 320), Anwendbarkeit auf die eidesstattliche Versicherung im Einzelfall prüfen `[unverifiziert – prüfen]`.

## Zuerst klären

Am stärksten bestimmen der Berufungsgrund, der Verwendungszweck und ob das Erbrecht streitig ist das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Berufungsgrund:** gesetzliche Erbfolge, eigenhändiges oder notarielles Testament, Erbvertrag.
- **Wofür wird der Nachweis gebraucht:** Grundbuchberichtigung, Bank, Handelsregister, Ausland (dann ENZ).
- **Beteiligte und Streit:** weitere Erben, Pflichtteilsberechtigte, Zweifel an Testierfähigkeit oder Testamentsauslegung.
- **Letzter gewöhnlicher Aufenthalt und Staatsangehörigkeit des Erblassers:** Zuständigkeit (§ 343 FamFG) und anwendbares Recht (Art. 21 EuErbVO).

Hilfreich, aber nicht entscheidend: Personenstandsurkunden (Sterbe-, Geburts-, Heiratsurkunden), Nachlasswert für die Kosten, Anschriften der Miterben.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Braucht es einen Erbschein?

| Adressat | Erbschein nötig? | Grundlage |
|---|---|---|
| Grundbuchamt | nein, wenn die Erbfolge auf einer Verfügung von Todes wegen in **öffentlicher Urkunde** beruht: Verfügung + Eröffnungsniederschrift genügen; das Grundbuchamt kann bei Zweifeln dennoch Erbschein oder ENZ verlangen | [§ 35 Abs. 1 GBO](https://www.gesetze-im-internet.de/gbo/__35.html) |
| Grundbuchamt bei eigenhändigem Testament oder gesetzlicher Erbfolge | ja (oder ENZ) | § 35 Abs. 1 S. 1 GBO |
| Bank | kein genereller Anspruch auf Erbschein; eröffnetes Testament kann genügen, wenn es die Erbfolge eindeutig belegt (BGH, Urt. v. 08.10.2013 – XI ZR 401/12; Urt. v. 05.04.2016 – XI ZR 440/15) `[unverifiziert – prüfen]` | AGB-Kontrolle |
| Handelsregister | Nachweis „soweit tunlich" durch öffentliche Urkunden | § 12 Abs. 1 HGB |
| Ausland (EU-Mitgliedstaaten außer DK, IE) | Europäisches Nachlasszeugnis | Art. 62 ff. EuErbVO |

Eine Grundbuchberichtigung ist binnen zwei Jahren nach dem Erbfall gerichtsgebührenfrei `[unverifiziert – prüfen]` (Vorbemerkung zu KV GNotKG 14110).

### 2. Antrag ([§ 2353 BGB](https://www.gesetze-im-internet.de/bgb/__2353.html), [§ 352 FamFG](https://www.gesetze-im-internet.de/famfg/__352.html))

**Gesetzliche Erbfolge** (§ 352 Abs. 1 FamFG), Pflichtangaben:

1. Todeszeitpunkt
2. letzter gewöhnlicher Aufenthalt und Staatsangehörigkeit des Erblassers
3. Verhältnis, auf dem das Erbrecht beruht
4. Personen, die den Antragsteller ausschließen oder seinen Erbteil mindern würden, und wie weggefallene Personen weggefallen sind
5. vorhandene Verfügungen von Todes wegen
6. anhängiger Rechtsstreit über das Erbrecht
7. Annahme der Erbschaft
8. Größe des Erbteils

**Gewillkürte Erbfolge** (§ 352 Abs. 2 FamFG): Bezeichnung der Verfügung, sonstige Verfügungen, Angaben Nr. 1, 2, 6–8.

**Nachweise** (§ 352 Abs. 3 FamFG): Todeszeitpunkt und Verwandtschaftsverhältnis durch **öffentliche Urkunden**; übrige Angaben durch **Versicherung an Eides statt** vor dem Nachlassgericht oder einem Notar; das Gericht kann sie erlassen.

**Mehrere Erben**: gemeinschaftlicher Erbschein ([§ 352a FamFG](https://www.gesetze-im-internet.de/famfg/__352a.html)), beantragbar von jedem Erben; Angabe der Erbteile entbehrlich, wenn alle Antragsteller verzichten; nicht beantragende Erben müssen angenommen haben. Daneben Teilerbschein.

**Besondere Angaben im Erbschein**: Testamentsvollstreckung, Nacherbfolge (Beschränkungen des § 2365 BGB); Vorerbe erhält Erbschein mit Nacherbenvermerk.

**Zuständig**: Nachlassgericht am letzten gewöhnlichen Aufenthalt ([§ 343 FamFG](https://www.gesetze-im-internet.de/famfg/__343.html)); Ermittlung von Amts wegen (§ 26 FamFG).

### 3. Entscheidung ([§ 352e FamFG](https://www.gesetze-im-internet.de/famfg/__352e.html))

- Erteilung, wenn das Gericht die Tatsachen für festgestellt erachtet; Beschluss, wirksam mit Erlass.
- **Streitig**: Widerspricht der Beschluss dem erklärten Willen eines Beteiligten, wird er bekannt gegeben, die sofortige Wirksamkeit ausgesetzt und der Erbschein erst nach **Rechtskraft** erteilt (Abs. 2). Rechtsmittel: Beschwerde binnen eines Monats (§§ 58, 63 FamFG).
- Typische Streitpunkte: Testierfähigkeit (Gutachten), Echtheit (Schriftgutachten), Auslegung (`/erbrecht:testament-pruefung`), Widerruf, Bindung an gemeinschaftliches Testament.
- Im Erbscheinsverfahren wird das Erbrecht nicht rechtskräftig festgestellt; daneben Erbenfeststellungsklage vor dem Prozessgericht möglich.

### 4. Wirkungen und Einziehung

- **Vermutung** der Richtigkeit ([§ 2365 BGB](https://www.gesetze-im-internet.de/bgb/__2365.html)) und **öffentlicher Glaube** zugunsten gutgläubiger Erwerber und Leistender ([§§ 2366, 2367 BGB](https://www.gesetze-im-internet.de/bgb/__2366.html)).
- **Einziehung** des unrichtigen Erbscheins von Amts wegen ([§ 2361 BGB](https://www.gesetze-im-internet.de/bgb/__2361.html)); ist er nicht zu erlangen, **Kraftloserklärung** mit öffentlicher Bekanntmachung, wirksam einen Monat nach Veröffentlichung ([§ 353 FamFG](https://www.gesetze-im-internet.de/famfg/__353.html)). Anregung durch den wahren Erben; Herausgabeanspruch nach § 2362 BGB.

### 5. Europäisches Nachlasszeugnis

- Für die Verwendung in einem **anderen Mitgliedstaat**; Wahl neben dem nationalen Erbschein (Art. 62 Abs. 3 EuErbVO). Verfahren in Deutschland: §§ 33 ff. [IntErbRVG](https://www.gesetze-im-internet.de/interbrvg/__33.html), zuständig ist das Nachlassgericht.
- Wirkungen: Vermutung und Gutglaubensschutz (Art. 69 EuErbVO), Eintragung in Register anderer Mitgliedstaaten.
- Das Original bleibt beim Gericht; ausgegeben werden **beglaubigte Abschriften** mit begrenzter Gültigkeit (sechs Monate, verlängerbar) `[unverifiziert – prüfen]`; Verwendungsdatum planen.

### 6. Kosten

- Geschäftswert: **Nachlasswert im Zeitpunkt des Erbfalls abzüglich der vom Erblasser herrührenden Verbindlichkeiten** ([§ 40 Abs. 1 GNotKG](https://www.gesetze-im-internet.de/gnotkg/__40.html)); Erbfallschulden (Pflichtteile, Vermächtnisse, Beerdigung) werden nicht abgezogen. Bei Teilerbschein oder Erbrecht eines Miterben anteiliger Wert (§ 40 Abs. 2 GNotKG).
- Gebühren nach Tabelle B für das Erteilungsverfahren und gesondert für die eidesstattliche Versicherung; mit aktueller Tabelle berechnen.
- Bei Verwendung nur für das Grundbuch oder bei gesetzlicher Erbfolge mit einfachem Sachverhalt Kostenvergleich mit Alternativen (§ 35 GBO, Bankvollmacht über den Tod hinaus).

## Ausgabeformat

```
ERBSCHEIN / ENZ — <Erblasser> — <Datum>
Rechtsstand: Dezember 2026

I.    Bedarf                        Grundbuch [§ 35 GBO: Erbschein nötig ja / nein] · Bank · Register · Ausland → ENZ
II.   Art                           [Alleinerbschein / gemeinschaftlich § 352a / Teilerbschein / mit TV- / Nacherbenvermerk]
III.  Antragsangaben § 352 FamFG    Nr. 1–8: <…>  · weggefallene Personen: <…>
IV.   Nachweise                     öffentliche Urkunden: <…>  · eidesstattliche Versicherung: [Notar / NachlG]
V.    Zuständigkeit                 Nachlassgericht <Ort> (§ 343 FamFG)
VI.   Streitpunkte / § 352e Abs. 2  <…>
VII.  Kosten                        Geschäftswert § 40 GNotKG: <EUR> · Gebühren: <…>

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Erbschein beantragt, obwohl notarielles Testament mit Eröffnungsniederschrift genügt**: unnötige Kosten (§ 35 GBO).
- **Unvollständige Angaben** zu weggefallenen Personen oder weiteren Verfügungen: Zwischenverfügungen, Verzögerung, Strafbarkeit falscher eidesstattlicher Versicherung (§ 156 StGB).
- **Ausschlagungen nicht nachgewiesen**: Erbschein für Nachrückende scheitert.
- **Testamentsvollstreckung oder Nacherbfolge nicht im Erbschein vermerkt**: Erbschein unrichtig, Einziehung.
- **Erbfallschulden beim Geschäftswert abgezogen**.
- **Bank verlangt reflexhaft Erbschein**: Rechtsprechung des XI. Zivilsenats prüfen.
- **ENZ-Abschrift abgelaufen** bei Verwendung im Ausland.

## Quellen

### Statute

- [§ 2353 BGB](https://www.gesetze-im-internet.de/bgb/__2353.html), [§ 2361 BGB](https://www.gesetze-im-internet.de/bgb/__2361.html), [§ 2365 BGB](https://www.gesetze-im-internet.de/bgb/__2365.html), [§ 2366 BGB](https://www.gesetze-im-internet.de/bgb/__2366.html), [§ 2368 BGB](https://www.gesetze-im-internet.de/bgb/__2368.html)
- [§ 343 FamFG](https://www.gesetze-im-internet.de/famfg/__343.html), [§ 352 FamFG](https://www.gesetze-im-internet.de/famfg/__352.html), [§ 352a FamFG](https://www.gesetze-im-internet.de/famfg/__352a.html), [§ 352e FamFG](https://www.gesetze-im-internet.de/famfg/__352e.html), [§ 353 FamFG](https://www.gesetze-im-internet.de/famfg/__353.html)
- [§ 35 GBO](https://www.gesetze-im-internet.de/gbo/__35.html)
- [§ 40 GNotKG](https://www.gesetze-im-internet.de/gnotkg/__40.html)
- [§§ 33 ff. IntErbRVG](https://www.gesetze-im-internet.de/interbrvg/__33.html); Verordnung (EU) Nr. 650/2012 (EuErbVO), Art. 21, 62–73, [EUR-Lex](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32012R0650)

### Rechtsprechung

- BGH, Urt. v. 08.10.2013 – XI ZR 401/12 (kein genereller Erbscheinsanspruch der Bank) `[unverifiziert – prüfen]`
- BGH, Urt. v. 05.04.2016 – XI ZR 440/15 (eigenhändiges Testament als Nachweis gegenüber der Bank) `[unverifiziert – prüfen]`

### Kommentare

- Zimmermann, Erbschein und Erbscheinsverfahren `[unverifiziert – prüfen]`
