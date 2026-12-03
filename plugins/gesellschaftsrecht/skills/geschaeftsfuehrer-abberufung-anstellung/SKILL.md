---
name: geschaeftsfuehrer-abberufung-anstellung
description: "Trennt GmbH-Geschäftsführer sauber: Abberufung nach § 38 GmbHG, Zuständigkeit, Stimmverbot, Kündigung des Anstellungsvertrags nach § 626 BGB mit Zwei-Wochen-Frist, Registeranmeldung. Use when ein Geschäftsführer abberufen oder gekündigt werden soll oder sich dagegen wehrt."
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

# /gesellschaftsrecht:geschaeftsfuehrer-abberufung-anstellung

## Zweck

Organstellung und Anstellungsvertrag sind zwei getrennte Rechtsverhältnisse: Die Abberufung ist fast immer möglich, die fristlose Kündigung des Dienstvertrags nur mit wichtigem Grund und binnen zwei Wochen. Wer beides vermengt, zahlt Gehalt bis zum Vertragsende. Der Skill führt durch Zuständigkeit, Beschluss, Kündigung, Register und Abwicklung und deckt die Gegenposition des Geschäftsführers ab.

> **Rechtsstand: Dezember 2026.** [§ 38 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__38.html) enthält seit dem FüPoG II (2021) in Abs. 3 ein Recht des Geschäftsführers, bei Mutterschutz, Elternzeit, Pflege oder Krankheit um vorübergehenden Widerruf mit Wiederbestellungszusage zu ersuchen, sofern ein weiterer Geschäftsführer bestellt ist. Im Übrigen unverändert.

## Zuerst klären

Am stärksten bestimmen Satzung, Gesellschafterstruktur und der Inhalt des Anstellungsvertrags das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Satzung (Beschränkung der Abberufung auf wichtigen Grund, Sonderrechte, Aufsichtsrat/Beirat, Mitbestimmung):** bestimmt, wer abberuft und ob ein Grund nötig ist.
- **Ist der Geschäftsführer Gesellschafter, mit welcher Quote:** entscheidet über Stimmverbot und Mehrheiten.
- **Anstellungsvertrag (Laufzeit, Kündigungsfristen, Koppelungsklausel, Freistellung, Wettbewerbsverbot, Abfindung) und Tatsachen für einen wichtigen Grund mit Datum der Kenntnis:** tragen Kündigung und Zwei-Wochen-Frist.

Hilfreich, aber nicht entscheidend: D&O-Police, Vollmachten und Bankzugänge, offene Bonusansprüche, Sozialversicherungsstatus.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Zuständigkeit

- **Gesellschafterversammlung** für Bestellung, Abberufung und Entlastung ([§ 46 Nr. 5 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__46.html)) und als Annex für Abschluss, Änderung und Kündigung des Anstellungsvertrags `[unverifiziert – BGH-Fundstelle prüfen]`.
- Abweichend: Satzung (Beirat, fakultativer Aufsichtsrat); in der nach MitbestG mitbestimmten GmbH der **Aufsichtsrat** (§ 31 MitbestG i. V. m. § 84 AktG).
- Erklärung gegenüber dem Geschäftsführer durch die Gesellschaft, vertreten durch die Gesellschafter oder einen ermächtigten Vertreter (nicht durch den Mitgeschäftsführer allein ohne Beschluss).

### 2. Abberufung (§ 38 GmbHG)

- **Jederzeit** widerruflich (Abs. 1), unbeschadet der Ansprüche aus dem Anstellungsvertrag.
- Satzung kann die Abberufung auf **wichtige Gründe** beschränken (Abs. 2): grobe Pflichtverletzung, Unfähigkeit zur ordnungsmäßigen Geschäftsführung, Vertrauensverlust aus sachlichem Grund.
- **Gesellschafter-Geschäftsführer:** Bei Abberufung aus wichtigem Grund kein Stimmrecht; maßgeblich ist, ob der Grund bei der Abstimmung objektiv vorlag (BGH, Urt. v. 04.04.2017 – II ZR 77/16, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=04.04.2017&Aktenzeichen=II%20ZR%2077/16)). Ohne wichtigen Grund stimmt er mit und kann bei Mehrheit die Abberufung verhindern; Sonderrecht auf Geschäftsführung (Satzung) prüfen.
- Ladung mit Tagesordnung ([§ 51 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__51.html)), Feststellung des Ergebnisses, Protokoll.
- Wirkung mit Zugang der Erklärung; Streit über Wirksamkeit im Beschlussmängelverfahren (siehe `/gesellschaftsrecht:gesellschafterbeschluss-anfechtung`).

### 3. Kündigung des Anstellungsvertrags

| Art | Voraussetzung | Frist |
|---|---|---|
| Ordentlich | Vertrag unbefristet oder Kündigungsrecht vereinbart | vertraglich; sonst für Fremd- und Minderheitsgesellschafter-GF nach h. M. [§ 622 BGB](https://www.gesetze-im-internet.de/bgb/__622.html) analog `[unverifiziert – prüfen]`; KSchG gilt nicht (§ 14 Abs. 1 Nr. 1 KSchG) |
| Außerordentlich | wichtiger Grund ([§ 626 BGB](https://www.gesetze-im-internet.de/bgb/__626.html)) | **zwei Wochen** ab Kenntnis des Kündigungsberechtigten |
| Koppelungsklausel | Vertrag endet mit Abberufung | nur mit Frist des § 622 BGB wirksam, keine Umgehung `[unverifiziert – prüfen]` |

- **Zwei-Wochen-Frist:** beginnt mit Kenntnis der **Gesellschafterversammlung als Kollegialorgan**; die Kenntnis einzelner Gesellschafter genügt nicht, aber eine unangemessene Verzögerung der Einberufung geht zulasten der Gesellschaft (BGH, Urt. v. 15.06.1998 – II ZR 318/96, BGHZ 139, 89, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=15.06.1998&Aktenzeichen=II%20ZR%20318/96)).
- **Abmahnung** beim Organmitglied regelmäßig entbehrlich `[unverifiziert – prüfen]`.
- **AGG:** Für Bestellung und Abberufung als Zugang zur Erwerbstätigkeit gilt das AGG (§ 6 Abs. 3 AGG) – Altersgründe sind riskant.
- Unionsrechtlich kann ein weisungsgebundener Fremdgeschäftsführer Arbeitnehmer sein (Mutterschutz, Massenentlassung) `[unverifiziert – EuGH-Rechtsprechung prüfen]`.

### 4. Register und Außenwirkung

- Anmeldung des Ausscheidens zum Handelsregister durch die verbleibenden Geschäftsführer in vertretungsberechtigter Zahl ([§ 39 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__39.html)), öffentlich beglaubigt.
- Bis zur Eintragung und Bekanntmachung: Rechtsschein nach § 15 Abs. 1 HGB; Vollmachten, Bankzugänge, Signaturen sofort sperren.
- Führungslosigkeit vermeiden: neuer Geschäftsführer gleichzeitig bestellen (sonst Notgeschäftsführer, Antragspflicht der Gesellschafter nach § 15a Abs. 3 InsO).

### 5. Abwicklung

- Freistellung unter Fortzahlung, Herausgabe von Unterlagen, nachvertragliches Wettbewerbsverbot (Karenzentschädigung vertraglich, §§ 74 ff. HGB nicht direkt anwendbar).
- Entlastung und Generalbereinigung nur bewusst erteilen (§ 46 Nr. 5); Haftungsansprüche zuvor prüfen (siehe `/gesellschaftsrecht:gmbh-geschaeftsfuehrerhaftung`).
- Aufhebungsvertrag: Zuständigkeit wie bei Kündigung; Abfindung, Bonus, D&O-Nachmeldefrist regeln.

### 6. Sicht des Geschäftsführers

- Wichtigen Grund und Zwei-Wochen-Frist angreifen; Zuständigkeitsmängel rügen.
- Gesellschafter-GF: Beschlussmängelklage, einstweilige Verfügung bei offensichtlich fehlendem wichtigem Grund.
- Fremd-GF: Vergütungsklage (Annahmeverzug), keine Wiedereinsetzung in das Amt.

## Ausgabeformat

```
GF-TRENNUNG — <GmbH> — <Geschäftsführer> — <Datum>

I.    Zuständigkeit                 [Gesellschafterversammlung / Aufsichtsrat / Beirat]
II.   Abberufung § 38               [frei / nur aus wichtigem Grund (Satzung)]
      Stimmverbot Gesellschafter-GF [greift / nicht] — Mehrheit: <…>
      Ladung / Tagesordnung         [✅ / ❌]
III.  Anstellungsvertrag
      ordentliche Kündigung         Frist: <…> → Ende: <Datum>
      außerordentlich § 626 BGB     wichtiger Grund: <…>
      Zwei-Wochen-Frist             Kenntnis Gesellschafterversammlung: <Datum> → Ablauf: <Datum>
      Koppelungsklausel             [vorhanden / nicht] — Wirkung: <…>
IV.   Registeranmeldung § 39        Anmeldung durch: <…> | Sperren: Vollmachten, Banken
V.    Abwicklung                    Freistellung | Wettbewerbsverbot | Entlastung: [nein / ja, Umfang]
VI.   Prozessrisiko                 [🟢 / 🟡 / 🔴] — Beschlussmängelklage / Vergütungsklage
VII.  Beschluss- und Kündigungsentwurf
```

## Risiken / typische Fehler

- **Zwei-Wochen-Frist** des § 626 Abs. 2 BGB versäumt, weil die Gesellschafterversammlung zu spät einberufen wurde → nur ordentliche Kündigung, Gehalt bis Vertragsende.
- **Organ und Vertrag vermengt:** Abberufung als Kündigung behandelt (oder umgekehrt).
- **Falsches Organ** kündigt (Mitgeschäftsführer statt Gesellschafterversammlung, Gesellschafter statt Aufsichtsrat) → unwirksam.
- **Stimmverbot** des Gesellschafter-Geschäftsführers falsch beurteilt → Beschluss angreifbar oder Abberufung blockiert.
- **Registeranmeldung** verzögert → Rechtsschein, Vertretungsmissbrauch durch den Abberufenen.
- **Entlastung** vorschnell erteilt → Ersatzansprüche abgeschnitten.
- **Altersbezogene Begründung** → Entschädigung nach AGG.

## Quellen

### Statute

- [§ 6 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__6.html), [§ 35 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__35.html), [§ 38 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__38.html), [§ 39 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__39.html), [§ 46 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__46.html), [§ 47 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__47.html), [§ 51 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__51.html)
- [§ 622 BGB](https://www.gesetze-im-internet.de/bgb/__622.html), [§ 626 BGB](https://www.gesetze-im-internet.de/bgb/__626.html)
- [§ 15 HGB](https://www.gesetze-im-internet.de/hgb/__15.html), [§ 14 KSchG](https://www.gesetze-im-internet.de/kschg/__14.html), [§ 6 AGG](https://www.gesetze-im-internet.de/agg/__6.html), [§ 15a InsO](https://www.gesetze-im-internet.de/inso/__15a.html)

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- BGH, Urt. v. 04.04.2017 – II ZR 77/16 (Stimmverbot bei Abberufung aus wichtigem Grund) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=04.04.2017&Aktenzeichen=II%20ZR%2077/16))
- BGH, Urt. v. 15.06.1998 – II ZR 318/96, BGHZ 139, 89 (Beginn der Zwei-Wochen-Frist) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=15.06.1998&Aktenzeichen=II%20ZR%20318/96))
