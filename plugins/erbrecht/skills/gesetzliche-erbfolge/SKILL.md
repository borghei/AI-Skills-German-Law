---
name: gesetzliche-erbfolge
description: "Bestimmt gesetzliche Erben und Erbquoten nach dem Ordnungssystem §§ 1924–1930 BGB, Ehegattenerbrecht § 1931 und güterstandsabhängiger Erhöhung § 1371 BGB. Use when bei einem Erbfall ohne wirksames Testament oder bei einer Lücke im Testament Erben und Quoten festzustellen sind."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants:
  - claude
  - gemini
  - openai
test: ./test.md
---

# /erbrecht:gesetzliche-erbfolge

## Zweck

Liegt keine wirksame Verfügung von Todes wegen vor oder erfasst sie nicht den ganzen Nachlass, bestimmt das Gesetz Erben und Quoten. Die Verwandten erben nach Ordnungen (§§ 1924–1930 BGB), der Ehegatte erhält daneben eine güterstandsabhängige Quote (§§ 1931, 1371 BGB). Fehler entstehen fast immer an drei Stellen: Güterstand übersehen, Stämme falsch gebildet, Ausschlagungen oder Vorversterben nicht nachgerechnet.

> **Rechtsstand: Dezember 2026.** Keine Änderung der §§ 1924–1936 BGB anhängig. Bei Auslandsbezug gilt die EuErbVO: anwendbar ist das Recht des letzten gewöhnlichen Aufenthalts (Art. 21 EuErbVO), sofern keine Rechtswahl (Art. 22 EuErbVO) vorliegt.

## Zuerst klären

Am stärksten bestimmen der Güterstand des Ehegatten und der vollständige Stammbaum das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Verfügung von Todes wegen:** existiert ein Testament oder Erbvertrag, ist zuerst dessen Wirksamkeit zu klären.
- **Ehegatte und Güterstand:** entscheiden zwischen 1/4, 1/2 oder Kopfteil (§ 1931 Abs. 4 BGB) neben Kindern.
- **Vorverstorbene Angehörige samt Abkömmlingen:** bestimmen Stämme und Eintritt (§ 1924 Abs. 3 BGB).
- **Ausschlagungen, Erbverzichte, Erbunwürdigkeit:** verschieben die Quoten wie ein Vorversterben.

Hilfreich, aber nicht entscheidend: Staatsangehörigkeit und letzter gewöhnlicher Aufenthalt, Adoptionen, Zeitpunkt des Todes.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Kein wirksames Testament prüfen

Gesetzliche Erbfolge greift nur, soweit keine wirksame Verfügung von Todes wegen besteht oder sie den Nachlass nicht erschöpft. Liegt ein Testament oder Erbvertrag vor, zunächst dessen Wirksamkeit klären (`/erbrecht:testament-pruefung`).

### 2. Ordnungen bestimmen

| Ordnung | Erben | Norm |
|---|---|---|
| Erste Ordnung | Abkömmlinge des Erblassers (Kinder, Enkel, …) | [§ 1924 BGB](https://www.gesetze-im-internet.de/bgb/__1924.html) |
| Zweite Ordnung | Eltern des Erblassers und deren Abkömmlinge (Geschwister, Neffen/Nichten) | [§ 1925 BGB](https://www.gesetze-im-internet.de/bgb/__1925.html) |
| Dritte Ordnung | Großeltern und deren Abkömmlinge (Onkel/Tanten, Cousins) | [§ 1926 BGB](https://www.gesetze-im-internet.de/bgb/__1926.html) |
| Vierte und fernere Ordnungen | Urgroßeltern und deren Abkömmlinge; Gradnähe | §§ 1928, 1929 BGB |
| Staat | wenn kein Verwandter, Ehegatte oder Lebenspartner erbt | § 1936 BGB |

**Vorrang der näheren Ordnung** ([§ 1930 BGB](https://www.gesetze-im-internet.de/bgb/__1930.html)): Solange ein Verwandter einer vorhergehenden Ordnung lebt, ist kein Verwandter einer entfernteren Ordnung berufen.

### 3. Repräsentationsprinzip / Eintrittsrecht

Innerhalb der ersten bis dritten Ordnung gilt das **Repräsentationsprinzip**: Der lebende Abkömmling schließt die durch ihn verwandten Abkömmlinge aus (§ 1924 Abs. 2 BGB). Lebt das Kind, erben dessen Kinder nicht.

Ist ein Abkömmling **vorverstorben** (oder fällt er durch Ausschlagung, Erbverzicht, Erbunwürdigkeit weg), treten seine Abkömmlinge an seine Stelle (**Erbfolge nach Stämmen**, § 1924 Abs. 3 BGB). Kinder erben zu gleichen Teilen (§ 1924 Abs. 4 BGB). In der zweiten Ordnung erben die Eltern allein; ist ein Elternteil vorverstorben, treten dessen Abkömmlinge an seine Stelle, sonst erbt der andere Elternteil allein (§ 1925 Abs. 3 BGB).

### 4. Ehegattenerbrecht neben den Ordnungen

Der überlebende Ehegatte (oder eingetragene Lebenspartner, § 10 LPartG) erbt **neben Verwandten** ([§ 1931 BGB](https://www.gesetze-im-internet.de/bgb/__1931.html)):

- neben Verwandten der **ersten Ordnung**: **1/4** (§ 1931 Abs. 1 S. 1 BGB),
- neben Verwandten der **zweiten Ordnung** oder neben Großeltern: **1/2** (§ 1931 Abs. 1 S. 1 BGB); Anteile, die nach § 1926 BGB Abkömmlingen von Großeltern zufielen, erhält ebenfalls der Ehegatte (§ 1931 Abs. 1 S. 2 BGB),
- sind weder Verwandte der ersten oder zweiten Ordnung noch Großeltern vorhanden: **allein** (§ 1931 Abs. 2 BGB).

Daneben der **Voraus** (Haushaltsgegenstände, Hochzeitsgeschenke) nach § 1932 BGB. Das Ehegattenerbrecht entfällt, wenn beim Tod die Scheidungsvoraussetzungen vorlagen und der Erblasser die Scheidung beantragt oder ihr zugestimmt hatte (§ 1933 BGB).

### 5. Güterstand: Zugewinngemeinschaft → pauschale Erhöhung

Im gesetzlichen Güterstand der **Zugewinngemeinschaft** erhöht sich der gesetzliche Erbteil des Ehegatten pauschal um **1/4**, unabhängig davon, ob ein Zugewinn erzielt wurde ([§ 1371 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__1371.html), erbrechtliche Lösung):

- neben Kindern (erste Ordnung): 1/4 + 1/4 = **1/2**,
- neben zweiter Ordnung / Großeltern: 1/2 + 1/4 = **3/4**.

Schlägt der Ehegatte aus, kann er stattdessen den konkreten Zugewinnausgleich und den kleinen Pflichtteil verlangen (§ 1371 Abs. 2, 3 BGB, güterrechtliche Lösung). Das lohnt sich, wenn der Erblasser einen hohen Zugewinn erzielt hat; vor der Ausschlagung durchrechnen (`/erbrecht:erbausschlagung`).

Bei **Gütertrennung** keine Erhöhung; neben einem oder zwei Kindern erben Ehegatte und jedes Kind zu gleichen Teilen (§ 1931 Abs. 4 BGB). Bei **Gütergemeinschaft** bleibt es bei der Quote des § 1931 Abs. 1 BGB.

### 6. Erbquoten berechnen

1. Ehegattenquote nach Schritt 4 und 5 festlegen.
2. Restquote (1 − Ehegattenquote) auf die berufene Ordnung verteilen.
3. Innerhalb der Ordnung nach Stämmen und Köpfen aufteilen, Eintrittsfälle berücksichtigen.
4. Probe: Summe aller Erbquoten = 1.

**Beispiel** (Ehegatte, Zugewinngemeinschaft, zwei Kinder): Ehegatte 1/2; verbleibende 1/2 auf zwei Kinder zu je 1/4. Probe: 1/2 + 1/4 + 1/4 = 1.

### 7. Sonderfälle

- **Pflichtteil**: Wer durch Testament ausgeschlossen ist, hat nur einen Geldanspruch (`/erbrecht:pflichtteil-pruefung`).
- **Ausschlagung** (§ 1953 BGB): Der Anfall gilt als nicht erfolgt; berufen ist, wer berufen wäre, wenn der Ausschlagende den Erbfall nicht erlebt hätte.
- **Erbunwürdigkeit** (§ 2339 BGB), **Erbverzicht** (§ 2346 BGB), **Adoption** (§§ 1754, 1770 BGB), **nichteheliche Kinder** (gleichgestellt).
- **Auslandsbezug**: EuGH, Urt. v. 01.03.2018 – C-558/16 (Mahnkopf), qualifiziert § 1371 Abs. 1 BGB erbrechtlich `[unverifiziert – prüfen]`.

## Ausgabeformat

```
GESETZLICHE ERBFOLGE — <Erbfall / Az. Nachlassgericht> — <Datum>
Rechtsstand: Dezember 2026

I.   Wirksames Testament/Erbvertrag:   [nein / teilweise / ja → testament-pruefung]
II.  Berufene Ordnungen:               [erste / zweite / dritte] (§ 1930 BGB)
III. Verwandte Erben (nach Stämmen, Repräsentationsprinzip)
     Stamm 1:                          <Person> — Quote …
     Stamm 2 (Eintritt § 1924 III):    <Personen> — Quote …
IV.  Ehegattenerbrecht
     Quote § 1931:                     [1/4 neben 1. / 1/2 neben 2. / allein]
     Güterstand:                       [Zugewinngemeinschaft / Gütertrennung / Gütergemeinschaft]
     Erhöhung § 1371:                  [+1/4 / keine / § 1931 Abs. 4]
     Ehegattenquote gesamt:            <…>
V.   Erbquote je Person
     <Person>: <Quote> …
     Probe Summe = 1:                  [✓ / 🔴]
VI.  Sonderfälle                       [Pflichtteil / Ausschlagung / Auslandsbezug / — ]

Ergebnis: <Erben und Erbquoten>
```

## Risiken / typische Fehler

- **Ordnungssystem missachtet**: Eltern und Geschwister erben nicht neben lebenden Abkömmlingen (§ 1930 BGB).
- **Repräsentationsprinzip falsch angewandt**: lebende Kinder schließen ihre eigenen Kinder aus; nur weggefallene Stämme lösen Eintritt aus.
- **Güterstand übersehen**: ohne Erhöhung nach § 1371 BGB ist die Ehegattenquote falsch (1/4 statt 1/2 neben Kindern).
- **§ 1931 Abs. 4 BGB bei Gütertrennung** nicht beachtet: Kopfteilung neben einem oder zwei Kindern.
- **Ausschlagung nicht nachgerechnet**: sie verschiebt jede Erbquote im betroffenen Stamm.
- **Probe unterlassen**: die Summe der Erbquoten muss 1 ergeben.
- **Pflichtteil mit Erbquote vermengt**: der Pflichtteil ist Geldanspruch, keine Erbenstellung.
- **Auslandsbezug übersehen**: maßgeblich ist der letzte gewöhnliche Aufenthalt, nicht die Staatsangehörigkeit.

## Quellen

### Statute

- [§ 1924 BGB](https://www.gesetze-im-internet.de/bgb/__1924.html) (Erben erster Ordnung, Stämme)
- [§ 1925 BGB](https://www.gesetze-im-internet.de/bgb/__1925.html) (Erben zweiter Ordnung)
- [§ 1926 BGB](https://www.gesetze-im-internet.de/bgb/__1926.html) (Erben dritter Ordnung)
- [§ 1930 BGB](https://www.gesetze-im-internet.de/bgb/__1930.html) (Vorrang der vorhergehenden Ordnung)
- [§ 1931 BGB](https://www.gesetze-im-internet.de/bgb/__1931.html) (Gesetzliches Erbrecht des Ehegatten)
- [§ 1932 BGB](https://www.gesetze-im-internet.de/bgb/__1932.html), [§ 1933 BGB](https://www.gesetze-im-internet.de/bgb/__1933.html) (Voraus, Ausschluss bei Scheidungsantrag)
- [§ 1371 BGB](https://www.gesetze-im-internet.de/bgb/__1371.html) (Zugewinnausgleich im Todesfall)
- [§ 1953 BGB](https://www.gesetze-im-internet.de/bgb/__1953.html) (Wirkung der Ausschlagung)
- [Verordnung (EU) Nr. 650/2012 (EuErbVO)](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32012R0650), Art. 21, 22

### Kommentare

- Leipold, in: MüKoBGB, 9. Aufl. 2023, § 1924 Rn. 1 ff.
- Weidlich, in: Grüneberg, BGB, 83. Aufl. 2024, §§ 1924 ff., § 1931
- Lange, in: BeckOGK BGB, § 1371
