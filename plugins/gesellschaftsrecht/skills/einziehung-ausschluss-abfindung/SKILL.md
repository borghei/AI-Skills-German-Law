---
name: einziehung-ausschluss-abfindung
description: "Prüft die Trennung von einem GmbH-Gesellschafter: Einziehung nach § 34 GmbHG, Ausschluss aus wichtigem Grund, Zwangsabtretung, Abfindungsklauseln, Kapitalschutz § 30 GmbHG, Haftung der Mitgesellschafter. Use when ein Gesellschafter gegen seinen Willen ausscheiden soll."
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

# /gesellschaftsrecht:einziehung-ausschluss-abfindung

## Zweck

Die Trennung vom Mitgesellschafter ist das streitigste Mandat im GmbH-Recht. Sie scheitert typischerweise an drei Stellen: fehlende Satzungsgrundlage, Mitstimmen des Betroffenen trotz Stimmverbot, und eine Abfindung, die die GmbH nicht aus freiem Vermögen zahlen kann. Der Skill prüft den Weg zur Trennung, das Verfahren, die Abfindung und die persönliche Haftung der verbleibenden Gesellschafter.

> **Rechtsstand: Dezember 2026.** [§ 34 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__34.html) unverändert. Die Einziehung wird mit Mitteilung des Beschlusses wirksam, nicht erst mit Zahlung der Abfindung (BGH, Urt. v. 24.01.2012 – II ZR 109/11, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=24.01.2012&Aktenzeichen=II%20ZR%20109/11)). Für die GbR gelten seit 01.01.2024 die §§ 723 ff. BGB (MoPeG), siehe `/gesellschaftsrecht:gbr-mopeg-gesellschaftsregister`.

## Zuerst klären

Am stärksten bestimmen die Satzung und der behauptete Grund das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Satzungsklauseln (Einziehungsgründe, Zwangsabtretung, Abfindung, Zahlungsmodalitäten) und Zeitpunkt ihrer Aufnahme:** ohne Satzungsgrundlage keine Zwangseinziehung (§ 34 Abs. 1, 2).
- **Grund (Pfändung, Insolvenz, Tod, Pflichtverletzung, Zerwürfnis) mit Tatsachen und Datum:** trägt den wichtigen Grund und das Stimmverbot.
- **Vermögenslage der GmbH (freies Vermögen über dem Stammkapital):** entscheidet, ob die Abfindung gezahlt werden darf.

Hilfreich, aber nicht entscheidend: Gesellschafterliste, Beteiligungsquoten, Verhalten der übrigen Gesellschafter, frühere Konflikte.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Weg zur Trennung

| Weg | Grundlage | Voraussetzung |
|---|---|---|
| Einziehung (Amortisation) | § 34 GmbHG + Satzung | Zulassung in der Satzung; ohne Zustimmung nur, wenn Gründe vor Erwerb des Anteils festgelegt waren (§ 34 Abs. 2) |
| Zwangsabtretung | Satzung | Abtretungspflicht an GmbH, Mitgesellschafter oder Dritte; Beurkundung nach § 15 GmbHG |
| Ausschluss aus wichtigem Grund ohne Satzungsregel | richterrechtlich anerkannt | Ausschlussklage der GmbH nach Gesellschafterbeschluss; Gestaltungsurteil `[unverifiziert – BGH-Grundsatzentscheidung prüfen]` |
| Austritt aus wichtigem Grund | richterrechtlich | Recht des Gesellschafters, nicht der Mitgesellschafter |

### 2. Einziehungsgrund

- Typische Satzungsgründe: Pfändung des Anteils, Insolvenz des Gesellschafters, Tod (Familien-GmbH), Ende der Mitarbeit, Verletzung von Wettbewerbsverbot, **wichtiger Grund in der Person**.
- Wichtiger Grund: Verhalten, das die Fortsetzung für die übrigen unzumutbar macht (grobe Treuepflichtverletzung, Untreue, nachhaltige Blockade); Ausschluss ist **ultima ratio**.
- **Hinauskündigung ohne Grund** („freies Einziehungsrecht“) ist grundsätzlich sittenwidrig; Ausnahmen (Manager- und Mitarbeitermodelle, Erbfolge, Probezeit) eng `[unverifiziert – prüfen]`.

### 3. Verfahren

- Beschluss der Gesellschafterversammlung (§ 46 Nr. 4 GmbHG); Mehrheit nach Satzung, sonst einfache Mehrheit.
- **Stimmverbot** des Betroffenen bei Einziehung aus wichtigem Grund: Er darf nicht mitstimmen; maßgeblich ist, ob der Grund tatsächlich vorliegt (BGH, Urt. v. 04.04.2017 – II ZR 77/16, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=04.04.2017&Aktenzeichen=II%20ZR%2077/16), zur Abberufung des Gesellschafter-Geschäftsführers). In der Zwei-Personen-GmbH entscheidet damit faktisch der andere allein – die Rechtmäßigkeit wird dann im Beschlussmängelstreit geklärt.
- Ladung ordnungsgemäß, Tagesordnung mit Gegenstand und Grund ([§ 51 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__51.html)); Ergebnisfeststellung durch Versammlungsleiter.
- **Mitteilung** an den Betroffenen: Mit ihr wird die Einziehung wirksam, sofern der Beschluss nicht nichtig ist oder für nichtig erklärt wird (II ZR 109/11). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=24.01.2012&Aktenzeichen=II%20ZR%20109/11))
- Danach: neue Gesellschafterliste (§ 40); die Summe der Nennbeträge stimmt nicht mehr mit dem Stammkapital überein → Aufstockung, Neubildung oder Kapitalherabsetzung beschließen (§ 5 Abs. 3 S. 2 GmbHG) `[unverifiziert – Rechtsfolge der Divergenz prüfen]`.

### 4. Kapitalschutz (§ 34 Abs. 3, § 30 Abs. 1 GmbHG)

- Die Abfindung darf nur aus **freiem**, nicht zur Erhaltung des Stammkapitals erforderlichem Vermögen gezahlt werden.
- Steht schon bei Beschlussfassung fest, dass die Abfindung nicht aus freiem Vermögen gezahlt werden kann, ist der Beschluss nichtig.
- Zeigt sich das später: Die Gesellschafter, die die Einziehung beschlossen haben, **haften dem Ausgeschiedenen anteilig persönlich**, wenn sie weder für freies Vermögen sorgen noch die Gesellschaft auflösen (II ZR 109/11). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=24.01.2012&Aktenzeichen=II%20ZR%20109/11))
- Ausweg: Zwangsabtretung an einen zahlungsfähigen Erwerber statt Einziehung.

### 5. Abfindung

- Ohne Satzungsregel: **voller Verkehrswert** des Anteils (Ertragswert, z. B. nach IDW S 1), ohne Abschlag für Minderheit `[unverifiziert – prüfen]`.
- **Abfindungsklauseln** (Buchwert, Substanzwert, Quoten vom Verkehrswert, Ratenzahlung) sind grundsätzlich zulässig, werden aber unwirksam bzw. angepasst, wenn ein **grobes Missverhältnis** zum Verkehrswert entsteht; dann ist eine angemessene Abfindung geschuldet (BGH, Urt. v. 16.12.1991 – II ZR 58/91, BGHZ 116, 359, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=16.12.1991&Aktenzeichen=II%20ZR%2058/91)).
- Klauseln, die nur Gläubiger (Pfändung, Insolvenz) benachteiligen, sind nichtig; dieselbe Abfindung muss auch für den vergleichbaren Fall des wichtigen Grundes gelten.
- Zahlungsmodalitäten: Raten über mehrere Jahre mit Verzinsung sind üblich; zu lange Streckung ist unangemessen.

### 6. Rechtsschutz des Betroffenen

Beschlussmängelklage analog §§ 241 ff. AktG (siehe `/gesellschaftsrecht:gesellschafterbeschluss-anfechtung`), Satzungsfrist beachten; einstweiliger Rechtsschutz gegen Vollzug (Liste) möglich; Abfindungsklage gegen die GmbH, Haftungsklage gegen Mitgesellschafter.

## Ausgabeformat

```
TRENNUNG VON GESELLSCHAFTER — <GmbH> — <Betroffener> — <Datum>

I.    Weg                            [Einziehung / Zwangsabtretung / Ausschlussklage]
      Satzungsgrundlage              § <…> Satzung — vor Erwerb aufgenommen? [✅ / ❌]
II.   Grund                          <Tatsachen, Datum> — wichtiger Grund? [✅ / ⚠️ / ❌]
III.  Verfahren
      Ladung / Tagesordnung          [✅ / ❌]
      Stimmverbot Betroffener        [greift / nicht]
      Mehrheit                       <…>
      Mitteilung                     <Datum, Zugang>
IV.   Kapitalschutz § 30             freies Vermögen: <…> EUR | Abfindung: <…> EUR → [gedeckt / nicht]
V.    Abfindung                      Klausel: <…> | Verkehrswert ca.: <…> | grobes Missverhältnis? [ja / nein]
VI.   Haftung der Mitgesellschafter  [Risiko 🟢 / 🟡 / 🔴]
VII.  Folgeschritte                  Gesellschafterliste § 40 | Nennbetragsanpassung | Transparenzregister
VIII. Prozessrisiko                  Anfechtung durch Betroffenen: <Einschätzung>
```

## Risiken / typische Fehler

- **Keine Satzungsgrundlage** oder Einziehungsgrund erst nach Erwerb des Anteils eingeführt → Zwangseinziehung unzulässig (§ 34 Abs. 2).
- **Stimmverbot** missachtet: Betroffener stimmt mit oder wird ausgezählt, obwohl kein wichtiger Grund vorliegt → Beschluss angreifbar.
- **Abfindung aus gebundenem Vermögen** → Beschluss nichtig oder persönliche Haftung der Mitgesellschafter.
- **Buchwertklausel** bei hohem Ertragswert → grobes Missverhältnis, Anpassung auf angemessene Abfindung.
- **Gläubigerbenachteiligende Abfindung** nur für Pfändungsfall → nichtig.
- **Gesellschafterliste** nicht aktualisiert, Nennbeträge nicht angepasst.
- **Ausschluss ohne Abmahnung oder milderes Mittel** → fehlende Verhältnismäßigkeit.

## Quellen

### Statute

- [§ 5 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__5.html), [§ 15 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__15.html), [§ 30 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__30.html), [§ 34 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__34.html), [§ 40 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__40.html), [§ 46 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__46.html), [§ 47 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__47.html), [§ 51 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__51.html)
- [§ 138 BGB](https://www.gesetze-im-internet.de/bgb/__138.html)

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- BGH, Urt. v. 04.04.2017 – II ZR 77/16 (Stimmverbot bei Abberufung aus wichtigem Grund) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=04.04.2017&Aktenzeichen=II%20ZR%2077/16))
- BGH, Urt. v. 24.01.2012 – II ZR 109/11 (Wirksamkeit mit Mitteilung, Haftung der Mitgesellschafter) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=24.01.2012&Aktenzeichen=II%20ZR%20109/11))
- BGH, Urt. v. 16.12.1991 – II ZR 58/91, BGHZ 116, 359 (Abfindungsbeschränkung, grobes Missverhältnis) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=16.12.1991&Aktenzeichen=II%20ZR%2058/91))
