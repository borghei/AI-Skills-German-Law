---
name: testamentsvollstreckung
description: "Begleitet Testamentsvollstreckung für Vollstrecker und Erben: Annahme § 2202, Verwaltung und Verfügung § 2205, Nachlassverzeichnis § 2215, Teilung § 2204, Vergütung § 2221, Haftung § 2219, Entlassung § 2227 BGB. Use when ein Testamentsvollstrecker ernannt ist oder Erben gegen ihn vorgehen wollen."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /erbrecht:testamentsvollstreckung

## Zweck

Ein Testamentsvollstrecker verdrängt die Erben aus der Verwaltung und Verfügung über den Nachlass. Für ihn heißt das: Pflichten ab Amtsannahme, persönliche Haftung, Steuererklärungspflicht. Für die Erben heißt es: Kontrolle über Verzeichnis, Rechnungslegung und notfalls Entlassung. Der Skill prüft Ernennung und Aufgabenkreis, gibt dem Vollstrecker einen Fahrplan und den Erben die Hebel.

> **Rechtsstand: Dezember 2026.** §§ 2197–2228 BGB unverändert. Vergütung weiter ohne gesetzliche Tabelle; Orientierung an den Empfehlungen des Deutschen Notarvereins („Neue Rheinische Tabelle") `[unverifiziert – prüfen]` für die aktuelle Fassung. Erbschaftsteuererklärung ist vom Testamentsvollstrecker abzugeben (§ 31 Abs. 5 ErbStG).

## Zuerst klären

Am stärksten bestimmen die Anordnung im Testament, die Rolle des Mandanten und der Stand der Abwicklung das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Anordnung:** Abwicklungsvollstreckung (§ 2203/2204), Dauervollstreckung (§ 2209), Verwaltungsvollstreckung für einen Erbteil oder Vermächtnis, Beschränkungen (§ 2208), Vergütungsregelung.
- **Rolle des Mandanten:** ernannter Vollstrecker, Erbe, Vermächtnisnehmer, Pflichtteilsberechtigter, Nachlassgläubiger.
- **Stand:** Amt angenommen? Zeugnis erteilt? Verzeichnis übergeben? Teilungsplan vorgelegt?
- **Nachlass:** Immobilien, Unternehmen, Gesellschaftsanteile (Grenzen der Testamentsvollstreckung im Personengesellschaftsrecht), Auslandsvermögen.

Hilfreich, aber nicht entscheidend: Korrespondenz zwischen Vollstrecker und Erben, Kontoauszüge, Rechnungslegungen, Höhe des Nachlasses für Vergütung und Kosten.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Ernennung und Amtsbeginn

- Ernennung durch Testament ([§ 2197 BGB](https://www.gesetze-im-internet.de/bgb/__2197.html)), durch Dritten (§ 2198), Mitvollstrecker (§ 2199) oder auf Ersuchen durch das Nachlassgericht ([§ 2200 BGB](https://www.gesetze-im-internet.de/bgb/__2200.html)).
- Amt beginnt mit **Annahme** gegenüber dem Nachlassgericht, erst nach dem Erbfall, bedingungsfeindlich ([§ 2202 BGB](https://www.gesetze-im-internet.de/bgb/__2202.html)); auf Antrag Fristsetzung, nach Fristablauf gilt das Amt als abgelehnt.
- **Testamentsvollstreckerzeugnis** ([§ 2368 BGB](https://www.gesetze-im-internet.de/bgb/__2368.html)) als Legitimation gegenüber Grundbuchamt (§ 35 Abs. 2 GBO) und Banken; wird mit Amtsende kraftlos. Geschäftswert: **20 % des Nachlasswerts** ohne Abzug von Verbindlichkeiten ([§ 40 Abs. 5 GNotKG](https://www.gesetze-im-internet.de/gnotkg/__40.html)).
- Im Erbschein wird die Testamentsvollstreckung vermerkt (`/erbrecht:erbschein-nachlasszeugnis`).

### 2. Befugnisse

| Befugnis | Norm | Grenze |
|---|---|---|
| Besitz und Verwaltung | [§ 2205 BGB](https://www.gesetze-im-internet.de/bgb/__2205.html) | ordnungsmäßige Verwaltung, Anordnungen des Erblassers ([§ 2216 BGB](https://www.gesetze-im-internet.de/bgb/__2216.html)) |
| Verfügung über Nachlassgegenstände | § 2205 S. 2 BGB | **keine unentgeltlichen Verfügungen** außer Pflicht- und Anstandsschenkungen (§ 2205 S. 3) |
| Verbindlichkeiten eingehen | § 2206 BGB | soweit zur ordnungsmäßigen Verwaltung erforderlich; bei Dauervollstreckung im Zweifel unbeschränkt (§§ 2207, 2209 S. 2) |
| Prozessführung | §§ 2212, 2213 BGB | Pflichtteilsansprüche nur gegen den Erben (§ 2213 Abs. 1 S. 3) |
| Erben | [§ 2211 BGB](https://www.gesetze-im-internet.de/bgb/__2211.html) | können über verwaltete Gegenstände **nicht verfügen** |

### 3. Pflichten des Vollstreckers (Fahrplan)

1. Amt annehmen, Zeugnis beantragen.
2. Nachlass in Besitz nehmen, sichern, Konten umstellen.
3. **Nachlassverzeichnis** unverzüglich nach Annahme an die Erben, datiert und unterschrieben ([§ 2215 BGB](https://www.gesetze-im-internet.de/bgb/__2215.html)); auf Verlangen unter Zuziehung des Erben oder durch Notar.
4. Nachlassverbindlichkeiten, Vermächtnisse und Auflagen erfüllen (§ 2203).
5. **Erbschaftsteuererklärung** abgeben ([§ 31 Abs. 5 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__31.html)); Bescheid wird ihm bekanntgegeben, er hat für die Bezahlung zu sorgen (§ 32 Abs. 1 ErbStG).
6. **Auseinandersetzung** nach §§ 2042–2057a BGB bewirken, **Teilungsplan** aufstellen und die Erben vor Ausführung anhören ([§ 2204 BGB](https://www.gesetze-im-internet.de/bgb/__2204.html)).
7. Auskunft und **Rechenschaft**, bei längerer Verwaltung jährliche Rechnungslegung ([§ 2218 BGB](https://www.gesetze-im-internet.de/bgb/__2218.html)).
8. Herausgabe an die Erben nach Erledigung.

### 4. Dauervollstreckung ([§ 2209 BGB](https://www.gesetze-im-internet.de/bgb/__2209.html))

Verwaltung über die Abwicklung hinaus, z. B. für minderjährige, behinderte oder verschuldete Erben (Schutz vor Eigengläubigern, § 2214 BGB). Grundsätzlich **höchstens 30 Jahre** seit dem Erbfall, außer Bindung an Lebenszeit oder Ereignis in der Person des Erben oder Vollstreckers ([§ 2210 BGB](https://www.gesetze-im-internet.de/bgb/__2210.html)).

### 5. Vergütung ([§ 2221 BGB](https://www.gesetze-im-internet.de/bgb/__2221.html))

Angemessene Vergütung, sofern der Erblasser nichts anderes bestimmt hat. Praxis: Regelvergütung als Prozentsatz des Bruttonachlasses nach Staffel mit Zuschlägen für komplexe Abwicklung, Dauervollstreckung jährlich nach Wert oder Ertrag; Tabellen sind nur Orientierung. Entnahme aus dem Nachlass bei Fälligkeit; Streit vor dem Prozessgericht. Vergütung ist beim Vollstrecker einkommensteuer- und ggf. umsatzsteuerpflichtig.

### 6. Haftung und Kontrolle

- **Haftung** gegenüber Erben und Vermächtnisnehmern für schuldhafte Pflichtverletzung ([§ 2219 BGB](https://www.gesetze-im-internet.de/bgb/__2219.html)); typisch: verspätete Verwertung, riskante Anlage, unterlassene Steuererklärung, unentgeltliche Verfügungen.
- **Entlassung** durch das Nachlassgericht auf Antrag eines Beteiligten bei **wichtigem Grund**, insbesondere grober Pflichtverletzung oder Unfähigkeit zur ordnungsmäßigen Geschäftsführung ([§ 2227 BGB](https://www.gesetze-im-internet.de/bgb/__2227.html)); auch begründetes Misstrauen der Erben kann genügen, wenn es auf Tatsachen beruht `[unverifiziert – prüfen]`.
- **Kündigung** durch den Vollstrecker jederzeit gegenüber dem Nachlassgericht, nicht zur Unzeit ([§ 2226 BGB](https://www.gesetze-im-internet.de/bgb/__2226.html)).
- Erben können Verzeichnis, Auskunft und Rechnungslegung einklagen; bei Gefahr Antrag auf Außerkraftsetzung von Erblasseranordnungen (§ 2216 Abs. 2 S. 2 BGB).

### 7. Erben aus Sicht der Testamentsgestaltung

Pflichtteilsberechtigter Erbe mit Testamentsvollstreckung belastet: Ausschlagung und Pflichtteil nach § 2306 BGB (`/erbrecht:erbausschlagung`). Gestaltungsfragen: `/erbrecht:testamentsgestaltung-berliner-testament`.

## Ausgabeformat

```
TESTAMENTSVOLLSTRECKUNG — <Erblasser> — <Datum>
Rechtsstand: Dezember 2026

I.    Anordnung                     [Abwicklung / Dauer § 2209 / Verwaltung Erbteil] · Beschränkungen § 2208: <…>
II.   Amt                           Annahme am <…> · Zeugnis § 2368: [beantragt / erteilt] · Wert § 40 Abs. 5 GNotKG: <…>
III.  Befugnisse / Grenzen          <…>
IV.   Pflichtenstatus
      Nachlassverzeichnis § 2215:   [übergeben am … / offen]
      Steuererklärung § 31 Abs. 5:  [abgegeben / Frist …]
      Teilungsplan § 2204:          [vorgelegt / Anhörung …]
      Rechnungslegung § 2218:       <…>
V.    Vergütung § 2221              Grundlage: <…> · Betrag: <…>
VI.   Konflikte                     Haftung § 2219 / Entlassung § 2227 / Klage auf Auskunft
VII.  Nächste Schritte              <…>
```

## Risiken / typische Fehler

- **Unentgeltliche Verfügung** (Schenkung, Verkauf unter Wert): unwirksam, Haftung (§ 2205 S. 3 BGB).
- **Nachlassverzeichnis nicht unverzüglich** erstellt: Pflichtverletzung, Entlassungsgrund.
- **Steuererklärung nicht abgegeben**: persönliche Haftung des Vollstreckers für die Steuer `[unverifiziert – prüfen]` (§ 69 AO).
- **Teilung ohne Anhörung der Erben** zum Teilungsplan (§ 2204 Abs. 2 BGB).
- **Erbe verfügt trotz Testamentsvollstreckung**: unwirksam (§ 2211 BGB).
- **Pflichtteilsklage gegen den Vollstrecker** gerichtet: Ansprüche nur gegen den Erben (§ 2213 Abs. 1 S. 3 BGB).
- **Dauervollstreckung über 30 Jahre** ohne zulässige Anknüpfung (§ 2210 BGB).
- **Vergütung überhöht entnommen**: Rückforderung, Entlassungsgrund.

## Quellen

### Statute

- [§ 2197 BGB](https://www.gesetze-im-internet.de/bgb/__2197.html), [§ 2200 BGB](https://www.gesetze-im-internet.de/bgb/__2200.html), [§ 2202 BGB](https://www.gesetze-im-internet.de/bgb/__2202.html), [§ 2203 BGB](https://www.gesetze-im-internet.de/bgb/__2203.html), [§ 2204 BGB](https://www.gesetze-im-internet.de/bgb/__2204.html), [§ 2205 BGB](https://www.gesetze-im-internet.de/bgb/__2205.html), [§ 2206 BGB](https://www.gesetze-im-internet.de/bgb/__2206.html)
- [§ 2209 BGB](https://www.gesetze-im-internet.de/bgb/__2209.html), [§ 2210 BGB](https://www.gesetze-im-internet.de/bgb/__2210.html), [§ 2211 BGB](https://www.gesetze-im-internet.de/bgb/__2211.html), [§ 2213 BGB](https://www.gesetze-im-internet.de/bgb/__2213.html), [§ 2215 BGB](https://www.gesetze-im-internet.de/bgb/__2215.html), [§ 2216 BGB](https://www.gesetze-im-internet.de/bgb/__2216.html), [§ 2218 BGB](https://www.gesetze-im-internet.de/bgb/__2218.html), [§ 2219 BGB](https://www.gesetze-im-internet.de/bgb/__2219.html)
- [§ 2221 BGB](https://www.gesetze-im-internet.de/bgb/__2221.html), [§ 2226 BGB](https://www.gesetze-im-internet.de/bgb/__2226.html), [§ 2227 BGB](https://www.gesetze-im-internet.de/bgb/__2227.html), [§ 2368 BGB](https://www.gesetze-im-internet.de/bgb/__2368.html)
- [§ 35 GBO](https://www.gesetze-im-internet.de/gbo/__35.html), [§ 40 GNotKG](https://www.gesetze-im-internet.de/gnotkg/__40.html)
- [§ 31 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__31.html), [§ 32 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__32.html)

### Kommentare

- Zimmermann, in: MüKoBGB, §§ 2197 ff. `[unverifiziert – prüfen]`
- Bengel / Reimann, Handbuch der Testamentsvollstreckung
