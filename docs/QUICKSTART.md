# Quickstart

## Claude Code

```text
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
```

Then just ask ("Prüf diese Kündigung …"): Claude loads the matching skill on its own. To call one
directly: `/arbeitsrecht:kuendigungs-pruefung`. Each area also installs three subagents
(`arbeitsrecht-researcher`, `-drafter`, `-reviewer`) that Claude starts when a task needs source
research in a clean context or an independent review.

The area names are the folder names under [`plugins/`](../plugins/).

## Gemini (Gems) and OpenAI (Custom GPTs)

```bash
git clone https://github.com/borghei/AI-Skills-German-Law.git
cd AI-Skills-German-Law
python3 scripts/route_provider.py --provider gemini --skill arbeitsrecht/skills/kuendigungs-pruefung
python3 scripts/route_provider.py --provider openai --skill arbeitsrecht/skills/kuendigungs-pruefung
```

This writes `plugins/arbeitsrecht/skills/kuendigungs-pruefung/providers/gemini.md` (and `openai.md`).
Copy the block between the `BEGIN … INSTRUCTIONS` and `END … INSTRUCTIONS` markers into a new Gem at
[gemini.google.com](https://gemini.google.com) or into the Configure tab of a GPT at
[chatgpt.com/gpts/editor](https://chatgpt.com/gpts/editor). `--area arbeitsrecht --out dist/openai`
renders a whole area at once.

## Any AI chat, no setup

Open a `SKILL.md` (on GitHub or via the [website](https://borghei.github.io/AI-Skills-German-Law/SKILLS/)),
copy everything below the frontmatter into a Claude.ai Project, a ChatGPT conversation or a Gem, then
describe the case.

## Before a real Mandat

1. Check the area in [VERIFICATION_STATUS.md](./VERIFICATION_STATUS.md). Most areas have no external
   verification pass yet; where one ran, about 10 % of case citations were wrong.
2. Verify every `[unverifiziert – prüfen]` citation you intend to use in Beck-Online, juris or openjur.
3. Route Mandatsdaten only through a § 203 StGB-compliant gateway
   ([references/gateway-setup.md](./references/gateway-setup.md)); redact first with
   `python3 scripts/pii_redact.py --in mandat.txt --out mandat-redacted.txt`.

## Useful commands

```bash
python3 scripts/validate.py                       # structure and authoring standard
python3 scripts/eval.py --area arbeitsrecht       # fact-pattern checks for one area
python3 -m scripts.legal_calc.cli frist --ereignis 15.01.2026 --menge 3 --einheit wochen --land BY
python3 scripts/orchestrate.py --list-chains      # multi-skill workflows
```

Calculators: [references/rechner.md](./references/rechner.md). Contributing: [CONTRIBUTING.md](../CONTRIBUTING.md).
