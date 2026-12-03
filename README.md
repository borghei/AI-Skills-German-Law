<p align="center">
  <img src="assets/header.svg" alt="AI Skills, German Law" width="100%"/>
</p>

<h1 align="center">AI Skills, German Law</h1>
<p align="center"><b>345 skills that turn your AI assistant into a careful German-law associate: Kündigung, Mieterhöhung, Einspruch, AVV, KI-VO and the rest of daily Kanzlei and compliance work.</b></p>

<p align="center">
  <a href="https://github.com/borghei/AI-Skills-German-Law/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/borghei/AI-Skills-German-Law/validate.yml?branch=main&label=CI&logo=github" alt="CI"></a>
  <a href="https://github.com/borghei/AI-Skills-German-Law/tags"><img src="https://img.shields.io/github/v/tag/borghei/AI-Skills-German-Law?sort=semver&label=version&color=blue" alt="Version"></a>
  <img src="https://img.shields.io/badge/Areas-66-brightgreen.svg" alt="66 areas">
  <img src="https://img.shields.io/badge/Skills-345-success.svg" alt="345 skills">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0_OR_MIT-yellow.svg" alt="License"></a>
</p>

> **Not legal advice.** Every output is a draft for a licensed Rechtsanwalt, who keeps the professional duty under § 43a BRAO.
> Do not send Mandatsdaten to a model without a § 203 StGB-compliant gateway ([setup](docs/references/gateway-setup.md)).
> Check every case citation marked `[unverifiziert – prüfen]` in Beck-Online, juris or openjur before you rely on it.

## Add it to your assistant

| Where you work | How to add it |
|---|---|
| **Claude Code** | `/plugin marketplace add borghei/AI-Skills-German-Law`, then install an area: `/plugin install arbeitsrecht@ai-skills-german-law`. Skills load on their own when the question fits, or call one: `/arbeitsrecht:kuendigungs-pruefung`. |
| **Claude.ai, ChatGPT or Gemini** | Find the skill on the [website](https://borghei.github.io/AI-Skills-German-Law), open its `SKILL.md` and paste the body into a Project, Custom GPT or Gem. |
| **Gemini Gems / OpenAI from the repo** | `python3 scripts/route_provider.py --provider gemini --skill arbeitsrecht/skills/kuendigungs-pruefung` writes a ready instruction block (`--provider openai` for GPTs). |

More detail: [docs/QUICKSTART.md](docs/QUICKSTART.md).

## See one run

An HR lead writes:

> *"Wir wollen Frau K. aus dem Vertriebsinnendienst betriebsbedingt kündigen. Geht das?"*

`kuendigungs-pruefung` does not start drafting. It first asks what decides the result:

```text
Bevor ich prüfe, brauche ich drei Angaben:
- Wie viele Arbeitnehmer hat der Betrieb (§ 23 KSchG)? Davon hängt ab, ob das KSchG überhaupt gilt.
- Gibt es einen Betriebsrat? Ohne Anhörung nach § 102 BetrVG ist die Kündigung unwirksam.
- Ist Frau K. schwanger, in Elternzeit, schwerbehindert oder im Betriebsrat? Dann braucht es eine
  Zustimmung, bevor gekündigt wird.
```

With the answers (35 AN, kein BR, Frau K. seit sechs Jahren dabei, GdB 50) it returns a marked, sourced check:

```text
Gesamtbefund: 🔴 Nicht empfohlen ohne Zustimmung des Inklusionsamts

II.  Sonderkündigungsschutz   🔴 § 168 SGB IX: Zustimmung vor Ausspruch einholen
     https://www.gesetze-im-internet.de/sgb_9_2018/__168.html
IV.  Kündigungsgrund          🟡 Unternehmerentscheidung schriftlich festhalten
     BAG, Urt. v. 29.03.2007 – 2 AZR 31/06 [unverifiziert – prüfen]
VI.  Kündigungsfrist          § 622 Abs. 2 S. 1 Nr. 2 BGB: 2 Monate zum Monatsende

Offene Verifizierungen: BAG 2 AZR 31/06 in juris prüfen
```

Every norm links to gesetze-im-internet.de or EUR-Lex. Every case the model could not confirm says so.

## What's inside

66 areas, each a Claude Code plugin with its own skills and three subagents (researcher, drafter, reviewer).

**Everyday practice:** [Arbeitsrecht](plugins/arbeitsrecht/) · [Datenschutz](plugins/datenschutzrecht/) · [Vertrag](plugins/vertragsrecht/) · [Miete](plugins/mietrecht/) · [WEG](plugins/wohnungseigentumsrecht/) · [Gesellschaft](plugins/gesellschaftsrecht/) · [Straf](plugins/strafrecht/) · [Insolvenz](plugins/insolvenzrecht/) · [Prozess](plugins/prozessrecht/) · [Erbrecht](plugins/erbrecht/) · [Familie](plugins/familienrecht/) · [Betreuung](plugins/betreuungsrecht/)

**Fachanwaltschaften:** [IT-Recht](plugins/it-recht/) · [Bankrecht](plugins/bankrecht/) · [Gewerblicher Rechtsschutz](plugins/gewerblicher-rechtsschutz/) · [Steuerrecht](plugins/steuerrecht/) · [Verwaltungsrecht](plugins/verwaltungsrecht/)

**Public and general law:** [Europarecht](plugins/europarecht/) · [Verfassung](plugins/verfassungsrecht/) · [Sozial](plugins/sozialrecht/) · [Handel](plugins/handelsrecht/) · [Medizin](plugins/medizinrecht/) · [Versicherung](plugins/versicherungsrecht/) · [Bau](plugins/baurecht/) · [Verkehr](plugins/verkehrsrecht/) · [Urheber/Medien](plugins/urheber-medienrecht/) · [Sport](plugins/sportrecht/) · [Migration](plugins/migrationsrecht/) · [Agrar](plugins/agrarrecht/)

**High-volume mandates:** [Immobilien/Grundbuch](plugins/immobilien-grundbuchrecht/) · [Zwangsvollstreckung](plugins/zwangsvollstreckung/) · [RVG/Kosten](plugins/kostenrecht-rvg/) · [Wirtschafts-/Steuerstraf](plugins/wirtschafts-steuerstrafrecht/) · [M&A](plugins/m-a-transaktionsrecht/) · [Verein/Stiftung](plugins/vereins-stiftungs-gemeinnuetzigkeitsrecht/) · [Beamte/Disziplinar](plugins/beamten-disziplinarrecht/) · [Reise/Fluggast](plugins/reise-fluggastrecht/)

**EU and compliance:** [KI-VO](plugins/ki-vo-compliance/) · [KI-Governance](plugins/ki-governance/) · [CRA](plugins/cyber-resilience-act/) · [NIS2](plugins/nis2/) · [KRITIS](plugins/kritis-resilienz/) · [DORA](plugins/dora/) · [DSA/DMA](plugins/dsa-dma/) · [Data Act](plugins/datenwirtschaftsrecht/) · [HinSchG](plugins/hinweisgeberschutz/) · [LkSG](plugins/lieferkettengesetz/) · [CSRD](plugins/csrd/) · [BFSG](plugins/barrierefreiheit-bfsg/) · [Entgelttransparenz](plugins/entgelttransparenz-eu/) · [MiCAR](plugins/krypto-mikar/) · [GwG/AML](plugins/geldwaesche-aml-kyc/)

**Regulated industries and trade:** [Vergabe](plugins/vergaberecht/) · [Umwelt](plugins/umweltrecht/) · [Energie](plugins/energierecht/) · [Außenwirtschaft/Sanktionen](plugins/aussenwirtschaft-zoll-sanktionen/) · [Transport](plugins/transportrecht/) · [Produkt](plugins/produktrecht/) · [Gewerbe/Handwerk](plugins/gewerberecht/)

**Competition, IP and disputes:** [UWG](plugins/wettbewerbsrecht/) · [Kartell](plugins/kartellrecht/) · [Kapitalmarkt](plugins/kapitalmarktrecht/) · [Patent](plugins/patentrecht/) · [Anwaltl. Berufsrecht](plugins/berufsrecht-anwaltschaft/) · [Verbandsklage](plugins/verbandsklage-vdug/) · [Schiedsverfahren](plugins/schiedsverfahren-adr/)

[Every skill, with descriptions →](https://borghei.github.io/AI-Skills-German-Law/SKILLS/)

## How much you can rely on it

- **Statutes are linked, not paraphrased.** Every § points to gesetze-im-internet.de or EUR-Lex, one click to check.
- **Unchecked case law is marked.** A citation the model could not confirm carries `[unverifiziert – prüfen]`; invented ones are forbidden. Measured error rate where checked: about 10 % ([verification log](docs/VERIFICATION_LOG.md), [status by area](docs/VERIFICATION_STATUS.md)).
- **Every skill is tested.** `python3 scripts/eval.py` runs each skill against a fact pattern; a [promptfoo layer](evals/README.md) grades real model output. Deadlines, Verjährung and RVG fees come from [deterministic calculators](docs/references/rechner.md), not the model.

## Docs

[Website](https://borghei.github.io/AI-Skills-German-Law) · [Quickstart](docs/QUICKSTART.md) · [Authoring standard](docs/AUTHORING.md) · [Citation conventions](docs/CONVENTIONS.md) · [All docs](docs/README.md) · [Changelog](CHANGELOG.md)

## Contributing

The most useful contribution is one verified citation: replace an `[unverifiziert – prüfen]` marker with a Beck-Online, juris or openjur link. New skills follow [docs/AUTHORING.md](docs/AUTHORING.md). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

**Apache-2.0 OR MIT**, at your option ([LICENSE-APACHE](LICENSE-APACHE), [LICENSE-MIT](LICENSE-MIT), [NOTICE](NOTICE)).
