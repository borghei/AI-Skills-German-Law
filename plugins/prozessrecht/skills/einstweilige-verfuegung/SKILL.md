---
name: einstweilige-verfuegung
description: "Beantragt eine einstweilige Verfügung für Nicht-Geldansprüche: Sicherungs- und Regelungsverfügung (§§ 935, 940 ZPO), Verfügungsanspruch und Dringlichkeit, Glaubhaftmachung (§§ 920, 936 ZPO). Use when etwas sofort unterlassen, herausgegeben oder vorläufig geregelt werden muss, bevor ein Urteil kommt."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /prozessrecht:einstweilige-verfuegung

## Zweck

Die einstweilige Verfügung sichert vorläufig einen Individualanspruch (kein Geldanspruch – dafür der Arrest), wenn das reguläre Hauptsacheverfahren zu langsam wäre. Sie steht und fällt mit zwei Voraussetzungen: dem **Verfügungsanspruch** (dem materiellen Recht) und dem **Verfügungsgrund** (der Dringlichkeit). Beide müssen nur **glaubhaft gemacht**, nicht voll bewiesen werden.

## Zuerst klären

Am stärksten bestimmt das Ergebnis die Dringlichkeit, und die kann der Antragsteller durch eigenes Zuwarten selbst widerlegen. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zeitablauf seit Kenntnis vom Verstoß:** wer zu lange wartet, widerlegt den Verfügungsgrund selbst; die Gerichte setzen dafür enge Grenzen.
- **Anspruch und Ziel (Sicherung oder Regelung):** bestimmt, ob § 935 oder § 940 ZPO greift und ob eine unzulässige Vorwegnahme der Hauptsache droht.
- **Glaubhaftmachungsmittel:** ohne eidesstattliche Versicherung, Urkunden oder präsente Beweismittel scheitert der Antrag.

Hilfreich, aber nicht entscheidend: Bedrohungslage (drohende Veränderung des Status quo, wesentliche Nachteile, Gewalt), Gegner (Name, Anschrift, Vollstreckbarkeit).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Verfügungsanspruch

- Der zu sichernde **Individualanspruch** (z. B. Unterlassung aus § 1004 BGB, wettbewerbsrechtlicher Unterlassungsanspruch, Herausgabe) muss schlüssig dargelegt sein.
- Keine Geldforderung: Für die Sicherung von Geldforderungen ist der dingliche Arrest einschlägig, nicht die Verfügung.

### 2. Sicherungsverfügung ([§ 935 ZPO](https://www.gesetze-im-internet.de/zpo/__935.html))

- Zulässig, wenn zu besorgen ist, dass durch eine **Veränderung des bestehenden Zustands** die Verwirklichung des Rechts vereitelt oder wesentlich erschwert werden könnte.
- Typischer Fall: Sicherung eines bestehenden Besitz- oder Zustandsverhältnisses, Beweismittelsicherung, Verbot der Weiterveräußerung.

### 3. Regelungsverfügung ([§ 940 ZPO](https://www.gesetze-im-internet.de/zpo/__940.html))

- Zulässig zur **einstweiligen Regelung eines streitigen Rechtsverhältnisses**, wenn dies nötig erscheint, um wesentliche Nachteile abzuwenden oder drohende Gewalt zu verhindern.
- Typischer Fall: vorläufige Nutzungsregelung, Wettbewerbsverbote, Presse-/Äußerungssachen, gesellschaftsrechtliche Streitigkeiten.

### 4. Verfügungsgrund / Dringlichkeit

- Der **Verfügungsgrund** ist die Eilbedürftigkeit; er fehlt, wenn der Antragsteller nach Kenntnis des Verstoßes zu lange zuwartet (**Selbstwiderlegung der Dringlichkeit** – je nach OLG-Praxis Wochen bis wenige Monate).
- In bestimmten Bereichen (Wettbewerbsrecht, § 12 Abs. 1 UWG) wird die Dringlichkeit vermutet, ist aber widerlegbar.

### 5. Glaubhaftmachung ([§ 920 ZPO](https://www.gesetze-im-internet.de/zpo/__920.html) über [§ 936 ZPO](https://www.gesetze-im-internet.de/zpo/__936.html))

- Über § 936 ZPO gelten die Arrestvorschriften entsprechend: Verfügungsanspruch und Verfügungsgrund sind **glaubhaft zu machen** (§ 920 Abs. 2 ZPO).
- Mittel: **eidesstattliche Versicherung** (§ 294 ZPO), Urkunden, präsente Beweismittel. Vollbeweis ist nicht erforderlich, ein überwiegendes Wahrscheinlichkeitsmaß genügt.

### 6. Verfahren und Entscheidung

- Bei **Dringlichkeit** kann das Gericht ohne mündliche Verhandlung durch Beschluss entscheiden (§ 937 Abs. 2 ZPO); andernfalls durch Urteil nach mündlicher Verhandlung.
- Rechtsbehelfe des Gegners: **Widerspruch** (§ 924 ZPO), Antrag auf Anordnung der Klageerhebung (§ 926 ZPO), Aufhebung wegen veränderter Umstände (§ 927 ZPO).
- **Vollziehungsfrist**: Die Verfügung ist binnen eines Monats zu vollziehen (§ 929 Abs. 2 ZPO über § 936 ZPO).

### 7. Grenzen

- Grundsatz: keine **Vorwegnahme der Hauptsache**; bei Leistungsverfügungen (z. B. Unterhalt) ausnahmsweise zulässig, wenn der Antragsteller sonst irreparable Nachteile erleidet.
- Schadensersatzrisiko nach § 945 ZPO, wenn sich die Verfügung als von Anfang an ungerechtfertigt erweist.

## Risiken / typische Fehler

- **Dringlichkeit** durch Zuwarten selbst widerlegt: Der Verfügungsgrund entfällt, weil zwischen Kenntnis und Antrag zu viel Zeit verstrichen ist.
- **Glaubhaftmachung** unzureichend: bloße Behauptung ohne eidesstattliche Versicherung oder präsente Mittel – Antrag wird zurückgewiesen.
- **Vorwegnahme** der Hauptsache: Der Antrag geht über reine Sicherung hinaus und nimmt das Endergebnis vorweg, ohne dass eine Ausnahme vorliegt.
- **Vollziehungsfrist** des § 929 ZPO versäumt: Die erwirkte Verfügung wird nicht binnen Monatsfrist vollzogen und damit wirkungslos.

## Ausgabeformat

```
EINSTWEILIGE VERFÜGUNG — <Begehren> — <Datum>

I.    Verfügungsanspruch        Anspruchsgrundlage: <…>  [schlüssig? ja/nein]
II.   Verfügungsart
      - Sicherungsverfügung § 935 [Veränderung des Status quo droht? ja/nein]
      - Regelungsverfügung § 940  [wesentliche Nachteile/Gewalt? ja/nein]
III.  Verfügungsgrund / Dringlichkeit
      Kenntnis am <…> / Antrag am <…>  [Selbstwiderlegung? ja/nein]
IV.   Glaubhaftmachung § 920/§ 936  Mittel: <eidesstattl. Versicherung/Urkunden>
V.    Verfahren                  [Beschluss ohne mV / Urteil nach mV]
      Vollziehungsfrist § 929    1 Monat ab Zustellung
VI.   Antrag (bestimmt)          <Unterlassung/Vornahme — Wortlaut>
                                 [Vorwegnahme der Hauptsache? ja/nein]

Empfehlung: <…>  / Risiko § 945 ZPO: <…>
```

## Quellen

### Statute

- [§ 935 ZPO](https://www.gesetze-im-internet.de/zpo/__935.html) (Sicherungsverfügung), [§ 940 ZPO](https://www.gesetze-im-internet.de/zpo/__940.html) (Regelungsverfügung)
- [§ 936 ZPO](https://www.gesetze-im-internet.de/zpo/__936.html) (entsprechende Anwendung der Arrestvorschriften), [§ 920 ZPO](https://www.gesetze-im-internet.de/zpo/__920.html) (Glaubhaftmachung)
- [§ 929 ZPO](https://www.gesetze-im-internet.de/zpo/__929.html) (Vollziehungsfrist), [§ 924 ZPO](https://www.gesetze-im-internet.de/zpo/__924.html) (Widerspruch), [§ 945 ZPO](https://www.gesetze-im-internet.de/zpo/__945.html) (Schadensersatz)
- [§ 12 UWG](https://www.gesetze-im-internet.de/uwg_2004/__12.html) (Dringlichkeitsvermutung im Wettbewerbsrecht)

### Kommentare

- Drescher, in: Musielak/Voit, ZPO, 22. Aufl. 2025, §§ 935 ff. Rn. 1 ff.
- Vollkommer, in: Zöller, ZPO, 36. Aufl. 2025, § 940 Rn. 1 ff.

### Rechtsprechung

- Zur Selbstwiderlegung der Dringlichkeit durch Zuwarten besteht gefestigte OLG-Rechtsprechung (Aktenzeichen je nach OLG vor Zitat verifizieren) `[unverifiziert – prüfen]`
