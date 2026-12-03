---
name: auskunftsersuchen-art-15
description: "Bearbeitet ein Auskunftsersuchen nach Art. 15 DSGVO: Identität, Umfang lit. a–h, Datenkopie Abs. 3, Beschränkungen (Art. 15 Abs. 4, § 34 BDSG), Monatsfrist Art. 12 Abs. 3, Missbrauchseinwand. Use when eine Person Auskunft oder eine Kopie ihrer Daten verlangt, oft als Vorbereitung eines Streits."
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

# /datenschutzrecht:auskunftsersuchen-art-15

## Zweck

Art. 15-Anfragen sind oft die Vorbereitung einer Forderung (Schadensersatz Art. 82 DSGVO, Kündigungsschutzprozess, Bewerberstreit). Der Skill prüft Identität, Umfang, Fristen und Beschränkungen und entwirft eine Antwort, die weder zu viel (Daten Dritter, Geschäftsgeheimnisse) noch zu wenig (konkrete Empfänger, Kopie) preisgibt.

> **Rechtsstand: Dezember 2026.** Berücksichtigt: EuGH C-526/24 (*Brillen Rottler*, 19.03.2026) zum Missbrauchseinwand schon beim ersten Antrag, EuGH C-203/22 (Scoring-Erklärung), der neue [§ 37a BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__37a.html) (Scoring, ersetzt den weggefallenen § 31 BDSG). Die Digital-Omnibus-Vorschläge zur DSGVO sind nicht beschlossen (Ratsmandat 21.10.2026, Parlament offen) und hier nicht als geltendes Recht behandelt. ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24), [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=27.02.2025&Aktenzeichen=C-203/22))

## Zuerst klären

Am stärksten bestimmen Eingangsdatum und Beziehung zum Anfragenden das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Eingangsdatum und Kanal:** startet die Monatsfrist des Art. 12 Abs. 3 DSGVO und bestimmt, ob elektronisch zu antworten ist.
- **Beziehung und Vorgeschichte (Kunde, Bewerber, Beschäftigter, laufender Streit):** entscheidet über Systeme, Beschäftigtendaten und einen möglichen Missbrauchseinwand.
- **Betroffene Systeme und Dienstleister (CRM, HR, Marketing, Auskunfteien, Drittland):** bestimmt Umfang und Empfängerangaben.

Hilfreich, aber nicht entscheidend: Wortlaut der Anfrage, frühere Ersuchen derselben Person, Löschkonzept.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Identitätsprüfung ([Art. 12 Abs. 6 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

Nur bei begründeten Zweifeln zusätzliche Informationen verlangen. Verhältnismäßig ist der Abgleich bekannter Daten (Kundennummer, Geburtsdatum, Adresse); eine pauschale Ausweiskopie ist es regelmäßig nicht (EDPB-Leitlinien 01/2022, Version 2.0). Ob die Rückfrage den Fristlauf aufschiebt, regelt die DSGVO nicht ausdrücklich (nach EDPB-Lesart läuft die Frist ab Eingang der zur Identifizierung nötigen Angaben `[unverifiziert – prüfen]`); die Rückfrage deshalb sofort stellen.

### 2. Fristen ([Art. 12 Abs. 3 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679))

- **1 Monat** ab Eingang; Verlängerung um weitere 2 Monate nur bei Komplexität oder Vielzahl der Anträge, mit Begründung **innerhalb des ersten Monats**.
- Eingangsbestätigung mit Fristende umgehend versenden.

### 3. Umfang (Art. 15 Abs. 1 lit. a–h DSGVO)

a) Verarbeitungszwecke · b) Datenkategorien · c) Empfänger · d) Speicherdauer oder Kriterien · e) Rechte auf Berichtigung, Löschung, Einschränkung, Widerspruch · f) Beschwerderecht · g) Herkunft · h) automatisierte Entscheidung einschließlich aussagekräftiger Informationen über die involvierte Logik

- **Empfänger konkret:** Die betroffene Person kann die Identität der konkreten Empfänger verlangen; Kategorien genügen nur, wenn eine Identifizierung unmöglich ist oder der Antrag offenkundig unbegründet oder exzessiv ist (EuGH, Urt. v. 12.01.2023 – C-154/21, *Österreichische Post*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=12.01.2023&Aktenzeichen=C-154/21)).
- **Zugriffsprotokolle:** Auskunft auch über Zeitpunkt und Zweck von Abfragen der Daten (EuGH, Urt. v. 22.06.2023 – C-579/21, *Pankki S*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=22.06.2023&Aktenzeichen=C-579/21)); ob auch die Identität der abfragenden Mitarbeiter geschuldet ist, an Rn. 83 des Urteils prüfen `[unverifiziert – prüfen]`.
- **Scoring (lit. h):** Geschuldet ist eine verständliche Erklärung des tatsächlich angewandten Verfahrens und der Grundsätze; Geschäftsgeheimnisse sperren nicht absolut, sondern werden von Gericht oder Behörde abgewogen (EuGH, Urt. v. 27.02.2025 – C-203/22, *Dun & Bradstreet Austria*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=27.02.2025&Aktenzeichen=C-203/22)). Für Auskunfteien und Scorer zusätzlich der Auskunftsanspruch nach [§ 37a Abs. 4 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__37a.html) (genutzte Daten, Gewichtung der Kriterien, Aussagekraft, Empfänger der Werte).

### 4. Datenkopie (Art. 15 Abs. 3 DSGVO)

„Kopie“ heißt originalgetreue und verständliche Reproduktion aller Daten; Auszüge aus Dokumenten oder ganze Dokumente sind zu liefern, wenn der Kontext für das Verständnis unerlässlich ist (EuGH, Urt. v. 04.05.2023 – C-487/21, *CRIF*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.05.2023&Aktenzeichen=C-487/21)). Die erste Kopie ist unentgeltlich, das Motiv des Antrags ist unerheblich (EuGH, Urt. v. 26.10.2023 – C-307/22, *FT/DW*, Patientenakte, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=26.10.2023&Aktenzeichen=C-307/22)).

Format: bei elektronischem Antrag in gängigem elektronischem Format (Art. 15 Abs. 3 S. 3). Wer im Prozess „Kopien aller E-Mails“ einklagt, muss die E-Mails bestimmt bezeichnen (BAG, Urt. v. 27.04.2021 – 2 AZR 342/20, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=27.04.2021&Aktenzeichen=2%20AZR%20342/20)).

### 5. Beschränkungen (Art. 15 Abs. 4 DSGVO; [§ 34 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__34.html))

- **Art. 15 Abs. 4:** Rechte und Freiheiten anderer (Daten Dritter, Geschäftsgeheimnisse nach dem GeschGehG) – schwärzen, nicht pauschal verweigern.
- **§ 34 Abs. 1 BDSG:** keine Auskunft, wenn nach § 33 Abs. 1 Nr. 1, Nr. 2 lit. b oder Abs. 3 BDSG keine Informationspflicht besteht, oder wenn Daten nur wegen gesetzlicher Aufbewahrungspflichten gespeichert sind oder ausschließlich der Datensicherung oder Datenschutzkontrolle dienen und die Auskunft unverhältnismäßigen Aufwand erfordert. Weitere Ausnahmen über § 34 Abs. 1 BDSG i. V. m. § 29 Abs. 1 S. 2 BDSG (Geheimhaltungspflichten, etwa anwaltliche Mandatsgeheimnisse).
- **§ 34 Abs. 2 BDSG:** Gründe der Verweigerung dokumentieren und gegenüber der Person begründen.

### 6. Kostenfreiheit und Missbrauch (Art. 12 Abs. 5 DSGVO)

Grundsätzlich unentgeltlich. Bei offenkundig unbegründeten oder exzessiven Anträgen: angemessenes Entgelt oder Weigerung; **Beweislast beim Verantwortlichen**. Auch ein **erster** Antrag kann exzessiv sein, wenn der Verantwortliche eine missbräuchliche Absicht nachweist, etwa das künstliche Herbeiführen von Schadensersatzansprüchen (EuGH, Urt. v. 19.03.2026 – C-526/24, *Brillen Rottler*, Pressemitteilung Nr. 38/26 des EuGH). Der Einwand braucht konkrete Indizien (Serienanfragen, Musterschreiben, Vergleichsangebot im selben Atemzug), nicht bloßen Prozessbezug. ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24))

### 7. Beschäftigte und Bewerber

Interne Bewertungen und Vermerke sind personenbezogene Daten der bewerteten Person; Schutz von Hinweisgebern und Kollegen über Art. 15 Abs. 4 (Schwärzen). Zum Beschäftigtendatenschutz nach § 26 BDSG siehe `/datenschutzrecht:beschaeftigtendatenschutz`.

## Ausgabeformat

```
DSGVO-AUSKUNFTSERSUCHEN – Antwortentwurf — <Mandat-ID> — <Datum>

I.   Identitätsprüfung               [✅ / ⚠️ Nachweis verlangt: <was, warum>]
II.  Fristen                         Eingang: <Datum> | Fristende: <+1 Monat>
                                     Verlängerung: [nein / ja, mitgeteilt am <…>]
III. Umfang (Art. 15 Abs. 1)
     a) Verarbeitungszwecke          <…>
     b) Datenkategorien              <…>
     c) Empfänger (konkret)          <Name/Firma> | Drittland: <…>
     d) Speicherdauer                <…>
     e) Betroffenenrechte            (Standardpassus)
     f) Beschwerderecht              (Standardpassus, zuständige Behörde)
     g) Herkunft                     <…>
     h) Profiling / Scoring          <Logik, Tragweite; § 37a Abs. 4 BDSG?>
IV.  Datenkopie (Art. 15 Abs. 3)
     Anlage: <Liste, Format>
     Beschränkungen (Art. 15 Abs. 4 / § 34 BDSG):
       - <Schwärzung / Verweigerung mit Grund, dokumentiert>
V.   Missbrauchseinwand (Art. 12 Abs. 5)  [nicht erhoben / erhoben: <Indizien>]
VI.  Offene Punkte                   - <…>

Empfehlung: <…>
```

## Risiken / typische Fehler

- **Frist verpasst** oder Verlängerung nicht innerhalb des ersten Monats begründet → Beschwerde, Bußgeld nach Art. 83 Abs. 5 lit. b DSGVO, Schadensersatzklage nach [Art. 82 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679).
- **Identitätsprüfung** übersehen → Offenlegung an Unbefugte, selbst eine Datenpanne nach Art. 4 Nr. 12 DSGVO.
- **Nur Empfängerkategorien** genannt, obwohl die konkreten Empfänger bekannt sind (C-154/21). ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=12.01.2023&Aktenzeichen=C-154/21))
- **Über-Auskunft:** Daten Dritter oder Geschäftsgeheimnisse nicht geschwärzt → eigener Verstoß gegenüber Dritten.
- **Unter-Auskunft:** Kopie nur als Zusammenfassung → Folgeersuchen, Klage.
- **Missbrauchseinwand ohne Beweise** → die Weigerung ist selbst der Verstoß.
- **§ 34 BDSG falsch gelesen:** Die Norm verweigert die Auskunft nur in den genannten Fällen und verlangt Dokumentation und Begründung.

## Quellen

### Statute

- [Art. 12 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 15 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 82 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- [§ 29 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__29.html), [§ 33 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__33.html), [§ 34 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__34.html), [§ 37a BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__37a.html)
- [§ 26 BDSG](https://www.gesetze-im-internet.de/bdsg_2018/__26.html) (Beschäftigtendaten)

### Leitlinien

- EDPB, Guidelines 01/2022 on data subject rights – Right of access, Version 2.0 (2023), https://edpb.europa.eu/

### Rechtsprechung (verifiziert über dejure.org bzw. EuGH-Pressemitteilung, Stand 12/2026)

- EuGH, Urt. v. 19.03.2026 – C-526/24, *Brillen Rottler* (Missbrauch beim Erstantrag) ([curia](https://curia.europa.eu/juris/liste.jsf?num=C-526/24))
- EuGH, Urt. v. 27.02.2025 – C-203/22, *Dun & Bradstreet Austria* (Erklärung der Logik) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=27.02.2025&Aktenzeichen=C-203/22))
- EuGH, Urt. v. 26.10.2023 – C-307/22, *FT/DW* (erste Kopie unentgeltlich, Motiv unerheblich) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=26.10.2023&Aktenzeichen=C-307/22))
- EuGH, Urt. v. 22.06.2023 – C-579/21, *Pankki S* (Zugriffsprotokolle) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=22.06.2023&Aktenzeichen=C-579/21))
- EuGH, Urt. v. 04.05.2023 – C-487/21, *CRIF* (Begriff der Kopie) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=04.05.2023&Aktenzeichen=C-487/21))
- EuGH, Urt. v. 12.01.2023 – C-154/21, *Österreichische Post* (konkrete Empfänger) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=12.01.2023&Aktenzeichen=C-154/21))
- BAG, Urt. v. 27.04.2021 – 2 AZR 342/20 (Bestimmtheit des Klageantrags auf E-Mail-Kopien) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BAG&Datum=27.04.2021&Aktenzeichen=2%20AZR%20342/20))
