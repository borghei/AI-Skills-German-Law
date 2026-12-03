---
name: it-sicherheit-meldepflichten
description: "Ordnet eine Einrichtung ins neue BSIG ein und leitet ihre Pflichten ab: Anwendungsbereich (§ 28 BSIG), Stand der Technik (§ 30 BSIG, früher § 8a), Meldepflicht (§ 32 BSIG, früher § 8b), Bußgeld (§ 65 BSIG). Use when ein KRITIS-Betreiber oder IT-Dienstleister seine BSIG-Pflichten braucht."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /it-recht:it-sicherheit-meldepflichten

## Zweck

Das BSIG verpflichtet Betreiber Kritischer Infrastrukturen sowie — seit Umsetzung der NIS2-Richtlinie — rund 29.500 „besonders wichtige" und „wichtige" Einrichtungen zu technisch-organisatorischen Sicherheitsmaßnahmen nach dem **Stand der Technik** und zu raschen Meldungen erheblicher Sicherheitsvorfälle an das BSI. Dieser Skill ordnet eine konkrete Einrichtung in den Anwendungsbereich ein, bestimmt die geltenden Pflichten und bewertet das Bußgeld- und Haftungsrisiko.

**Rechtslage-Hinweis:** Das NIS2-Umsetzungsgesetz (NIS2UmsuCG) ist am **6.12.2025** in Kraft getreten und hat das BSIG neu gefasst. Die früher in **§ 8a BSIG** (Sicherheit/Stand der Technik) und **§ 8b BSIG** (Meldepflicht zentrale Stelle) geregelten KRITIS-Pflichten finden sich in der Neufassung in **§ 30 BSIG** (Risikomanagement), § 31 BSIG (besondere KRITIS-Anforderungen) und **§ 32 BSIG** (Meldepflichten). Der Skill weist beide Fundstellen aus, weil Altverträge, Audit-Nachweise und ältere Branchenstandards noch auf §§ 8a, 8b BSIG verweisen.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob die Einrichtung überhaupt unter das BSIG fällt und in welcher Kategorie. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Sektor:** ohne Zuordnung zu einem erfassten Sektor bestehen keine BSIG-Pflichten.
- **Unternehmensgröße und KRITIS-Schwellenwerte:** sie entscheiden zwischen KRITIS-Betreiber, besonders wichtiger und wichtiger Einrichtung und damit über Nachweis- und Bußgeldrahmen.
- **Eingetretener Sicherheitsvorfall (Zeitpunkt, Auswirkung):** liegt einer vor, laufen die Meldefristen nach § 32 BSIG bereits.

Hilfreich, aber nicht entscheidend: bestehende Maßnahmen (ISMS, Zertifizierung, B3S-Branchenstandard), letzter Audit- oder Prüfnachweis (Datum).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Anwendungsbereich (§ 28 BSIG)

- KRITIS-Betreiber: Anlage erreicht Schwellenwert der KRITIS-Verordnung.
- Besonders wichtige Einrichtung: u. a. große Unternehmen kritischer Sektoren, qualifizierte Vertrauensdiensteanbieter, TLD-Registries, Telekommunikation.
- Wichtige Einrichtung: mittlere Unternehmen erfasster Sektoren (Regel: ab 50 Beschäftigte oder 10 Mio. EUR Umsatz/Bilanzsumme).
- Ergebnis bestimmt Aufsichtsregime (ex ante / reaktiv) und Bußgeldrahmen.

### 2. Risikomanagement / Stand der Technik (§ 30 BSIG, früher § 8a BSIG)

Geeignete, verhältnismäßige und wirksame technische und organisatorische Maßnahmen, u. a.:

- Risikoanalyse- und Sicherheitskonzepte, Konzepte für Kryptografie und Verschlüsselung
- Bewältigung von Sicherheitsvorfällen, Business Continuity / Backup-Management
- Sicherheit der Lieferkette, Zugriffskontrolle, Multi-Faktor-Authentifizierung
- Bewertung der Wirksamkeit (Stand der Technik, einschlägige europäische Normen)

KRITIS-Betreiber: zusätzlich Systeme zur Angriffserkennung und Nachweispflicht alle zwei Jahre (§ 31 BSIG, früher § 8a BSIG Abs. 3).

### 3. Meldepflichten (§ 32 BSIG, früher § 8b BSIG)

Mehrstufiges Meldeschema für erhebliche Sicherheitsvorfälle über das BSI-Portal:

- **Erstmeldung** unverzüglich, spätestens **24 Stunden** nach Kenntnis
- **Folgemeldung** (Bestätigung/Aktualisierung) binnen **72 Stunden**
- **Abschlussbericht** binnen **eines Monats**

Erheblich ist ein Vorfall insbesondere bei schwerwiegender Betriebsstörung oder finanziellen/immateriellen Schäden Dritter.

### 4. Registrierung und Governance

- Registrierungspflicht beim BSI (§ 33 ff. BSIG); Frist nach Inkrafttreten am 6.3.2026 abgelaufen — Neueinrichtungen registrieren sich fristgerecht.
- Geschäftsleiter müssen Risikomaßnahmen billigen, überwachen und sich schulen (§ 38 BSIG); persönliche Verantwortlichkeit.

### 5. Sanktionen (§ 65 BSIG)

- Besonders wichtige Einrichtungen: bis 10 Mio. EUR oder 2 % des weltweiten Jahresumsatzes.
- Wichtige Einrichtungen: bis 7 Mio. EUR oder 1,4 % des Umsatzes.

## Risiken / typische Fehler

- **Verspätete Meldung** — Versäumen der 24-Stunden-Erstmeldung verletzt die Meldepflicht nach § 32 BSIG und ist bußgeldbewehrt.
- **Stand der Technik nicht eingehalten** — veraltete oder nicht dokumentierte Maßnahmen genügen § 30 BSIG (früher § 8a BSIG) nicht.
- **Bußgeld** — Verstöße gegen § 30/§ 32 BSIG lösen den Rahmen des § 65 BSIG aus (bis 2 % Konzernumsatz).
- **Geschäftsleiterhaftung** — unterlassene Billigung/Überwachung der Maßnahmen begründet persönliche Verantwortlichkeit der Leitung (§ 38 BSIG).

## Ausgabeformat

```
IT-SICHERHEIT & MELDEPFLICHTEN — <Einrichtung> — <Datum>

I.    Anwendungsbereich (§ 28 BSIG)
      Einordnung:                 [KRITIS / besonders wichtig / wichtig / nicht erfasst]
      Sektor / Schwelle:          <…>
II.   Risikomanagement (§ 30 BSIG / § 8a BSIG a.F.)
      Stand der Technik:          [✓ / ⚠️ / ❌]   Lücken: <…>
      KRITIS-Nachweis (§ 31):     [aktuell / fällig / fehlt]
III.  Meldepflicht (§ 32 BSIG / § 8b BSIG a.F.)
      24h / 72h / 1 Monat:        [eingehalten / versäumt / N/A]
IV.   Registrierung & Governance
      BSI-Registrierung:          [✓ / 🔴]
      Geschäftsleiterpflichten:   [erfüllt / offen]
V.    Bußgeldrisiko (§ 65 BSIG)
      Rahmen:                     <bis 10 Mio. / 7 Mio. EUR>

Handlungsempfehlung:              <…>
```

## Quellen

- [§ 30 BSIG](https://www.gesetze-im-internet.de/bsig_2025/__30.html), [§ 31 BSIG](https://www.gesetze-im-internet.de/bsig_2025/__31.html), [§ 32 BSIG](https://www.gesetze-im-internet.de/bsig_2025/__32.html), [§ 65 BSIG](https://www.gesetze-im-internet.de/bsig_2025/__65.html) (Neufassung, in Kraft seit 6.12.2025)
- [§ 8a BSIG, § 8b BSIG (a.F.)](https://www.gesetze-im-internet.de/bsig_2009/) — IT-SiG 2.0, weiterhin in Altnachweisen referenziert
- [NIS2-Richtlinie (EU) 2022/2555](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32022L2555)
- KRITIS-Verordnung (BSI-KritisV); B3S-Branchenstandards des BSI
