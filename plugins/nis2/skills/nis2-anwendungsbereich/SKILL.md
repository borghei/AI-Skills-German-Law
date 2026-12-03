---
name: nis2-anwendungsbereich
description: "Prüft, ob eine Einrichtung unter NIS2 fällt und wie sie sich einstuft: Sektoren Anhang I/II, Größenschwellen (§ 28 BSIG, Art. 3 NIS2-RL), Registrierungspflicht (§§ 33, 34 BSIG). Use when ein Unternehmen wissen will, ob es vom neuen BSIG betroffen ist und sich beim BSI registrieren muss."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---

# /nis2:nis2-anwendungsbereich

## Zweck

Das **NIS2-Umsetzungsgesetz** (in Kraft seit 06.12.2025) hat das BSIG neu gefasst und den Adressatenkreis von rund 2.100 auf etwa 29.000 Einrichtungen erweitert. Wer betroffen ist, ergibt sich aus dem Zusammenspiel von **Sektor** (Anhang I/II zum BSIG), **Größenschwellen** und Einrichtungskategorie. Anders als früher gibt es **keine behördliche Einzelfeststellung** mehr — die Einrichtung muss sich **selbst einstufen** und registrieren.

## Zuerst klären

Am stärksten bestimmt das Ergebnis die Sektor-Zuordnung der tatsächlichen Tätigkeit, kombiniert mit den Größenschwellen. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Tätigkeit / Sektor:** ohne Treffer in Anhang I oder II gibt es keine Betroffenheit, gleich wie groß das Unternehmen ist.
- **Beschäftigte, Jahresumsatz, Jahresbilanzsumme:** trennen besonders wichtige von wichtigen Einrichtungen und von nicht betroffenen.
- **Sonderstatus (KRITIS-Betreiber, qualifizierter Vertrauensdiensteanbieter, DNS, TLD, Cloud, Rechenzentrum):** diese Einrichtungen fallen teils unabhängig von den Größenschwellen unter das BSIG.
- **Konzernstruktur:** verbundene Unternehmen werden bei der Schwellenberechnung mitgezählt und können die Einstufung kippen.

Hilfreich, aber nicht entscheidend: keine weiteren; Unterlagen zum Unternehmensgegenstand und zu Kunden im Lieferketten-Kontext helfen beim Begründen.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Sektor-Zuordnung (Anhang I / II BSIG)

- **Anhang I** (hohe Kritikalität): u. a. Energie, Verkehr, Bankwesen, Finanzmarktinfrastruktur, Gesundheit, Trinkwasser, Abwasser, digitale Infrastruktur, IKT-Dienste-Verwaltung, Weltraum.
- **Anhang II** (sonstige kritische Sektoren): u. a. Post/Kurier, Abfall, Chemie, Lebensmittel, verarbeitendes Gewerbe (inkl. Maschinenbau), digitale Dienste, Forschung.

### 2. Größenschwellen (§ 28 BSIG)

| Kategorie | Schwelle |
|---|---|
| **Besonders wichtige Einrichtung** | KRITIS-Betreiber, qualifizierte Vertrauensdiensteanbieter oder Anhang-I-Typ mit ≥ 250 Beschäftigten **oder** > 50 Mio. € Umsatz **und** > 43 Mio. € Bilanzsumme |
| **Wichtige Einrichtung** | Anhang-I-/II-Typ mit ≥ 50 Beschäftigten **oder** > 10 Mio. € Umsatz **und** > 10 Mio. € Bilanzsumme |

- Bei bestimmten Typen (DNS, TLD, qualifizierte Vertrauensdienste, KRITIS) gelten die **Größenschwellen** nicht — Betroffenheit unabhängig von der Größe.
- Terminologie: Die NIS2-RL spricht in Art. 3 von **wesentliche** und **wichtige Einrichtungen**; das BSIG setzt dies als **besonders wichtige** und **wichtige Einrichtungen** um.

### 3. Selbsteinstufung statt Bescheid

- Es ergeht **kein** behördlicher Feststellungsbescheid; die Einrichtung trägt die Darlegungslast ihrer **Selbsteinstufung**.

### 4. Registrierungspflicht (§§ 33/34 BSIG)

- **§ 33 BSIG**: allgemeine **Registrierungspflicht** beim BSI — binnen **drei Monaten** ab Erfüllung der Kriterien.
- **§ 34 BSIG**: besondere Registrierungspflicht für bestimmte Typen (z. B. DNS-Diensteanbieter, TLD-Registries, Cloud-/Rechenzentrumsdienste, CDN), teils mit zusätzlichen Angaben.
- Registrierungsportal des BSI; Aktualisierungspflicht bei Änderungen.

### 5. Folgepflichten

- Mit der Betroffenheit greifen unmittelbar Risikomanagement (§ 30 BSIG), Meldepflichten (§ 32 BSIG) und Leitungspflichten (§ 38 BSIG).

## Risiken / typische Fehler

- **Größenschwellen** falsch berechnet — verbundene Unternehmen und der Wegfall der Schwelle bei Sondertypen (DNS, KRITIS) werden oft übersehen.
- **Registrierungspflicht** verpasst — die Drei-Monats-Frist nach § 33 BSIG läuft automatisch, ohne behördliche Aufforderung.
- **Selbsteinstufung** unterlassen — es gibt keinen Bescheid; wer auf Post vom BSI wartet, ist bereits säumig.
- **Lieferketten**-Betroffenheit verkannt — auch Zulieferer in Anhang-II-Sektoren (z. B. Maschinenbau) können erfasst sein.

## Quellen

### Statute

- [§ 28 BSIG (n.F.)](https://www.gesetze-im-internet.de/bsig_2025/__28.html) — besonders wichtige und wichtige Einrichtungen
- [§ 33 BSIG (n.F.)](https://www.gesetze-im-internet.de/bsig_2025/__33.html) — Registrierungspflicht
- [§ 34 BSIG (n.F.)](https://www.gesetze-im-internet.de/bsig_2025/__34.html) — besondere Registrierungspflicht
- [Richtlinie (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) — Art. 3 NIS2-RL, Anhang I / Anhang II

### Sekundärliteratur

- Eckhardt, NIS2, 1. Aufl. 2024
- OpenKRITIS, „NIS2-Umsetzungsgesetz in Deutschland"

## Ausgabeformat

```
NIS2-ANWENDUNGSBEREICH — <Einrichtung> — <Datum>

I.    Sektor-Zuordnung (Anhang I / II)     [Typ / Sektor]
II.   Größenschwellen (§ 28 BSIG)
      Beschäftigte / Umsatz / Bilanz        <Werte>  Schwelle erreicht? [Ja/Nein]
      Sondertyp ohne Schwelle?              [Ja/Nein]
III.  Einrichtungskategorie                 [besonders wichtig / wichtig / nicht betroffen]
IV.   Registrierungspflicht                 [§ 33 BSIG / § 34 BSIG]  Frist: <Datum + 3 Monate>
V.    Folgepflichten                         [§ 30 / § 32 / § 38 BSIG aktiviert]

Selbsteinstufung dokumentiert: <Begründung>
Nächster Schritt: <…>
```
