---
name: patentverletzung-pruefung
description: "Prüft eine Patentverletzung: Schutzbereich und Merkmalsanalyse (§§ 9, 14 PatG), wortsinngemäß oder äquivalent, Ansprüche, Auskunft und Besichtigung (§§ 139, 140b, 140c PatG). Use when ein Wettbewerberprodukt ein Patent verletzen könnte oder man selbst wegen Patentverletzung angegriffen wird."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /gewerblicher-rechtsschutz:patentverletzung-pruefung

## Zweck

Die Patentverletzungsprüfung vergleicht die Merkmale des Patentanspruchs mit der angegriffenen Ausführungsform. Maßgeblich ist der **Schutzbereich** nach den Patentansprüchen, ausgelegt im Licht von Beschreibung und Zeichnungen. Erfasst werden die **wortsinngemäße** und die **äquivalente** Verletzung.

## Zuerst klären

Am stärksten bestimmt das Ergebnis der Vergleich der Anspruchsmerkmale mit der angegriffenen Ausführungsform. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Patentschrift mit Anspruchssatz:** der Schutzbereich ergibt sich aus den Ansprüchen; ohne sie ist keine Merkmalsanalyse möglich.
- **Angegriffene Ausführungsform mit Belegen:** nur was belegt ist, trägt die Verletzung; fehlen Belege, wird der Besichtigungsanspruch nach § 140c PatG zur ersten Stufe.
- **Rechtsstand des Patents:** ein laufender Einspruch oder eine Nichtigkeitsklage kann zur Aussetzung führen und verschiebt die Strategie.

Hilfreich, aber nicht entscheidend: Benutzungshandlungen (Herstellen, Anbieten, Inverkehrbringen, Einführen, Gebrauchen), Verschulden oder Kenntnis des Verletzers, Verletzungszeitraum.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Wirkung des Patents § 9 PatG

- Allein der Patentinhaber darf die Erfindung benutzen. Verboten sind insbesondere **Herstellen, Anbieten, Inverkehrbringen, Gebrauchen, Einführen, Besitzen** des Erzeugnisses sowie das Anwenden des geschützten Verfahrens.
- Mittelbare Patentverletzung (§ 10 PatG) bei Lieferung wesentlicher Mittel.

### 2. Schutzbereich und Auslegung § 14 PatG

- Der Schutzbereich wird durch die **Patentansprüche** bestimmt; Beschreibung und Zeichnungen sind zur Auslegung heranzuziehen.
- Maßstab ist der Fachmann; Auslegung weder am reinen Wortlaut haftend noch über die Ansprüche hinausgehend.

### 3. Merkmalsanalyse und wortsinngemäße Verletzung

- Anspruch in einzelne Merkmale zerlegen.
- **Wortsinngemäße Verletzung**: Die Ausführungsform verwirklicht jedes Merkmal nach dem Wortsinn (Verständnis des Fachmanns).

### 4. Äquivalente Verletzung

- Ersetzt die Ausführungsform ein Merkmal durch ein abgewandeltes Mittel, liegt **äquivalente Verletzung** vor, wenn die drei Schneidmesser-Fragen bejaht werden: gleichwirkend, auffindbar, gleichwertig (am Sinngehalt des Anspruchs orientiert).
- **Formstein-Einwand**: Keine Äquivalenz, soweit die abgewandelte Ausführung zum freien Stand der Technik gehört.

### 5. Ansprüche § 139 PatG

- **Unterlassungsanspruch** bei Wiederholungs-/Erstbegehungsgefahr (§ 139 Abs. 1).
- **Schadensersatzanspruch** bei Vorsatz/Fahrlässigkeit (§ 139 Abs. 2) — drei Berechnungsmethoden: konkreter Schaden, Verletzergewinn, Lizenzanalogie.
- Vernichtung und Rückruf (§ 140a PatG).

### 6. Auskunft und Besichtigung

- **Auskunftsanspruch** über Herkunft und Vertriebsweg (§ 140b PatG).
- **Besichtigungsanspruch** zur Sicherung des Verletzungsnachweises (§ 140c PatG), oft im Wege der einstweiligen Verfügung.

### 7. Verteidigung und Verjährung

- Bestandsangriff durch **Nichtigkeitsklage** (§ 81 PatG) oder Einspruch; ggf. Aussetzung des Verletzungsverfahrens.
- **Verjährung** der Ansprüche nach § 141 PatG i.V.m. §§ 195, 199 BGB.

## Risiken / typische Fehler

- **Äquivalenz** ohne wortsinngemäße Vorprüfung behauptet — die Merkmalsanalyse muss zuerst den Wortsinn ausschließen.
- **Formstein-Einwand** übersehen — keine Äquivalenzverletzung im freien Stand der Technik.
- **Verjährung** nicht geprüft — § 141 PatG i.V.m. §§ 195, 199 BGB.
- **Nichtigkeitsklage** des Gegners nicht eingeplant — Aussetzungsrisiko und unberechtigte Verwarnung bei rechtsbeständigem Angriff.
- Schutzbereich allein am Wortlaut ohne Auslegung nach § 14 PatG bestimmt.

## Ausgabeformat

```
PATENTVERLETZUNG — PRÜFPROTOKOLL — <Mandant> — <Datum>

I.    Patent / Anspruch            <Az., Anspruch Nr., Rechtsstand>
II.   Merkmalsanalyse              M1 / M2 / M3 … : verwirklicht? [✓/✗]
III.  Schutzbereich § 14           Auslegung: <…>
IV.   Wortsinngemäße Verletzung    [ja / nein]  Begründung: <…>
V.    Äquivalente Verletzung       Schneidmesser-Fragen: <…>  Formstein: [greift/nein]
VI.   Benutzungshandlung § 9       [Herstellen/Anbieten/Inverkehrbringen/Einführen]
VII.  Ansprüche § 139              Unterlassung [✓]; SE-Methode: <Lizenzanalogie/…>
VIII. Auskunft § 140b / Besichtigung § 140c   [ja/nein]
IX.   Verteidigung / Verjährung    Nichtigkeitsklage: <…>; Verjährung: <…>

Hinweis: Erteilungs- und Rechtsstand des Patents tagesaktuell prüfen.
```

## Quellen

### Statute

- [§ 9 PatG](https://www.gesetze-im-internet.de/patg/__9.html) (Wirkung des Patents)
- [§ 14 PatG](https://www.gesetze-im-internet.de/patg/__14.html) (Schutzbereich / Auslegung)
- [§ 139 PatG](https://www.gesetze-im-internet.de/patg/__139.html) (Unterlassung und Schadensersatz)
- [§ 140b PatG](https://www.gesetze-im-internet.de/patg/__140b.html) (Auskunftsanspruch)
- [§ 140c PatG](https://www.gesetze-im-internet.de/patg/__140c.html) (Besichtigungsanspruch)
- [§§ 10, 140a, 141 PatG](https://www.gesetze-im-internet.de/patg/) (mittelbare Verletzung, Vernichtung, Verjährung)

### Kommentare

- Benkard, Patentgesetz, 12. Aufl. 2023
- Schulte, Patentgesetz, 11. Aufl. 2022
- BeckOK PatR (Online)

### Rechtsprechung

- BGH, Urt. v. 12.03.2002 – X ZR 168/00, GRUR 2002, 515 (Schneidmesser I) `[unverifiziert – prüfen]`
- BGH, Urt. v. 29.04.1986 – X ZR 28/85, GRUR 1986, 803 (Formstein) `[unverifiziert – prüfen]`
