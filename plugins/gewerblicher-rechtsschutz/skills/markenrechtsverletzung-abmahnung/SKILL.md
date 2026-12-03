---
name: markenrechtsverletzung-abmahnung
description: "Entwirft oder prüft eine markenrechtliche Abmahnung: Verletzung nach § 14 MarkenG, Unterlassung, Schadensersatz, Auskunft (§ 19 MarkenG), Unterlassungserklärung, Verjährung. Use when jemand einen Markenverletzer abmahnen will oder selbst eine Abmahnung wegen einer Marke erhalten hat."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /gewerblicher-rechtsschutz:markenrechtsverletzung-abmahnung

## Zweck

Die Abmahnung ist im Markenrecht das übliche Eintrittstor zum Unterlassungsanspruch. Formal mangelhafte Abmahnungen lösen keine Kostenerstattung aus und können einen Gegenanspruch wegen unberechtigter Schutzrechtsverwarnung auslösen.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob die Marke rechtsbeständig ist und die Verletzungshandlung im geschäftlichen Verkehr markenmäßig erfolgt. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Seite des Mandanten:** Abmahnender braucht eine substantiierte Abmahnung, Abgemahnter eine Reaktion innerhalb der gesetzten Frist.
- **Geschützte Marke (Eintragungsnummer, Register, Benutzungslage):** eine nicht benutzte Marke ist dem Benutzungseinwand nach § 25 ausgesetzt und trägt keine Ansprüche.
- **Verletzungshandlung, Warenähnlichkeit, Verkehrskreise:** daran hängt die Verwechslungsgefahr nach § 14 Abs. 2.
- **Bekanntheit der Marke:** nur eine bekannte Marke genießt den erweiterten Schutz nach § 14 Abs. 2 Nr. 3 MarkenG.

Hilfreich, aber nicht entscheidend: Vorgeschichte (frühere Abmahnungen oder Berechtigungsanfragen).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Schutzrechtsstand prüfen

- Markeneintrag (Klasse, Gebiet, Eintragsdatum)
- Benutzungspflicht § 25 MarkenG (5-Jahres-Frist)
- Anhängige Löschungsverfahren?
- Geographischer Schutzbereich (DE / EU / WIPO)

### 2. Verletzungshandlung § 14 MarkenG

#### Tatbestände

- **§ 14 Abs. 2 Nr. 1**: Identische Zeichen + identische Waren = Doppelidentität
- **§ 14 Abs. 2 Nr. 2**: Verwechslungsgefahr (Zeichen- und Warenähnlichkeit)
- **§ 14 Abs. 2 Nr. 3**: Bekannte Marke, Ausnutzung oder Beeinträchtigung der Unterscheidungskraft / Wertschätzung

#### Ansprüche

- **Unterlassung** § 14 Abs. 5 MarkenG
- **Schadensersatz** § 14 Abs. 6 MarkenG (drei Berechnungsmethoden: konkreter Schaden, Verletzergewinn, Lizenzanalogie)
- **Auskunft** § 19 MarkenG
- **Vernichtung / Rückruf** § 18 MarkenG

### 3. Abmahnung — Pflichtinhalte

- **Genau bezeichnete Verletzungshandlung** (Wortlaut, Schaltung, Datum, Beleg)
- **Markenrecht** mit Eintragungsnummer
- **Unterlassungsverlangen** + **strafbewehrte Unterlassungserklärung** zur Annahme (modifizierbar)
- **Frist** zur Annahme (üblich: 1–2 Wochen; kurz, aber angemessen)
- **Anwaltskosten** Erstattungsanspruch nach RVG (§§ 13 ff., Vergütungsverzeichnis)
- **Schadensersatzvorbehalt**

### 4. Reaktion auf Abmahnung

| Reaktion | Wirkung |
|---|---|
| Strafbewehrte Unterlassungserklärung unterschreiben | Wiederholungsgefahr entfällt; Vertragsstrafe bei Wiederholung |
| Modifiziert unterschreiben | Wirksamkeit hängt von der Reichweite ab |
| Negative Feststellungsklage | Wenn Abmahnung unberechtigt |
| Schweigen | Wiederholungsgefahr bleibt, Klage / einstweilige Verfügung droht |

### 5. Berechtigungsanfrage (statt Abmahnung)

Reines Auskunftsersuchen ohne Drohung mit gerichtlichen Schritten: keine Anwaltskosten erstattbar, milderes Mittel.

### 6. Unberechtigte Schutzrechtsverwarnung

Bei objektiv unberechtigter Abmahnung haftet der Markeninhaber dem Abgemahnten auf Schadensersatz (§§ 823, 826 BGB) und Unterlassung. BGH-Rspr.: hohe Anforderungen — der Abmahnende muss sich nicht zu „einer rechtlichen Würdigung in jedem Fall verpflichten lassen", soweit er einen vertretbaren Standpunkt eingenommen hat.

### 7. Verjährung

§ 20 MarkenG: 3 Jahre ab Kenntnis und Erhalt — sonst regelmäßige Verjährung nach BGB.

### 8. Sonderfall Domain-Verletzungen

Domain als markenmäßige Benutzung: BGH bejaht regelmäßig, wenn Verkehr Marke erkennt. UDRP / DENIC-Streitschlichtung als alternative Verfahren.

## Quellen

### Statute

- [§ 14 MarkenG](https://www.gesetze-im-internet.de/markeng/__14.html), [§ 15 MarkenG](https://www.gesetze-im-internet.de/markeng/__15.html)
- [§§ 18, 19, 20, 25 MarkenG](https://www.gesetze-im-internet.de/markeng/)
- [§§ 8, 12 UWG](https://www.gesetze-im-internet.de/uwg_2004/__8.html) (kumulativ bei Lauterkeitsrecht)
- [§ 23 RVG](https://www.gesetze-im-internet.de/rvg/__23.html) (Kosten)
- [Verordnung (EU) 2017/1001 (UMV)](https://eur-lex.europa.eu/eli/reg/2017/1001/oj) (Unionsmarke)

### Kommentare

- Ströbele / Hacker, MarkenG, 14. Aufl. 2023
- Ingerl / Rohnke, Markengesetz, 4. Aufl. 2022
- BeckOK MarkenG (Online)

### Rechtsprechung

- EuGH, Urt. v. 18.06.2009 – C-487/07 (L'Oréal/Bellure) `[unverifiziert – prüfen]` (bekannte Marke)

## Ausgabeformat

```
ABMAHNUNG MARKENRECHTSVERLETZUNG — <Mandant Markeninhaber> — <Datum>

I.    Geschützte Marke
      Eintragungsnummer:              <DE / EUIPO Nr.>
      Wort/Bild:                      <…>
      Klassen:                        <…>
      Benutzungspflicht erfüllt:      [✓ / 🟡]

II.   Verletzungshandlung
      Tatbestand:                     [§ 14 Abs. 2 Nr. 1 / 2 / 3]
      Konkret:                        <…>
      Belege (Anlagen):               <…>

III.  Ansprüche
      Unterlassung:                   [ja]
      Schadensersatz Methode:         [Lizenzanalogie / Verletzergewinn / konkret]
      Auskunft § 19:                  [ja]
      Vernichtung / Rückruf:          [optional]

IV.   Strafbewehrte Unterlassungserklärung (Entwurf):
      <Wortlaut>

V.    Frist zur Abgabe:               <Datum, 1-2 Wochen>
VI.   Anwaltskostenerstattung:        <EUR (Gegenstandswert / Geschäftsgebühr)>

Hinweis: Bei modifizierter Annahme bitte Modifikation begründen.
Bei Nichtannahme: einstweilige Verfügung / Klage.
```

## Risiken / typische Fehler

- **Unterlassungserklärung zu weit verlangt** — Verstoß gegen Verhältnismäßigkeit, Risiko Gegenforderung.
- **Bekannte Marke ohne Begründung der Bekanntheit** — § 14 Abs. 2 Nr. 3 setzt diese voraus.
- **Doppelidentität bei ähnlichen Waren behauptet** — Nr. 1 verlangt strenge Identität.
- **Frist zu kurz** (< 1 Woche) → kein Verzug, kein Kostenerstattungsanspruch.
- **Unberechtigte Schutzrechtsverwarnung** — wenn Marke nicht stark genug, eigene Haftung.
- **Verjährung nicht geprüft** — § 20 MarkenG i.V.m. §§ 195, 199 BGB.
- **Benutzungspflicht § 25 nicht erfüllt** — Marke löschungsreif, Abmahnung wertlos.
