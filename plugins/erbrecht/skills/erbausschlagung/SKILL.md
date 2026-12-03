---
name: erbausschlagung
description: "Prüft die Ausschlagung einer Erbschaft: Frist § 1944, Form § 1945, Minderjährige und Genehmigung § 1643, Anfechtung §§ 1954, 1956, taktische Ausschlagung §§ 1371 Abs. 3, 2306 BGB. Use when ein Nachlass überschuldet sein könnte oder Erben ausschlagen wollen."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:erbausschlagung

## Zweck

Die Ausschlagung ist die häufigste Eilsache im Erbrecht. Sechs Wochen sind kurz, die Form ist streng, und wer nach Ablauf der Frist erfährt, dass der Nachlass überschuldet ist, kann nur noch anfechten. Der Skill berechnet die Frist, prüft Form und Zuständigkeit, regelt die Ausschlagung für minderjährige Kinder und zeigt, wann die Ausschlagung taktisch zum Pflichtteil führt.

> **Rechtsstand: Dezember 2026.** § 1945 Abs. 3 BGB in der Fassung des Gesetzes zur Einführung einer elektronischen Präsenzbeurkundung v. 10.12.2025 (BGBl. 2025 I Nr. 320, in Kraft 29.12.2025): Vollmachtsnachweis auch durch beigefügte oder nachgebrachte notarielle Bescheinigung. Erklärung auch beim Nachlassgericht am gewöhnlichen Aufenthalt des Ausschlagenden (§ 344 Abs. 7 FamFG). Keine anhängige Änderung der §§ 1942 ff. BGB.

## Zuerst klären

Am stärksten bestimmen der Zeitpunkt der Kenntnis, der Berufungsgrund und ob schon angenommen wurde das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Kenntnis von Anfall und Berufungsgrund:** Datum des Todes, der Kenntnis, bei Testament der Bekanntgabe durch das Nachlassgericht (§ 1944 Abs. 2 S. 2 BGB).
- **Auslandsbezug:** letzter Wohnsitz des Erblassers nur im Ausland oder Erbe bei Fristbeginn im Ausland: sechs Monate (§ 1944 Abs. 3 BGB).
- **Bisheriges Verhalten:** Erbscheinsantrag, Verfügung über Nachlassgegenstände, Kontoauflösung (schlüssige Annahme?).
- **Wer schlägt aus:** volljähriger Erbe, Minderjährige (Eltern, Genehmigung), Betreute (§ 1851 Nr. 1 BGB), Ehegatte im gesetzlichen Güterstand, beschwerter Pflichtteilsberechtigter.

Hilfreich, aber nicht entscheidend: Nachlassverzeichnis, Kontoauszüge, Grundbuch, Schuldenstand, Kenntnis über Lebensversicherungen mit Bezugsrecht (fallen nicht in den Nachlass).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Ausschlagung noch möglich? ([§ 1943 BGB](https://www.gesetze-im-internet.de/bgb/__1943.html))

Ausgeschlossen nach **Annahme** (ausdrücklich oder schlüssig, z. B. Erbscheinsantrag als Erbe, Verkauf von Nachlassgegenständen für eigene Rechnung) oder nach **Fristablauf** (Annahme wird fingiert). Bloße Sicherungs- und Verwaltungsmaßnahmen (Wohnung sichern, Beerdigung bezahlen) sind regelmäßig keine Annahme; im Zweifel dokumentieren, dass für den Nachlass gehandelt wurde.

### 2. Frist ([§ 1944 BGB](https://www.gesetze-im-internet.de/bgb/__1944.html))

- **Sechs Wochen** ab Kenntnis von Anfall und Grund der Berufung; bei Verfügung von Todes wegen nicht vor **Bekanntgabe durch das Nachlassgericht** (Eröffnung, § 348 FamFG).
- **Sechs Monate** bei letztem Wohnsitz des Erblassers nur im Ausland oder Aufenthalt des Erben im Ausland bei Fristbeginn.
- Hemmung entsprechend §§ 206, 210 BGB (höhere Gewalt, nicht voll Geschäftsfähige ohne Vertreter).
- Nachrückende Erben (nach Ausschlagung des Vorberufenen) haben eine **eigene Frist** ab ihrer Kenntnis.
- Stirbt der Erbe in der Frist: Ausschlagungsrecht ist vererblich; Frist endet nicht vor der Frist für den Nachlass des Erben ([§ 1952 BGB](https://www.gesetze-im-internet.de/bgb/__1952.html)).
- Berechnung: `python -m scripts.legal_calc.cli frist --ereignis <Kenntnis> --menge 6 --einheit wochen` (§§ 187 Abs. 1, 188 Abs. 2, 193 BGB).

### 3. Form und Zuständigkeit ([§ 1945 BGB](https://www.gesetze-im-internet.de/bgb/__1945.html))

- Erklärung gegenüber dem **Nachlassgericht**, entweder **zur Niederschrift** des Nachlassgerichts oder in **öffentlich beglaubigter Form** (Notar). Einfaches Schreiben, E-Mail oder Fax genügen nicht.
- Zuständig: Nachlassgericht am letzten gewöhnlichen Aufenthalt des Erblassers (§ 343 FamFG) **oder** am gewöhnlichen Aufenthalt des Ausschlagenden ([§ 344 Abs. 7 FamFG](https://www.gesetze-im-internet.de/famfg/__344.html)).
- **Zugang** beim Gericht innerhalb der Frist ist entscheidend; bei Beglaubigung durch Notar Übermittlung durch den Notar rechtzeitig veranlassen.
- **Bevollmächtigte** brauchen eine öffentlich beglaubigte Vollmacht, beigefügt oder innerhalb der Frist nachgereicht; Nachweis auch durch notarielle Bescheinigung (§ 1945 Abs. 3 BGB).
- Keine **Teilausschlagung** ([§ 1950 BGB](https://www.gesetze-im-internet.de/bgb/__1950.html)); keine Bedingung. Bei mehreren Berufungsgründen gezielte Ausschlagung nach [§ 1948 BGB](https://www.gesetze-im-internet.de/bgb/__1948.html).

### 4. Wirkung ([§ 1953 BGB](https://www.gesetze-im-internet.de/bgb/__1953.html))

Der Anfall gilt als nicht erfolgt; die Erbschaft fällt dem an, der berufen wäre, wenn der Ausschlagende beim Erbfall nicht gelebt hätte: in der Regel die **eigenen Kinder** des Ausschlagenden (§ 1924 Abs. 3 BGB). Bei Überschuldung deshalb die ganze Linie mitdenken: Kinder, Enkel, dann nächste Ordnung. Das Nachlassgericht teilt die Ausschlagung den Nachrückenden mit (Abs. 3), deren Frist dann beginnt.

### 5. Minderjährige und Betreute

- Eltern schlagen gemeinsam als gesetzliche Vertreter aus; erforderlich ist grundsätzlich die **Genehmigung des Familiengerichts** ([§ 1643 BGB](https://www.gesetze-im-internet.de/bgb/__1643.html) i. V. m. § 1851 Nr. 1 BGB).
- **Keine Genehmigung**, wenn das Kind erst infolge der Ausschlagung eines vertretungsberechtigten Elternteils Erbe wird, es sei denn, der Elternteil war **neben** dem Kind berufen (§ 1643 Abs. 3 S. 1 BGB).
- Genehmigung innerhalb der Frist beantragen; die Genehmigung muss dem Nachlassgericht nachgewiesen werden. Ob die Dauer des Genehmigungsverfahrens die Frist entsprechend § 206 BGB hemmt, ist in der Rechtsprechung anerkannt `[unverifiziert – prüfen]`; sicherer Weg: Ausschlagung fristgerecht erklären und Genehmigung unverzüglich beantragen.
- Betreute: Genehmigung des Betreuungsgerichts ([§ 1851 BGB](https://www.gesetze-im-internet.de/bgb/__1851.html)).

### 6. Anfechtung von Annahme, Ausschlagung und Fristversäumung

- Annahme (auch durch Fristablauf, [§ 1956 BGB](https://www.gesetze-im-internet.de/bgb/__1956.html)) und Ausschlagung sind nach §§ 119 ff. BGB anfechtbar. Anerkannt ist insbesondere der **Irrtum über die Überschuldung** als Eigenschaftsirrtum (§ 119 Abs. 2 BGB), wenn er auf falschen Vorstellungen über die Zusammensetzung des Nachlasses beruht, nicht bloß auf einer Fehlbewertung `[unverifiziert – prüfen]`. Rechtsirrtum über die Wirkung der Fristversäumung kann Inhaltsirrtum sein `[unverifiziert – prüfen]`.
- **Frist sechs Wochen** ab Kenntnis vom Anfechtungsgrund, sechs Monate bei Auslandsbezug, absolut 30 Jahre ([§ 1954 BGB](https://www.gesetze-im-internet.de/bgb/__1954.html)); Form wie Ausschlagung ([§ 1955 BGB](https://www.gesetze-im-internet.de/bgb/__1955.html)). Die Anfechtung der Annahme gilt als Ausschlagung (§ 1957 Abs. 1 BGB).

### 7. Taktische Ausschlagung

| Konstellation | Folge der Ausschlagung | Norm |
|---|---|---|
| Ehegatte im gesetzlichen Güterstand | **konkreter Zugewinnausgleich** + **kleiner Pflichtteil**, auch wenn ihm sonst kein Pflichtteil zustünde | [§ 1371 Abs. 3 BGB](https://www.gesetze-im-internet.de/bgb/__1371.html) |
| Pflichtteilsberechtigter Erbe, beschränkt oder beschwert (Nacherbschaft, Testamentsvollstreckung, Teilungsanordnung, Vermächtnis, Auflage) | Pflichtteil statt belastetem Erbteil; Frist beginnt erst mit Kenntnis der Beschränkung | [§ 2306 BGB](https://www.gesetze-im-internet.de/bgb/__2306.html) |
| Erbe als gesetzlicher und gewillkürter Erbe berufen | Ausschlagung nur eines Berufungsgrunds | § 1948 BGB |
| Ausschlagung gegen Abfindung | Abfindung ist erbschaftsteuerpflichtig vom Erblasser erworben | § 3 Abs. 2 Nr. 4 ErbStG |

Sonst kein Pflichtteil nach Ausschlagung: Wer ohne diese Sonderregeln ausschlägt, verliert auch den Pflichtteil. Pflichtteilsfragen: `/erbrecht:pflichtteil-pruefung`.

### 8. Alternativen zur Ausschlagung

Ist die Überschuldung unklar: **Haftungsbeschränkung** statt Ausschlagung durch Nachlassverwaltung oder Nachlassinsolvenz ([§ 1975 BGB](https://www.gesetze-im-internet.de/bgb/__1975.html)), bei Dürftigkeit Einrede nach [§ 1990 BGB](https://www.gesetze-im-internet.de/bgb/__1990.html). Wer die Überschuldung kennt, muss unverzüglich Nachlassinsolvenz beantragen ([§ 1980 BGB](https://www.gesetze-im-internet.de/bgb/__1980.html)). Aufgebot der Nachlassgläubiger (§§ 1970 ff. BGB) zur Klärung. Bis zur Annahme können Gläubiger den Erben nicht verklagen ([§ 1958 BGB](https://www.gesetze-im-internet.de/bgb/__1958.html)); Sicherung durch Nachlasspflegschaft ([§ 1960 BGB](https://www.gesetze-im-internet.de/bgb/__1960.html)).

### 9. Kosten

Notar oder Nachlassgericht: Geschäftswert ist der Wert des betroffenen Vermögens nach Abzug der Verbindlichkeiten ([§ 103 GNotKG](https://www.gesetze-im-internet.de/gnotkg/__103.html)); bei überschuldetem Nachlass daher Mindestgebühr.

## Ausgabeformat

```
ERBAUSSCHLAGUNG — <Erblasser> — <Datum>
Rechtsstand: Dezember 2026

I.    Ausschlagung noch möglich?     Annahme: [nein / ausdrücklich / schlüssig durch …]
II.   Frist                          Kenntnis/Bekanntgabe <Datum> · 6 Wochen / 6 Monate → Fristende <Datum> (legal_calc)
III.  Form / Gericht                 [Niederschrift NachlG <Ort> / öffentlich beglaubigt, Notar <…>] · § 344 Abs. 7 FamFG
IV.   Ausschlagende Personen         <Erbe; Kinder (Genehmigung § 1643 Abs. 3: ja / nein); nächste Ordnung>
V.    Wirkung                        Nachrückende: <…>
VI.   Taktik                         [§ 1371 Abs. 3 / § 2306 / § 1948 / —]
VII.  Alternativen                   [Nachlassinsolvenz / Dürftigkeitseinrede / Aufgebot]
VIII. Anfechtung (falls Frist abgelaufen)  Grund: <…> · Frist § 1954 bis <Datum>

Sofortmaßnahmen: <…>
```

## Risiken / typische Fehler

- **Frist falsch berechnet**: Fristbeginn bei Testament erst mit Bekanntgabe; Auslandsfrist sechs Monate übersehen.
- **Formunwirksame Ausschlagung** per Brief, E-Mail oder einfacher Unterschrift.
- **Schlüssige Annahme** durch Erbscheinsantrag oder Verfügungen über Nachlassgegenstände.
- **Kinder vergessen**: nach Ausschlagung erben die eigenen Kinder; sie müssen ebenfalls ausschlagen.
- **Familiengerichtliche Genehmigung** nicht oder zu spät beantragt, oder unnötig beantragt (§ 1643 Abs. 3 BGB).
- **Ausschlagung in der Erwartung des Pflichtteils** außerhalb von §§ 1371 Abs. 3, 2306 BGB: Pflichtteil verloren.
- **Anfechtungsfrist von sechs Wochen** nach Kenntnis der Überschuldung verpasst.
- **Vollmacht nur privatschriftlich**: Ausschlagung durch Bevollmächtigten unwirksam, wenn die beglaubigte Vollmacht nicht in der Frist vorliegt.

## Quellen

### Statute

- [§ 1942 BGB](https://www.gesetze-im-internet.de/bgb/__1942.html), [§ 1943 BGB](https://www.gesetze-im-internet.de/bgb/__1943.html), [§ 1944 BGB](https://www.gesetze-im-internet.de/bgb/__1944.html), [§ 1945 BGB](https://www.gesetze-im-internet.de/bgb/__1945.html), [§ 1948 BGB](https://www.gesetze-im-internet.de/bgb/__1948.html), [§ 1950 BGB](https://www.gesetze-im-internet.de/bgb/__1950.html), [§ 1952 BGB](https://www.gesetze-im-internet.de/bgb/__1952.html), [§ 1953 BGB](https://www.gesetze-im-internet.de/bgb/__1953.html)
- [§ 1954 BGB](https://www.gesetze-im-internet.de/bgb/__1954.html), [§ 1955 BGB](https://www.gesetze-im-internet.de/bgb/__1955.html), [§ 1956 BGB](https://www.gesetze-im-internet.de/bgb/__1956.html), [§ 1957 BGB](https://www.gesetze-im-internet.de/bgb/__1957.html), [§ 1958 BGB](https://www.gesetze-im-internet.de/bgb/__1958.html), [§ 1960 BGB](https://www.gesetze-im-internet.de/bgb/__1960.html)
- [§ 1643 BGB](https://www.gesetze-im-internet.de/bgb/__1643.html), [§ 1851 BGB](https://www.gesetze-im-internet.de/bgb/__1851.html)
- [§ 1371 BGB](https://www.gesetze-im-internet.de/bgb/__1371.html), [§ 2306 BGB](https://www.gesetze-im-internet.de/bgb/__2306.html)
- [§ 1975 BGB](https://www.gesetze-im-internet.de/bgb/__1975.html), [§ 1980 BGB](https://www.gesetze-im-internet.de/bgb/__1980.html), [§ 1990 BGB](https://www.gesetze-im-internet.de/bgb/__1990.html)
- [§ 343 FamFG](https://www.gesetze-im-internet.de/famfg/__343.html), [§ 344 FamFG](https://www.gesetze-im-internet.de/famfg/__344.html)
- [§ 103 GNotKG](https://www.gesetze-im-internet.de/gnotkg/__103.html), [§ 3 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__3.html)

### Kommentare

- Leipold, in: MüKoBGB, §§ 1942 ff. `[unverifiziert – prüfen]`
- Burandt / Rojahn, Erbrecht
