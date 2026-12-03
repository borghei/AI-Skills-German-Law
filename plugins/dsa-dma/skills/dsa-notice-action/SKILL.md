---
name: dsa-notice-action
description: "Melde- und Abhilfeverfahren nach Art. 16 DSA: wirksame Meldung, Kenntniserlangung und Verlust des Haftungsprivilegs nach Art. 6 DSA, Begründung nach Art. 17 DSA. Use when eine Plattform eine Meldung über rechtswidrige Inhalte erhalten hat oder ihr Meldesystem gestalten will."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /dsa-dma:dsa-notice-action

## Zweck

Der Notice-and-Action-Mechanismus nach **Art. 16 DSA** ([VO (EU) 2022/2065](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32022R2065)) ist das zentrale Scharnier zwischen Meldung rechtswidriger Inhalte, Reaktionspflicht der Plattform und dem **Haftungsprivileg nach Art. 6 DSA**. Eine ordnungsgemäße Meldung kann die "tatsächliche Kenntnis" auslösen, die das Privileg entfallen lässt. Dieser Skill prüft, ob ein Meldesystem konform ist und ob auf eine konkrete Meldung richtig reagiert wurde.

## Zuerst klären

Das Ergebnis hängt davon ab, ob die Meldung so präzise ist, dass sie Kenntnis im Sinne von Art. 6 DSA verschafft. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Rolle des Mandanten:** Hosting-Anbieter, Online-Plattform oder Marktplatz tragen nach Art. 3 DSA unterschiedlich weite Pflichten.
- **Inhalt und Form der Meldung:** nur eine Meldung mit den Angaben aus Art. 16 Abs. 2 DSA löst die Kenntnis und damit das Haftungsrisiko aus.
- **Behauptete Rechtswidrigkeit:** ob ein offensichtlicher Rechtsverstoß vorliegt, entscheidet über die gebotene Reaktion.
- **Bisherige Reaktion:** Entfernung, Sperrung oder Untätigkeit bestimmen, ob Haftung droht und welche Begründung geschuldet ist.

Hilfreich, aber nicht entscheidend: Beschreibung des bestehenden Meldesystems (elektronisch, leicht zugänglich).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Anwendungsbereich (Art. 16 Abs. 1 DSA)

Pflicht trifft **Hosting-Anbieter**. Sie müssen Mechanismen einrichten, über die jede Person elektronisch und einfach das Vorhandensein vermeintlich rechtswidriger Inhalte melden kann.

### 2. Inhalt einer wirksamen Meldung (Art. 16 Abs. 2 DSA)

Die Notice muss enthalten:

a) hinreichend begründete Erläuterung, warum der Inhalt rechtswidrig ist
b) genaue elektronische Angabe des Speicherorts (z. B. exakte URL)
c) Name und E-Mail-Adresse des Meldenden (außer bei mutmaßlichen Straftaten gegen die sexuelle Selbstbestimmung)
d) Erklärung über Gutgläubigkeit und Richtigkeit

### 3. Kenntniserlangung und Haftung (Art. 16 Abs. 3 i.V.m. Art. 6 DSA)

Eine Meldung, die alle Elemente nach Abs. 2 enthält, **begründet die Vermutung tatsächlicher Kenntnis** für die Zwecke von Art. 6 DSA. Ab diesem Zeitpunkt entfällt das Haftungsprivileg, wenn der Anbieter nicht **zügig** tätig wird (Entfernung oder Sperrung des Zugangs). Bei Online-Marktplätzen für Verbraucher kann das Privileg von vornherein eingeschränkt sein.

### 4. Bestätigung und Bearbeitung (Art. 16 Abs. 4–6 DSA)

- Empfangsbestätigung an den Meldenden (Abs. 4)
- Mitteilung der Entscheidung samt Rechtsbehelfshinweis (Abs. 5)
- Bearbeitung zeitnah, sorgfältig, frei von Willkür, objektiv; Offenlegung automatisierter Mittel (Abs. 6)

### 5. Begründung jeder Maßnahme (Art. 17 DSA)

Wird der Inhalt eingeschränkt, ist dem betroffenen Nutzer eine klare Begründung ("Statement of Reasons") nach **Art. 17 DSA** zu erteilen und an die DSA-Transparenzdatenbank zu übermitteln. Der Hinweis auf interne Beschwerde nach Art. 20 DSA und auf vertrauenswürdige Hinweisgeber Art. 22 DSA gehört dazu.

### 6. Behördliche Anordnungen (Art. 9 DSA)

Liegt der Inhaltsbeanstandung eine behördliche Anordnung gegen illegale Inhalte nach **Art. 9 DSA** zugrunde, gelten besondere Form- und Reaktionsregeln, die dem Notice-and-Action-Verfahren vorgehen.

## Risiken

- **Verschleppte Reaktion** — Untätigkeit nach wirksamer Meldung lässt das Haftungsprivileg nach Art. 6 DSA entfallen; Schadensersatz droht.
- **Overblocking** — vorschnelle Entfernung nicht eindeutig rechtswidriger Inhalte verletzt Nutzerrechte und Art. 17 DSA.
- **Unvollständige Meldung als Kenntnis behandelt** — eine Notice ohne die Elemente des Art. 16 Abs. 2 DSA löst die Kenntnisvermutung gerade nicht aus.
- **Begründung vergessen** — jede Maßnahme braucht ein Statement of Reasons nach Art. 17 DSA; Fehlen ist eigenständiger Verstoß.

## Ausgabeformat

```
DSA NOTICE-AND-ACTION-PRÜFUNG — <Plattform> — <Datum>

I.   Rolle (Art. 16 DSA)            [Hosting / Online-Plattform / Marktplatz]
II.  Meldung vollständig (Art. 16 Abs. 2 DSA)  [ja / nein — fehlende Elemente]
III. Kenntnisvermutung (Art. 16 Abs. 3 DSA)    [ausgelöst / nicht ausgelöst]
IV.  Haftungsprivileg (Art. 6 DSA)             [besteht / entfallen ab <Datum>]
V.   Reaktionsfrist                            [zügig — bis <…>]
VI.  Begründung erforderlich (Art. 17 DSA)     [ja — Inhalt / nein]
VII. Behördliche Anordnung (Art. 9 DSA)        [ja / nein]

Empfehlung: <…>
Nächste Schritte: <…>
```

## Quellen

### Statute

- [VO (EU) 2022/2065 (DSA)](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32022R2065) — Volltext
- Art. 6 DSA (Haftungsprivileg Hosting), Art. 9 DSA (Anordnungen), Art. 16 DSA (Notice-and-Action), Art. 17 DSA (Begründung), Art. 22 DSA (vertrauenswürdige Hinweisgeber)

### Sekundärliteratur

- Spindler/Schmitz, DSA-Kommentar, 1. Aufl. 2024
- BeckOK DSA (Online)
