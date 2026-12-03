---
name: wiederaufnahme
description: "Prüft die Wiederaufnahme eines rechtskräftigen Strafverfahrens: neue Tatsachen oder Beweismittel zugunsten (§ 359 StPO), zuungunsten (§ 362 StPO), Aditions- und Probationsverfahren (§§ 368, 370 StPO). Use when nach einer rechtskräftigen Verurteilung neue Beweise oder Zeugen auftauchen."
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

# /strafrecht:wiederaufnahme

## Zweck

Die Wiederaufnahme durchbricht die **Rechtskraft** — den stärksten Bestandsschutz, den ein Strafurteil hat. Sie ist deshalb an enge, abschließend aufgezählte Gründe gebunden. Dieser Skill prüft, ob ein **novum** (neue Tatsache oder neues Beweismittel) oder ein anderer Wiederaufnahmegrund vorliegt, ob der Antrag zulässig ist (Aditionsverfahren) und ob er in der Begründetheitsprüfung Bestand hat.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob der Umstand wirklich neu ist und geeignet, zu einem Freispruch oder einer milderen Strafe zu führen. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Behaupteter Wiederaufnahmegrund:** die Gründe der §§ 359, 362 StPO sind abschließend; eine bloße Neubewertung bekannter Beweise reicht nicht.
- **Kenntnis im früheren Verfahren:** was dem Gericht schon bekannt war, ist kein novum.
- **Richtung (zugunsten oder zuungunsten):** zuungunsten ist die Wiederaufnahme nur in engen Ausnahmefällen zulässig (ne bis in idem).

Hilfreich, aber nicht entscheidend: rechtskräftiges Urteil (Gericht, Datum, Tenor), Darlegung der Eignung des nova.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Wiederaufnahme zugunsten ([§ 359 StPO](https://www.gesetze-im-internet.de/stpo/__359.html))

Zugunsten des Verurteilten zulässig u. a., wenn

- eine in der Hauptverhandlung als echt vorgebrachte Urkunde **unecht oder verfälscht** war (§ 359 Nr. 1),
- ein Zeuge oder Sachverständiger eine **vorsätzliche oder fahrlässige Falschaussage / Eidesverletzung** begangen hat (§ 359 Nr. 2),
- ein mitwirkender Richter eine **Amtspflichtverletzung** begangen hat (§ 359 Nr. 3),
- **neue Tatsachen oder Beweismittel** beigebracht werden, die allein oder in Verbindung mit früheren Beweisen geeignet sind, einen **Freispruch** oder eine **geringere Bestrafung** herbeizuführen (§ 359 Nr. 5 — das praktisch wichtigste **novum**).

### 2. Was ist ein novum?

Eine Tatsache oder ein Beweismittel ist **neu**, wenn es dem erkennenden Gericht im früheren Verfahren **nicht bekannt** war und nicht benutzt wurde — unabhängig davon, ob es objektiv schon existierte. Kein novum ist die bloße **neue Würdigung** bereits bekannter Tatsachen. Erforderlich ist zusätzlich die **Eignung**, das Ergebnis zu ändern.

### 3. Wiederaufnahme zuungunsten ([§ 362 StPO](https://www.gesetze-im-internet.de/stpo/__362.html))

Zuungunsten des Angeklagten nur in eng begrenzten Fällen: gefälschte Urkunde zu seinen Gunsten, Falschaussage zu seinen Gunsten, Richteramtspflichtverletzung sowie ein **glaubhaftes gerichtliches oder außergerichtliches Geständnis** des Freigesprochenen. Die Schwelle ist bewusst hoch — Schutz vor doppelter Strafverfolgung (Art. 103 Abs. 3 GG).

### 4. Zulässigkeit — Aditionsverfahren ([§ 368 StPO](https://www.gesetze-im-internet.de/stpo/__368.html))

Der Antrag ist als **unzulässig zu verwerfen**, wenn er nicht in der vorgeschriebenen **Form** angebracht ist, **kein gesetzlicher Wiederaufnahmegrund** geltend gemacht oder **kein geeignetes Beweismittel** angegeben wird. Erst nach Passieren dieser Stufe (Aditionsverfahren) tritt das Gericht in die inhaltliche Prüfung ein.

### 5. Begründetheit — Probationsverfahren ([§ 370 StPO](https://www.gesetze-im-internet.de/stpo/__370.html))

Der Antrag wird **als unbegründet verworfen**, wenn die aufgestellten Behauptungen **keine genügende Bestätigung** finden oder — in den Fällen des § 359 Nr. 1, 2 bzw. § 362 Nr. 1, 2 — die Annahme ausgeschlossen ist, dass die Handlung die Entscheidung beeinflusst hat. Andernfalls ordnet das Gericht die **Wiederaufnahme und Erneuerung der Hauptverhandlung** an (§ 370 Abs. 2 StPO).

### 6. Strategische Bewertung

- novum sauber von bloßer Neubewertung trennen — der häufigste Verwerfungsgrund.
- Eignung konkret darlegen: Warum hätte das Gericht bei Kenntnis anders entschieden?
- geeignete Beweismittel präzise benennen (Gutachten, Zeugen, Urkunden); pauschaler Vortrag scheitert schon im Aditionsverfahren.

## Quellen

### Statute

- [§ 359 StPO](https://www.gesetze-im-internet.de/stpo/__359.html), [§ 362 StPO](https://www.gesetze-im-internet.de/stpo/__362.html), [§ 368 StPO](https://www.gesetze-im-internet.de/stpo/__368.html), [§ 370 StPO](https://www.gesetze-im-internet.de/stpo/__370.html)
- § 364 StPO (Antrag), Art. 103 Abs. 3 GG (ne bis in idem)

### Kommentare

- Meyer-Goßner / Schmitt, StPO, 67. Aufl. 2024, § 359, § 370 Rn. 1 ff.
- Tiemann, in: KK-StPO, 9. Aufl. 2023, § 359 Rn. 1 ff.
- Beulke, Strafprozessrecht, 15. Aufl. 2023, Rn. 587 ff.

### Rechtsprechung

- BVerfG zur Reichweite der Wiederaufnahme zuungunsten § 362 StPO — Aktenzeichen `[unverifiziert – prüfen]`
- BGH zum Neuheitsbegriff (novum) bei § 359 Nr. 5 StPO — Aktenzeichen `[unverifiziert – prüfen]`

## Ausgabeformat

```
WIEDERAUFNAHME — <Mandant-ID> — <Datum>
VERTRAULICH — STRAFVERTEIDIGUNG

I.    Rechtskräftiges Urteil     <Gericht / Datum / Tenor>
II.   Richtung                   [zugunsten § 359 / zuungunsten § 362 StPO]
III.  Wiederaufnahmegrund
      Typ:                        <novum § 359 Nr. 5 / Falschaussage / …>
      novum (neu + nicht benutzt)? [✅ / ⚠️ nur Neubewertung]
      Eignung (Freispruch/mildere Strafe)? [✅ / ⚠️]
IV.   Zulässigkeit (Adition § 368)
      Form / Grund / Beweismittel: [✅ / ⚠️ unzulässig]
V.    Begründetheit (Probation § 370)
      genügende Bestätigung?       [✅ / ⚠️]

Erfolgsaussicht: <…>
Nächster Schritt: <…>
```

## Risiken / typische Fehler

- **Neubewertung statt novum** — eine bloß andere Würdigung bekannter Tatsachen ist **kein** neues Beweismittel; Antrag scheitert.
- **Eignung nicht dargelegt** — das novum muss geeignet sein, einen Freispruch oder eine geringere Strafe herbeizuführen.
- **Aditionsverfahren** unterschätzt — fehlende Form oder fehlendes Beweismittel (§ 368 StPO) führt zur Verwerfung als unzulässig, bevor die Begründetheit geprüft wird.
- **Wiederaufnahme zuungunsten** überschätzt — § 362 StPO ist eng; Art. 103 Abs. 3 GG (ne bis in idem) setzt enge Grenzen.
- **Rechtskraft** als überwindbar dargestellt, ohne dass ein abschließend aufgezählter Grund vorliegt.
