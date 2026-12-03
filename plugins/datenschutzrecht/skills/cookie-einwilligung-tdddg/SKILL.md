---
name: cookie-einwilligung-tdddg
description: "Prüft Cookies, Tracking-Pixel und SDKs nach § 25 TDDDG und der DSGVO: Einwilligungspflicht, Ausnahme „unbedingt erforderlich“, Gestaltung des Banners, Folgeverarbeitung, Drittland. Use when eine Website oder App Tracking, Analyse, Marketing-Tags oder ein Consent-Banner einführt oder abgemahnt wird."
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

# /datenschutzrecht:cookie-einwilligung-tdddg

## Zweck

Bei Cookies laufen zwei Prüfungen nebeneinander, die oft vermischt werden: der **Zugriff auf das Endgerät** (§ 25 TDDDG, Umsetzung von Art. 5 Abs. 3 ePrivacy-RL) und die **anschließende Verarbeitung** personenbezogener Daten (DSGVO). Der Skill trennt beide, prüft jedes Tool einzeln und bewertet das Banner an den Maßstäben der Aufsichtsbehörden und Gerichte.

> **Rechtsstand: Dezember 2026.** Das frühere TTDSG heißt seit 14.05.2024 **TDDDG**; § 25 ist inhaltlich unverändert ([§ 25 TDDDG](https://www.gesetze-im-internet.de/ttdsg/__25.html), auf gesetze-im-internet.de weiter unter dem Pfad `ttdsg`). Die Einwilligungsverwaltungsverordnung (EinwV) zu anerkannten Diensten nach § 26 TDDDG ist in Kraft; ihre Nutzung ist freiwillig. Der Digital-Omnibus-Vorschlag (Verlagerung der Cookie-Regeln in die DSGVO, maschinenlesbare Signale) ist **nicht beschlossen**; der Rat hat am 21.10.2026 sein Mandat festgelegt und die Regeln zu Consent-Signalen weitgehend gestrichen.

## Zuerst klären

Am stärksten bestimmt die Liste der tatsächlich gesetzten Cookies, Pixel und SDKs das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Tool-Inventar mit Zweck und Anbieter (Scan-Ergebnis, Tag-Manager-Container):** jedes Tool wird einzeln eingeordnet.
- **Verhalten vor der Einwilligung (was wird beim ersten Seitenaufruf geladen):** entscheidet über den häufigsten Verstoß.
- **Banner-Gestaltung (Ablehnen auf erster Ebene, Farben, Vorauswahl, Widerruf):** trägt die Wirksamkeit der Einwilligung.

Hilfreich, aber nicht entscheidend: Datenschutzerklärung, AV- oder Joint-Controller-Verträge mit Tool-Anbietern, Abmahnschreiben.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Stufe 1: Endgerätezugriff (§ 25 TDDDG)

Jedes Speichern von Informationen auf dem Endgerät oder Auslesen von dort braucht eine **Einwilligung** (§ 25 Abs. 1), unabhängig davon, ob die Information personenbezogen ist. Erfasst sind Cookies, Local Storage, Fingerprinting über ausgelesene Gerätemerkmale, Tracking-Pixel, SDKs in Apps.

Ausnahmen (§ 25 Abs. 2):

- **Nr. 1:** alleiniger Zweck ist die Übertragung einer Nachricht über ein öffentliches Telekommunikationsnetz.
- **Nr. 2:** **unbedingt erforderlich**, damit der Anbieter einen vom Nutzer **ausdrücklich gewünschten** digitalen Dienst bereitstellen kann – z. B. Warenkorb, Login-Session, Speicherung der Consent-Entscheidung, Lastverteilung, Sicherheits-Cookies.

Nicht unbedingt erforderlich: Reichweitenmessung, A/B-Tests, Marketing, Retargeting, Social Plugins; bei Analyse ohne Einwilligung kommt allenfalls eine eng konfigurierte, cookielose Messung ohne Endgerätezugriff in Betracht `[unverifiziert – Einzelfall prüfen]`.

### 2. Anforderungen an die Einwilligung

Die Einwilligung richtet sich nach der DSGVO (§ 25 Abs. 1 S. 2 TDDDG; Art. 4 Nr. 11, Art. 7 DSGVO):

- **Aktive Handlung:** vorangekreuzte Kästchen genügen nicht (EuGH, Urt. v. 01.10.2019 – C-673/17, *Planet49*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=01.10.2019&Aktenzeichen=C-673/17); BGH, Urt. v. 28.05.2020 – I ZR 7/16, *Cookie-Einwilligung II*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=28.05.2020&Aktenzeichen=I%20ZR%207/16)).
- **Informiert:** Zwecke, Anbieter, Funktionsdauer, Drittlandbezug vor der Entscheidung.
- **Freiwillig und gleichwertig:** „Ablehnen“ auf derselben Ebene und gleich gut erreichbar wie „Akzeptieren“ – so die Aufsichtsbehörden (DSK, Orientierungshilfe für Anbieter digitaler Dienste) und die überwiegende Instanzrechtsprechung `[unverifiziert – aktuelle Fassung und Urteile prüfen]`.
- **Granular** nach Zwecken; **Widerruf** so einfach wie Erteilung (Art. 7 Abs. 3 DSGVO), etwa über ein dauerhaft erreichbares Symbol.
- **Nachweis:** Consent-Log (Zeitpunkt, Version, Auswahl).
- **Pay or Consent:** Abo-Modell als Alternative zur Einwilligung nur bei gleichwertiger, angemessen bepreister Alternative; EDPB-Stellungnahme 08/2024 betrifft große Plattformen `[unverifiziert – prüfen]`.

### 3. Stufe 2: Verarbeitung personenbezogener Daten (DSGVO)

- Rechtsgrundlage für Tracking und Profilbildung ist in der Praxis die Einwilligung (Art. 6 Abs. 1 lit. a); berechtigtes Interesse trägt die Folgeverarbeitung nicht, wenn schon der Zugriff eine Einwilligung braucht.
- **Personenbezug** auch bei Kennungen: Ein TC-String des Transparency & Consent Framework kann ein personenbezogenes Datum sein, IAB Europe kann gemeinsam Verantwortlicher sein (EuGH, Urt. v. 07.03.2024 – C-604/22, *IAB Europe*, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=07.03.2024&Aktenzeichen=C-604/22)).
- **Rollen:** Bei Social Plugins und Pixeln häufig gemeinsame Verantwortlichkeit für Erhebung und Übermittlung (Art. 26 DSGVO) → Vereinbarung nötig.
- **Drittland:** US-Tools über DPF-Zertifizierung oder SCC (siehe `/datenschutzrecht:drittlandtransfer`).

### 4. Tool-Matrix

Für jedes Tool: Anbieter | Zweck | § 25 Abs. 2 Ausnahme? | lädt vor Einwilligung? | DSGVO-Grundlage | Rolle | Drittland | Speicherdauer. Ergebnis je Tool: zulässig ohne Einwilligung / nur mit Einwilligung / entfernen.

### 5. Durchsetzung

- **Bußgeld** bei Verstoß gegen § 25 Abs. 1 S. 1 TDDDG bis 300.000 EUR ([§ 28 TDDDG](https://www.gesetze-im-internet.de/ttdsg/__28.html)). Für Websites und Apps privater Anbieter sind die Landesdatenschutzbehörden zuständig; die BfDI nur für Telekommunikationsanbieter und Bundesbehörden (§ 28 Abs. 3 Nr. 2 TDDDG).
- Für die DSGVO-Ebene Bußgelder nach Art. 83 DSGVO.
- Zivilrechtlich: Abmahnungen durch Verbände (UKlaG) und Mitbewerber, Schadensersatz nach Art. 82 DSGVO bei Kontrollverlust (siehe `/datenschutzrecht:schadensersatz-art-82`).

## Ausgabeformat

```
COOKIE-/TRACKING-PRÜFUNG — <Website/App> — <Datum>

I.    Tool-Matrix
      Tool | Zweck | § 25 Abs. 2 TDDDG? | vor Consent geladen? | DSGVO-Grundlage | Rolle | Drittland | Ergebnis
II.   Banner-Bewertung
      Ablehnen auf erster Ebene      [✅ / ❌]
      Gleichwertige Gestaltung       [✅ / ❌ <Befund>]
      Granularität / Widerruf        [✅ / ❌]
      Consent-Log                    [✅ / ❌]
III.  Vorab-Laden ohne Einwilligung  [keins / <Liste>]
IV.   Gemeinsame Verantwortlichkeit  [Vereinbarung nach Art. 26: ✅ / fehlt für <…>]
V.    Drittlandbezug                 <Tool → Instrument>
VI.   Datenschutzerklärung           Anpassungen: <…>
VII.  Risiko                         [🟢 / 🟡 / 🔴]  Bußgeld § 28 TDDDG / Art. 83 DSGVO, Abmahnung

Maßnahmenplan (priorisiert): <…>
```

## Risiken / typische Fehler

- **Tracking vor Einwilligung:** Tag-Manager lädt Pixel beim ersten Aufruf → Verstoß gegen § 25 Abs. 1, häufigster Befund bei Prüfungen.
- **Ablehnen versteckt** auf zweiter Ebene oder als Textlink → Einwilligung unwirksam.
- **„Unbedingt erforderlich“ zu weit** ausgelegt (Analyse, A/B-Tests als technisch notwendig deklariert).
- **Nur § 25 TDDDG geprüft**, Folgeverarbeitung und Drittland vergessen.
- **Kein Consent-Log** → Nachweis nach Art. 7 Abs. 1 DSGVO scheitert.
- **TTDSG statt TDDDG** zitiert in Datenschutzerklärung (seit 14.05.2024 umbenannt).
- **Omnibus-Vorschlag als geltendes Recht** behandelt.
- **Bußgeld** und Abmahnungen werden unterschätzt, weil Cookie-Verstöße massenhaft sichtbar und automatisiert prüfbar sind.

## Quellen

### Statute

- [§ 25 TDDDG](https://www.gesetze-im-internet.de/ttdsg/__25.html), [§ 26 TDDDG](https://www.gesetze-im-internet.de/ttdsg/__26.html), [§ 28 TDDDG](https://www.gesetze-im-internet.de/ttdsg/__28.html)
- Einwilligungsverwaltungsverordnung (EinwV), [gesetze-im-internet.de](https://www.gesetze-im-internet.de/einwv/)
- [Art. 4 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) (Nr. 11), [Art. 6 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 7 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679), [Art. 26 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)
- Richtlinie 2002/58/EG (ePrivacy-RL), Art. 5 Abs. 3

### Leitlinien

- DSK, Orientierungshilfe für Anbieter:innen von digitalen Diensten (aktuelle Fassung prüfen), https://www.datenschutzkonferenz-online.de/
- EDPB, Guidelines 2/2023 on Technical Scope of Art. 5(3) of ePrivacy Directive

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- EuGH, Urt. v. 07.03.2024 – C-604/22, *IAB Europe* ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=07.03.2024&Aktenzeichen=C-604/22))
- BGH, Urt. v. 28.05.2020 – I ZR 7/16, *Cookie-Einwilligung II* ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=28.05.2020&Aktenzeichen=I%20ZR%207/16))
- EuGH, Urt. v. 01.10.2019 – C-673/17, *Planet49* ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=EuGH&Datum=01.10.2019&Aktenzeichen=C-673/17))
