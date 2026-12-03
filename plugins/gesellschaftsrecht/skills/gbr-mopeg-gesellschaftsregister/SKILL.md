---
name: gbr-mopeg-gesellschaftsregister
description: "Prüft die GbR nach dem MoPeG (§§ 705 ff. BGB): Rechtsfähigkeit, Gesellschaftsregister (§ 707 BGB) und Voreintragung für Grundbuch und GmbH-Anteile, Haftung, Ausscheiden, Abfindung. Use when eine GbR Immobilien oder Anteile hält, ein Gesellschafter ausscheidet oder ein Vertrag zu entwerfen ist."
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

# /gesellschaftsrecht:gbr-mopeg-gesellschaftsregister

## Zweck

Seit dem MoPeG ist die GbR ein anderes Rechtsgebilde: Beim Tod oder bei Kündigung eines Gesellschafters wird sie nicht mehr aufgelöst, sondern der Gesellschafter scheidet aus; Grundbesitz und GmbH-Anteile lassen sich nur noch nach Eintragung im Gesellschaftsregister erwerben oder übertragen. Alte Gesellschaftsverträge passen oft nicht mehr. Der Skill ordnet die GbR ein, prüft den Registerbedarf und gestaltet Ausscheiden, Haftung und Abfindung.

> **Rechtsstand: Dezember 2026.** Personengesellschaftsrechtsmodernisierungsgesetz (MoPeG) in Kraft seit 01.01.2024; Gesellschaftsregister bei den Amtsgerichten. Die Eintragung ist freiwillig ([§ 707 Abs. 1 BGB](https://www.gesetze-im-internet.de/bgb/__707.html)), aber Voraussetzung für Grundbucheintragungen ([§ 47 Abs. 2 GBO](https://www.gesetze-im-internet.de/gbo/__47.html)) und die Aufnahme in die GmbH-Gesellschafterliste ([§ 40 Abs. 1 S. 3 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__40.html)). Eingetragene GbR sind transparenzregisterpflichtig ([§ 20 Abs. 1 GwG](https://www.gesetze-im-internet.de/gwg_2017/__20.html)).

## Zuerst klären

Am stärksten bestimmen Zweck der GbR und das, was sie hält, das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Rechtsfähig oder nicht (tritt die GbR nach außen auf, hält sie Vermögen):** nur die rechtsfähige GbR hat Vermögen und kann eingetragen werden.
- **Registerrelevante Vermögenswerte (Grundstücke, GmbH-Anteile, Aktien, Beteiligungen an anderen Gesellschaften):** erzwingt faktisch die Eintragung vor der nächsten Verfügung.
- **Gesellschaftsvertrag (alt oder neu, Regelungen zu Tod, Kündigung, Abfindung, Geschäftsführung):** zeigt, wo das neue Recht dispositiv eingreift.

Hilfreich, aber nicht entscheidend: Zahl der Gesellschafter, Erbfälle, Gläubiger, steuerliche Einordnung (vermögensverwaltend oder gewerblich).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Einordnung ([§ 705 BGB](https://www.gesetze-im-internet.de/bgb/__705.html))

- **Rechtsfähige GbR:** soll nach dem gemeinsamen Willen am Rechtsverkehr teilnehmen (§ 705 Abs. 2 Alt. 1); im Verhältnis zu Dritten entsteht sie mit Teilnahme am Rechtsverkehr, spätestens mit Eintragung ([§ 719 BGB](https://www.gesetze-im-internet.de/bgb/__719.html)). Vermögen gehört der Gesellschaft (§ 713 BGB).
- **Nicht rechtsfähige GbR** (Innengesellschaft): kein Vermögen ([§ 740 BGB](https://www.gesetze-im-internet.de/bgb/__740.html)), endet u. a. durch Tod oder Kündigung (§ 740a BGB).
- Abgrenzung zur OHG: Betreibt die GbR ein Handelsgewerbe, ist sie OHG; Statuswechsel nach § 707c BGB.

### 2. Gesellschaftsregister (§§ 707–707d BGB)

- Anmeldung durch alle Gesellschafter, öffentlich beglaubigt (auch online per Video), mit Name, Sitz, Anschrift, Gesellschaftern, Vertretungsbefugnis (§ 707 Abs. 2, 4 BGB); Ausscheiden und Eintritt von Gesellschaftern sind danach anmeldepflichtig (§ 707 Abs. 3 S. 2 BGB).
- Folge der Eintragung: Namenszusatz „eingetragene Gesellschaft bürgerlichen Rechts“ oder „eGbR“ (§ 707a Abs. 2 BGB); Registerpublizität entsprechend § 15 HGB; Transparenzregisterpflicht.
- **Voreintragungsobliegenheit:** Grundbuch (§ 47 Abs. 2 GBO), GmbH-Gesellschafterliste (§ 40 Abs. 1 S. 3 GmbHG), Aktienregister; ohne Eintragung kein Erwerb und keine Verfügung über diese Rechte.
- Altbestand: Im Grundbuch stehende „alte“ GbR muss vor jeder Verfügung (Verkauf, Belastung) erst ins Gesellschaftsregister und dann im Grundbuch umgeschrieben werden – Zeit für den Notartermin einplanen.

### 3. Geschäftsführung, Vertretung, Beschlüsse

- Geschäftsführung durch alle gemeinsam, für außergewöhnliche Geschäfte Beschluss aller ([§ 715 BGB](https://www.gesetze-im-internet.de/bgb/__715.html)).
- Vertretung gemeinschaftlich, soweit der Vertrag nichts anderes bestimmt ([§ 720 BGB](https://www.gesetze-im-internet.de/bgb/__720.html)); Beschränkungen gegenüber Dritten unwirksam (§ 720 Abs. 3).
- Beschlüsse einstimmig ([§ 714 BGB](https://www.gesetze-im-internet.de/bgb/__714.html)); Stimmkraft und Gewinnanteil vorrangig nach vereinbarten Beteiligungsverhältnissen (§ 709 Abs. 3 BGB).
- Beschlussmängelrecht nach §§ 110 ff. HGB gilt für die GbR nicht automatisch; der Vertrag kann es für anwendbar erklären `[unverifiziert – prüfen]`.

### 4. Haftung

- Gesellschafter haften für Verbindlichkeiten der GbR persönlich und gesamtschuldnerisch ([§ 721 BGB](https://www.gesetze-im-internet.de/bgb/__721.html)); abweichende Vereinbarung gegenüber Dritten unwirksam.
- Eintretende haften für Altverbindlichkeiten ([§ 721a BGB](https://www.gesetze-im-internet.de/bgb/__721a.html)).
- Ausgeschiedene haften für bis dahin begründete Verbindlichkeiten fünf Jahre nach (**Nachhaftung**, [§ 728b BGB](https://www.gesetze-im-internet.de/bgb/__728b.html)); die Frist beginnt mit Kenntnis des Gläubigers vom Ausscheiden oder mit dessen Eintragung im Gesellschaftsregister.
- Haftungsbeschränkung nur individualvertraglich mit dem Gläubiger oder durch Wechsel in GmbH & Co. KG.

### 5. Ausscheiden statt Auflösung

- Tod, Kündigung durch den Gesellschafter, Insolvenz, Kündigung durch Privatgläubiger und Ausschließung führen zum **Ausscheiden**, nicht zur Auflösung, sofern der Vertrag nichts anderes vorsieht ([§ 723 BGB](https://www.gesetze-im-internet.de/bgb/__723.html)).
- Ordentliche Kündigung bei unbestimmter Dauer: drei Monate zum Ende des Kalenderjahres ([§ 725 BGB](https://www.gesetze-im-internet.de/bgb/__725.html)).
- **Ausschließung aus wichtigem Grund** durch Beschluss der übrigen ([§ 727 BGB](https://www.gesetze-im-internet.de/bgb/__727.html)).
- Tod: Ohne Nachfolgeklausel scheidet der Erbe aus und erhält die Abfindung; mit Nachfolgeklausel rückt er ein; erfüllt die GbR die Eintragungsvoraussetzungen des § 107 Abs. 1 HGB, kann der Erbe die Stellung als Kommanditist beantragen oder ausscheiden (§ 724 BGB).

### 6. Abfindung ([§ 728 BGB](https://www.gesetze-im-internet.de/bgb/__728.html))

- Anspruch gegen die Gesellschaft auf **angemessene Abfindung** nach dem Wert des Anteils und Befreiung von der Haftung; Schätzung zulässig.
- Abfindungsklauseln wie bei der GmbH: Grenze ist das grobe Missverhältnis zum Verkehrswert.
- Fehlbetrag: Ausgeschiedener haftet anteilig (§ 728a BGB).

### 7. Altverträge prüfen (Übergangsfolgen)

Klauseln, die nach altem Recht nötig waren (Fortsetzungsklausel), sind jetzt Gesetz; dafür können alte Regelungen zu Stimmrecht nach Köpfen, Gewinnverteilung und Auflösung beim Tod dem neuen dispositiven Recht widersprechen. Ein Gesellschafter konnte bis 31.12.2024 verlangen, das alte Recht zum Ausscheiden weiter anzuwenden (Opt-out nach Art. 229 § 61 EGBGB, schriftliches Verlangen; durch Gesellschafterbeschluss zurückweisbar). Wurde es ausgeübt, gilt für das Ausscheiden weiter altes Recht.

## Ausgabeformat

```
GbR-PRÜFUNG (MoPeG) — <Name der GbR> — <Datum>

I.    Einordnung                    [rechtsfähig / Innengesellschaft / tatsächlich OHG]
II.   Registerbedarf                Grundbesitz: <…> | GmbH-Anteile: <…> | sonstige: <…>
      Eintragung im Gesellschaftsregister   [vorhanden / erforderlich vor <Verfügung>]
III.  Transparenzregister           [Mitteilung nach Eintragung erforderlich]
IV.   Geschäftsführung / Vertretung Vertrag: <…> | gesetzlich: gemeinsam
V.    Haftung                        persönlich § 721 | Nachhaftung § 728b: <…>
VI.   Ausscheiden                    Grund: <…> | Zeitpunkt: <…>
VII.  Abfindung § 728                Klausel: <…> | Wert ca.: <…>
VIII. Vertragsanpassung              Klauseln, die dem neuen Recht widersprechen: <…>
```

## Risiken / typische Fehler

- **Voreintragung vergessen:** Grundstücksverkauf oder Anteilsübertragung scheitert, weil die GbR nicht im Gesellschaftsregister steht.
- **Altes Recht angewendet:** Auflösung beim Tod eines Gesellschafters angenommen, obwohl er seit 2024 nur ausscheidet.
- **Transparenzregister** nach Eintragung nicht bedient → Bußgeld nach § 56 GwG.
- **Haftungsbeschränkung im Vertrag** gegenüber Dritten für wirksam gehalten (§ 721 S. 2 BGB).
- **Nachhaftung** des ausgeschiedenen Gesellschafters: Ohne Eintragung des Ausscheidens läuft die Fünfjahresfrist erst ab Kenntnis des jeweiligen Gläubigers.
- **Abfindungsklausel** aus Altvertrag ohne Prüfung auf grobes Missverhältnis übernommen.

## Quellen

### Statute

- [§ 705 BGB](https://www.gesetze-im-internet.de/bgb/__705.html), [§ 707 BGB](https://www.gesetze-im-internet.de/bgb/__707.html), [§ 707a BGB](https://www.gesetze-im-internet.de/bgb/__707a.html), [§ 707c BGB](https://www.gesetze-im-internet.de/bgb/__707c.html), [§ 709 BGB](https://www.gesetze-im-internet.de/bgb/__709.html), [§ 713 BGB](https://www.gesetze-im-internet.de/bgb/__713.html), [§ 714 BGB](https://www.gesetze-im-internet.de/bgb/__714.html), [§ 715 BGB](https://www.gesetze-im-internet.de/bgb/__715.html), [§ 719 BGB](https://www.gesetze-im-internet.de/bgb/__719.html), [§ 720 BGB](https://www.gesetze-im-internet.de/bgb/__720.html), [§ 721 BGB](https://www.gesetze-im-internet.de/bgb/__721.html), [§ 721a BGB](https://www.gesetze-im-internet.de/bgb/__721a.html), [§ 723 BGB](https://www.gesetze-im-internet.de/bgb/__723.html), [§ 724 BGB](https://www.gesetze-im-internet.de/bgb/__724.html), [§ 725 BGB](https://www.gesetze-im-internet.de/bgb/__725.html), [§ 727 BGB](https://www.gesetze-im-internet.de/bgb/__727.html), [§ 728 BGB](https://www.gesetze-im-internet.de/bgb/__728.html), [§ 728a BGB](https://www.gesetze-im-internet.de/bgb/__728a.html), [§ 728b BGB](https://www.gesetze-im-internet.de/bgb/__728b.html), [§ 740 BGB](https://www.gesetze-im-internet.de/bgb/__740.html), [§ 740a BGB](https://www.gesetze-im-internet.de/bgb/__740a.html)
- [§ 47 GBO](https://www.gesetze-im-internet.de/gbo/__47.html), [§ 40 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__40.html), [§ 20 GwG](https://www.gesetze-im-internet.de/gwg_2017/__20.html), [§ 56 GwG](https://www.gesetze-im-internet.de/gwg_2017/__56.html)
