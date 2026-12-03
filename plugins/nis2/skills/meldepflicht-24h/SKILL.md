---
name: meldepflicht-24h
description: "Steuert die NIS2-Meldekette an das BSI bei einem erheblichen Sicherheitsvorfall: 24h-Frühwarnung, 72h-Erstmeldung, Endbericht (Art. 23 NIS2, BSIG), Abgleich mit Art. 33 DSGVO. Use when gerade ein Cyberangriff, Systemausfall oder Datenleck läuft und klar sein muss, was bis wann ans BSI geht."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /nis2:meldepflicht-24h

## Zweck

Die NIS2-Meldepflicht hat **drei kaskadierende Fristen** (24h / 72h / 1 Monat). Eine versäumte Frist ist persönlich haftungsrelevant für die Geschäftsleitung (Art. 20 NIS2).

> **Rechtsstand: Dezember 2026.** Das NIS2UmsuCG (G v. 02.12.2025, BGBl. 2025 I Nr. 301) ist am 06.12.2025 in Kraft getreten; die Meldepflichten stehen in **§ 32 BSIG** (n.F., früher § 8b BSIG): Frühwarnung binnen 24 Stunden (Abs. 1 Nr. 1), Meldung binnen 72 Stunden (Abs. 1 Nr. 2), Abschlussmeldung spätestens einen Monat nach der Meldung (Abs. 1 Nr. 4), bei andauerndem Vorfall stattdessen Fortschrittsmeldung (Abs. 2). Die Pflicht gilt frühestens ab Einrichtung des Meldewegs (Abs. 1 S. 2). BSIG zuletzt geändert durch Art. 1 G v. 20.11.2026 (BGBl. 2026 I Nr. 355); Auswirkungen auf § 32 `[unverifiziert – prüfen]`.

## Zuerst klären

Am stärksten bestimmt das Ergebnis, ob der Vorfall die Erheblichkeitsschwelle des Art. 23 Abs. 3 NIS2 erreicht und wann die Einrichtung Kenntnis erlangt hat. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Zeitpunkt der Kenntniserlangung:** ab ihm laufen die 24-Stunden- und 72-Stunden-Frist; eine Stunde Unschärfe kann die Frühwarnung verspäten.
- **Art des Vorfalls und betroffene Dienste:** entscheiden über die Erheblichkeit und darüber, ob personenbezogene Daten betroffen sind und parallel Art. 33 DSGVO greift.
- **Einordnung der Einrichtung (wesentlich / wichtig, Anhang I/II):** nur betroffene Einrichtungen sind meldepflichtig; die Einordnung bestimmt auch den Bußgeldrahmen.

Hilfreich, aber nicht entscheidend: mögliche grenzüberschreitende Auswirkungen, vorab informierte Stellen (BSI, andere Aufsicht, Strafverfolgung).

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Erheblichkeitsschwelle (Art. 23 Abs. 3 NIS2)

Vorfall ist meldepflichtig, wenn er

- **schwerwiegende Betriebsstörungen** oder **erhebliche finanzielle Verluste** verursacht oder verursachen kann, **oder**
- andere natürliche oder juristische Personen durch erhebliche materielle/immaterielle Schäden betreffen kann.

### 2. 24-Stunden-Frühwarnung

An die zuständige Behörde (in DE: BSI über das Online-Meldeportal), enthält:

- Verdacht auf rechtswidrige oder bösartige Handlung
- Grenzüberschreitende Auswirkungen
- Status: Frühwarnung („Initial notification")

### 3. 72-Stunden-Erstmeldung

Vollständige Vorfallmeldung mit:

- Bewertung der Schwere
- Bewertung des Risikos
- Ggf. Indikatoren der Kompromittierung (IoCs)

### 4. Zwischenbericht

Auf Verlangen der Behörde, **kein** statischer Termin. Sinnvoll bei länger andauernden Vorfällen.

### 5. Endbericht (innerhalb 1 Monat ab Erstmeldung)

- Detaillierte Beschreibung des Vorfalls einschließlich Schweregrad und Auswirkungen
- Art der zugrunde liegenden Bedrohung oder Ursache
- Eingeleitete und laufende Abhilfemaßnahmen
- Ggf. grenzüberschreitende Auswirkungen

### 6. Verzahnung mit DSGVO Art. 33 / 34

Wenn personenbezogene Daten betroffen: **zusätzliche** DSGVO-Meldung an LfDI/BfDI binnen 72 h sowie ggf. Betroffenenbenachrichtigung Art. 34.

### 7. Strafverfolgung

Bei Verdacht auf Cyberstraftat (z. B. §§ 202a, 202c, 303a, 303b StGB): Anzeige an ZAC (Zentrale Ansprechstelle Cybercrime) erwägen.

## Quellen

### Statute

- [Richtlinie (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) — Art. 20, 21, 23, Anhang I/II
- NIS2UmsuCG (G v. 02.12.2025, BGBl. 2025 I Nr. 301, in Kraft seit 06.12.2025) — [§ 32 BSIG](https://www.gesetze-im-internet.de/bsig_2025/__32.html) (Meldepflichten)
- [BSI – NIS2-Hinweise](https://www.bsi.bund.de/) — Anlaufstelle für die Meldungen
- [Art. 33 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679) für die DSGVO-Verzahnung

### Sekundärliteratur

- Eckhardt, NIS2, 1. Aufl. 2024
- Voigt/Schmitz, Cybersicherheitsrecht, 2. Aufl. 2024

## Ausgabeformat

```
NIS2-MELDUNG — <Vorfall-ID> — <Datum>

I.    Einordnung der Einrichtung    [wesentlich / wichtig]
II.   Erheblichkeit (Art. 23 Abs. 3) [✅ / ❌]
III.  Meldekaskade
      24h-Frühwarnung   Frist: <Datum + 24h>  Status: <abgesetzt / offen>
      72h-Erstmeldung    Frist: <Datum + 72h>  Status: <…>
      Endbericht         Frist: <Datum + 1M>   Status: <…>
IV.   Inhalte je Meldestufe          <Schablonen-Verweise>
V.    DSGVO-Verzahnung               [N/A / 72h-Meldung erforderlich]
VI.   Strafrechtliche Anzeige         [N/A / erwägen — § 202a StGB usw.]

Eskalationspfad: <Geschäftsleitung wann / wie>
Nächster Schritt: <…>
```

## Risiken / typische Fehler

- **24h-Frist** beginnt mit **Kenntniserlangung**, nicht mit "Bestätigung". Verzögerungstaktiken kosten Haftung.
- **Vergessene DSGVO-Verzahnung** bei personenbezogenen Daten — doppelte Meldepflicht.
- **Geschäftsleitung nicht eingebunden** — NIS2 verlangt explizit Schulung und Verantwortlichkeit der Leitung (Art. 20).
- **Lieferantenvorfall ignoriert** — auch Sicherheitsvorfälle bei IT-Dienstleistern können meldepflichtig sein (Art. 21 Abs. 2 lit. d).
- **„Bösartige Handlung" zu zögerlich angekreuzt** — bei Verdacht (nicht erst bei Beweis) ankreuzen.
