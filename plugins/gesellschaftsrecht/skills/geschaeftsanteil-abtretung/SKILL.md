---
name: geschaeftsanteil-abtretung
description: "Prüft Kauf und Abtretung von GmbH-Geschäftsanteilen: Beurkundung nach § 15 GmbHG, Vinkulierung, Gesellschafterliste §§ 16, 40 GmbHG, gutgläubiger Erwerb, Einlagehaftung, Steuerfallen. Use when Anteile verkauft, verschenkt, vererbt oder treuhänderisch übertragen werden."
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

# /gesellschaftsrecht:geschaeftsanteil-abtretung

## Zweck

Bei der Anteilsübertragung entscheidet nicht der Vertrag allein, sondern die im Handelsregister aufgenommene Gesellschafterliste, wer gegenüber der GmbH Gesellschafter ist. Formfehler machen schon die Verpflichtung nichtig, eine übersehene Vinkulierung hält die Abtretung schwebend unwirksam, und eine falsche Liste kann einem Dritten den gutgläubigen Erwerb ermöglichen. Der Skill führt durch Form, Zustimmungen, Liste und die steuerlichen Fallen.

> **Rechtsstand: Dezember 2026.** [§ 15 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__15.html) verlangt notarielle Form für Verpflichtung und Abtretung; eine Beurkundung per Video ist dafür nach geltendem Recht **nicht** vorgesehen. Der Rechtsausschuss hat am 14.10.2026 empfohlen, Anteilsabtretungen in das notarielle Online-Verfahren aufzunehmen (BT-Drs. 21/8596 zu BT-Drs. 21/4782, neuer § 15 Abs. 3 S. 2 ff. GmbHG-E); Verkündung und Inkrafttreten nicht nachgewiesen `[unverifiziert – BGBl. prüfen]`.

## Zuerst klären

Am stärksten bestimmen Satzung und aktuelle Gesellschafterliste das Ergebnis. Fehlt eine dieser Angaben und würde sie das Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **Satzung (Vinkulierung, Vorkaufs- und Mitveräußerungsrechte, Einziehung):** entscheidet, ob und mit welcher Zustimmung abgetreten werden kann.
- **Aktuelle Gesellschafterliste im Handelsregister und Kette der Vorerwerbe:** zeigt Legitimation und Risiko eines Erwerbs vom Nichtberechtigten.
- **Art des Geschäfts (Kauf, Schenkung, Treuhand, Erbfall, Teilabtretung) und Beteiligungshöhe:** steuert Form, Steuern (Grunderwerbsteuer, Verlustvorträge) und Folgepflichten.

Hilfreich, aber nicht entscheidend: Stand der Einlagen, Gesellschaftervereinbarung, Grundbesitz der GmbH, Güterstand des Veräußerers.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.

## Ablauf

### 1. Form (§ 15 Abs. 3, 4 GmbHG)

- **Abtretung** (Verfügung): notarieller Vertrag (§ 15 Abs. 3).
- **Verpflichtung** (Kauf, Schenkung, Option, Vorvertrag, Treuhandabrede mit Abtretungspflicht): ebenfalls notarielle Form (§ 15 Abs. 4 S. 1); der Formmangel wird durch die formgerechte Abtretung geheilt (§ 15 Abs. 4 S. 2).
- Beurkundung im Ausland: nur bei Gleichwertigkeit; seit der Einreichungspflicht des Notars für die Liste (§ 40 Abs. 2) praktisch problematisch `[unverifiziert – prüfen]`.
- Nebenabreden (Garantien, Earn-out) gehören in dieselbe Urkunde; sonst Nichtigkeitsrisiko des ganzen Verpflichtungsgeschäfts.

### 2. Vinkulierung und Satzungsrechte (§ 15 Abs. 5 GmbHG)

- Ist die Abtretung an die Genehmigung der Gesellschaft oder der Gesellschafter gebunden, ist sie bis zur Genehmigung **schwebend unwirksam**.
- Zuständigkeit nach Satzung; Erklärung gegenüber dem Erwerber durch den Geschäftsführer, intern auf Grundlage eines Gesellschafterbeschlusses.
- Vorkaufsrechte, Andienungspflichten, Drag/Tag-along aus Satzung oder Gesellschaftervereinbarung beachten.

### 3. Gesellschafterliste und Legitimation ([§ 16 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__16.html), [§ 40 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__40.html))

- Gegenüber der GmbH gilt als Gesellschafter nur, wer in der **im Handelsregister aufgenommenen** Liste steht (§ 16 Abs. 1 S. 1). Rechtshandlungen des Erwerbers (Stimmabgabe, Beschlüsse) gelten rückwirkend als wirksam, wenn die Liste unverzüglich aufgenommen wird (§ 16 Abs. 1 S. 2).
- **Wirkt ein Notar mit**, reicht er die neue Liste nach Wirksamwerden ein (§ 40 Abs. 2); bei aufschiebend bedingter Abtretung erst nach Bedingungseintritt.
- Ohne Notarbeteiligung (Erbfall, Einziehung): Geschäftsführer auf Mitteilung und Nachweis (§ 40 Abs. 1).
- Inhalt: Name, Geburtsdatum, Wohnort, Nennbeträge, laufende Nummern, prozentuale Beteiligung; bei juristischen Personen Register und Nummer; eine GbR nur, wenn sie im Gesellschaftsregister eingetragen ist (§ 40 Abs. 1 S. 3).
- Die Geschäftsführer haften für eine schuldhaft falsche Liste (§ 40 Abs. 3).

### 4. Gutgläubiger Erwerb (§ 16 Abs. 3 GmbHG)

- Erwerb vom Nichtberechtigten möglich, wenn der Veräußerer in der Liste steht, **außer** die Liste ist weniger als drei Jahre unrichtig und dies ist dem Berechtigten nicht zuzurechnen, der Erwerber ist bösgläubig oder grob fahrlässig, oder der Liste ist ein **Widerspruch** zugeordnet.
- Schutz des wahren Inhabers: Widerspruch durch einstweilige Verfügung oder Bewilligung (§ 16 Abs. 3 S. 4, 5).
- Kein gutgläubiger Zwischenerwerb eines bereits aufschiebend bedingt abgetretenen Anteils; das „Zwei-Listen-Modell“ ist unzulässig (BGH, Beschl. v. 20.09.2011 – II ZB 17/10, BGHZ 191, 84, [dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=20.09.2011&Aktenzeichen=II%20ZB%2017/10)).
- Gutglaubensschutz erfasst Inhaberschaft, nicht Lastenfreiheit oder Existenz des Anteils; Due Diligence der Erwerbskette bleibt nötig.

### 5. Haftung des Erwerbers

- Für rückständige Einlagen im Zeitpunkt der Listenaufnahme haftet der Erwerber neben dem Veräußerer (§ 16 Abs. 2).
- Verdeckte Sacheinlagen und Hin- und Herzahlen der Vergangenheit gehen als offene Einlageschuld mit über.

### 6. Steuern und Nebenfolgen (Hinweis, keine Steuerberatung)

- Veräußerungsgewinn bei Beteiligung ≥ 1 % im Privatvermögen: [§ 17 EStG](https://www.gesetze-im-internet.de/estg/__17.html) (Teileinkünfteverfahren).
- Verlustvorträge der GmbH: schädlicher Beteiligungserwerb über 50 % ([§ 8c KStG](https://www.gesetze-im-internet.de/kstg_1977/__8c.html)).
- Grundbesitz der GmbH: Grunderwerbsteuer bei Vereinigung von mindestens 90 % der Anteile ([§ 1 Abs. 3 GrEStG](https://www.gesetze-im-internet.de/grestg_1983/__1.html)).
- Familienrecht: Verfügung über das (nahezu) ganze Vermögen eines im gesetzlichen Güterstand lebenden Ehegatten braucht Zustimmung (§ 1365 BGB).
- **Transparenzregister:** Änderung des wirtschaftlich Berechtigten unverzüglich mitteilen (§ 20 GwG; siehe `/gesellschaftsrecht:transparenzregister`).

## Ausgabeformat

```
ANTEILSÜBERTRAGUNG — <GmbH> — <Veräußerer → Erwerber> — <Datum>

I.    Geschäft                     <Kauf / Schenkung / Treuhand / Erbfall> | Anteile Nr. <…>, Nennbetrag <…>
II.   Form § 15 Abs. 3, 4          Verpflichtung und Abtretung beurkundet? [✅ / ❌]
                                   Nebenabreden in der Urkunde? [✅ / ⚠️]
III.  Vinkulierung § 15 Abs. 5     [keine / Zustimmung von <…> — Stand: <…>]
      Vorkauf / Mitveräußerung     <…>
IV.   Gesellschafterliste §§ 16, 40
      Veräußerer legitimiert?      [✅ / ⚠️ Kette lückenhaft]
      Widerspruch zugeordnet?      [nein / ja]
      Einreichung neue Liste       durch Notar nach Wirksamwerden: <…>
V.    Gutgläubiger Erwerb          [nicht nötig / möglich / ausgeschlossen weil <…>]
VI.   Einlagen / Haftung § 16 Abs. 2   [voll eingezahlt / Rückstand <…>]
VII.  Steuern / Nebenfolgen        § 17 EStG | § 8c KStG | § 1 Abs. 3 GrEStG | § 1365 BGB
VIII. Folgepflichten               Transparenzregister | Gesellschafterbeschlüsse | Banken (KYC)
```

## Risiken / typische Fehler

- **Formmangel** bei Vorvertrag, Option, Treuhand oder Nebenabrede → Verpflichtung nichtig; Heilung erst mit beurkundeter Abtretung.
- **Vinkulierung übersehen** → Abtretung schwebend unwirksam, Erwerber nicht Gesellschafter.
- **Gesellschafterliste** nicht oder falsch eingereicht → Erwerber kann gegenüber der GmbH keine Rechte ausüben; Haftung der Geschäftsführer.
- **Gutglaubensschutz überschätzt:** Drei-Jahres-Frist, Widerspruch und Lastenfreiheit nicht beachtet.
- **Rückständige Einlagen** übersehen → Erwerber haftet mit (§ 16 Abs. 2).
- **Verlustvorträge** gehen durch die Übertragung unter (§ 8c KStG) oder Grunderwerbsteuer fällt an.
- **Video-Beurkundung der Abtretung** angenommen, bevor die Ausweitung verkündet ist.

## Quellen

### Statute

- [§ 15 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__15.html), [§ 16 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__16.html), [§ 40 GmbHG](https://www.gesetze-im-internet.de/gmbhg/__40.html)
- [§ 1365 BGB](https://www.gesetze-im-internet.de/bgb/__1365.html)
- [§ 17 EStG](https://www.gesetze-im-internet.de/estg/__17.html), [§ 8c KStG](https://www.gesetze-im-internet.de/kstg_1977/__8c.html), [§ 1 GrEStG](https://www.gesetze-im-internet.de/grestg_1983/__1.html)
- [§ 20 GwG](https://www.gesetze-im-internet.de/gwg_2017/__20.html)

### Gesetzgebung (Entwurf)

- BT-Drs. 21/4782 (Regierungsentwurf), BT-Drs. 21/8596 (Beschlussempfehlung vom 14.10.2026: Video-Beurkundung von Anteilsabtretungen), [dserver.bundestag.de](https://dserver.bundestag.de/btd/21/085/2108596.pdf)

### Rechtsprechung (verifiziert über dejure.org, Stand 12/2026)

- BGH, Beschl. v. 20.09.2011 – II ZB 17/10, BGHZ 191, 84 (kein gutgläubiger Zwischenerwerb bei aufschiebend bedingter Abtretung) ([dejure.org](https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=BGH&Datum=20.09.2011&Aktenzeichen=II%20ZB%2017/10))
