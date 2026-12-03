---
name: akteneinsicht-verteidiger
description: "Prüft und erzwingt Akteneinsicht im Strafverfahren: Umfang und Versagung wegen Gefährdung des Untersuchungszwecks (§ 147 StPO), unverteidigter Beschuldigter, Form nach § 32f StPO, Rechtsschutz. Use when die Staatsanwaltschaft Akteneinsicht verweigert, verzögert oder nur teilweise gewährt."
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

# /strafrecht:akteneinsicht-verteidiger

## Zweck

Effektive Verteidigung setzt Aktenkenntnis voraus (Grundsatz des fairen Verfahrens, Art. 6 EMRK; rechtliches Gehör). Dieser Skill prüft das **Akteneinsichtsrecht des Verteidigers** nach [§ 147 StPO](https://www.gesetze-im-internet.de/stpo/__147.html): **Umfang**, die **Versagungsgründe** im laufenden Ermittlungsverfahren, den **Zeitpunkt** und die Sonderlage des unverteidigten Beschuldigten.

## Zuerst klären

Am stärksten bestimmt das Ergebnis der Verfahrensstand, weil die Staatsanwaltschaft nur bis zum Abschluss der Ermittlungen versagen darf. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Verfahrensstand (Ermittlungsverfahren, Abschlussvermerk, Anklage):** nach dem Abschlussvermerk entfällt die Versagung nach § 147 Abs. 2 StPO.
- **Untersuchungshaft:** bei Haft müssen die für die Haftfrage wesentlichen Aktenteile trotz Gefährdung des Untersuchungszwecks zugänglich sein.
- **Verteidigt oder unverteidigt:** der unverteidigte Beschuldigte hat nur das eingeschränkte Recht nach § 147 Abs. 4 StPO.

Hilfreich, aber nicht entscheidend: Datum des Antrags und Reaktion der StA, Begründung einer Versagung, besonders sensible Aktenteile.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Umfang des Akteneinsichtsrechts ([§ 147 Abs. 1 StPO](https://www.gesetze-im-internet.de/stpo/__147.html))

Der Verteidiger ist befugt, **die Akten einzusehen**, die dem Gericht vorliegen oder ihm im Falle der Anklageerhebung vorzulegen wären, sowie amtlich verwahrte Beweisstücke zu besichtigen. **Umfang**: vollständige Verfahrensakte einschließlich Spurenakten, soweit verfahrensrelevant.

### 2. Versagungsgründe im Ermittlungsverfahren ([§ 147 Abs. 2 StPO](https://www.gesetze-im-internet.de/stpo/__147.html))

- Solange der **Abschluss der Ermittlungen** noch nicht in den Akten vermerkt ist, kann die Einsicht **versagt** werden, soweit sie den **Untersuchungszweck** gefährden kann.
- **Sonderregel Untersuchungshaft**: Sind dem Beschuldigten in Haft relevante Informationen für die Beurteilung der Rechtmäßigkeit der Haft erforderlich, sind diese zugänglich zu machen (Waffengleichheit im Haftrecht).

### 3. Akteneinsicht des unverteidigten Beschuldigten ([§ 147 Abs. 4 StPO](https://www.gesetze-im-internet.de/stpo/__147.html))

- Der **Beschuldigte ohne Verteidiger** kann grundsätzlich selbst Akteneinsicht nehmen bzw. Auskünfte und Kopien erhalten, soweit der Untersuchungszweck nicht gefährdet wird und überwiegende schutzwürdige Interessen Dritter nicht entgegenstehen.
- Das Recht, sich eines Verteidigers zu bedienen, folgt aus [§ 137 StPO](https://www.gesetze-im-internet.de/stpo/__137.html).

### 4. Zeitpunkt

- **Zeitpunkt**: kein generelles Recht auf Einsicht „jederzeit"; nach Abschlussvermerk besteht der volle Anspruch.
- Frühzeitiger Antrag sichert die Verteidigung; verweigerte Einsicht ist zu dokumentieren.

### 5. Form der Gewährung ([§ 32f StPO](https://www.gesetze-im-internet.de/stpo/__32f.html))

- Bei elektronischer Akte: Bereitstellung zum Abruf oder Übermittlung; bei Papierakte: Einsicht in den Diensträumen oder Aktenversand.
- Beschränkungen des Weitergabe-/Verwendungszwecks beachten (Datenschutz, Persönlichkeitsrechte Dritter, vgl. [§ 406e StPO](https://www.gesetze-im-internet.de/stpo/__406e.html) für die Verletztenseite).

### 6. Rechtsschutz

- Gegen die Versagung: Antrag auf **gerichtliche Entscheidung**; im Ermittlungsverfahren nach § 147 Abs. 5 StPO.
- Bei Untersuchungshaft besonders dringlich (Haftprüfung).

## Risiken

- **Versagung** pauschal mit „Gefährdung des Untersuchungszwecks" begründet, ohne konkrete Tatsachen.
- Bei **Untersuchungshaft** haftrelevante Aktenteile vorenthalten → Verstoß gegen Waffengleichheit.
- **Umfang** zu eng — Spurenakten / Beiakten nicht herausgegeben.
- **Zeitpunkt** verkannt: nach Abschlussvermerk kein Versagungsgrund mehr, dennoch verzögert.

## Ausgabeformat

```
AKTENEINSICHT — <Az.> — <Datum>
VERTRAULICH — STRAFVERTEIDIGUNG

I.    Verfahrensstand                 <Ermittlung / Abschlussvermerk / Anklage>
II.   Antrag gestellt am:             <…>
III.  Umfang                          [§ 147 Abs. 1 StPO]
      Vollständige Akte + Beiakten:   [✅ / ⚠️]
IV.   Versagung                       [§ 147 Abs. 2 StPO]
      Begründung trägt:               [✅ / 🔴 pauschal]
      Untersuchungshaft → Offenlegung:[erforderlich / nicht einschlägig]
V.    Unverteidigter Beschuldigter    [§ 147 Abs. 4 StPO]   [einschlägig / nein]

Empfehlung: <…>
Nächster Schritt: <Antrag auf gerichtliche Entscheidung § 147 Abs. 5 StPO>
```

## Quellen

- [§ 147 StPO](https://www.gesetze-im-internet.de/stpo/__147.html), [§ 137 StPO](https://www.gesetze-im-internet.de/stpo/__137.html), [§ 32f StPO](https://www.gesetze-im-internet.de/stpo/__32f.html), [§ 406e StPO](https://www.gesetze-im-internet.de/stpo/__406e.html)
- Meyer-Goßner / Schmitt, StPO, 67. Aufl. 2024, § 147 Rn. 1 ff.
- Rechtsprechung zur Versagung bei Untersuchungshaft: `[unverifiziert – prüfen]`
