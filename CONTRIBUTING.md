# Contributing

Thank you for helping. The most useful contributions, in order:

1. **A verified citation.** Replace an `[unverifiziert – prüfen]` marker with the decision's
   Beck-Online, juris, openjur or court-website link, and put the link in the PR description.
2. **A test case.** An anonymised fact pattern in a skill's `test.md`. Never real Mandatsdaten.
3. **A correction.** Wrong norm, outdated Rechtsstand, broken link.
4. **A new skill or area.**

## Set up

```bash
gh repo fork borghei/AI-Skills-German-Law --clone
cd AI-Skills-German-Law
git checkout -b fix/<short-name>        # or feat/, verify/, docs/
```

## Write a skill

A skill is `plugins/<area>/skills/<skill>/SKILL.md` plus a `test.md`. Read
[docs/AUTHORING.md](docs/AUTHORING.md) first: it fixes the frontmatter (a description of at most 300
characters with "Use when"), the section order (`## Zuerst klären` before `## Ablauf`) and the agent
format. Citation rules are in [docs/CONVENTIONS.md](docs/CONVENTIONS.md) and
[docs/references/zitierweise.md](docs/references/zitierweise.md).

Never invent an Aktenzeichen or Fundstelle. If you are not sure a citation is right, mark it
`[unverifiziert – prüfen]`.

## Add an area

Copy an existing area such as `plugins/arbeitsrecht/` and register the new name in:

- `plugins/<area>/` (with `.claude-plugin/plugin.json`, `agents/`, `skills/`, `README.md`)
- `scripts/validate.py` → `AREAS`
- `scripts/eval.py` → `AREAS`
- `scripts/build_skills_json.py` → `DOMAINS_ORDER` and `DOMAIN_META`
- `.claude-plugin/marketplace.json` → a plugin entry
- `README.md` → the "What's inside" list

## Before you open a PR

```bash
python3 scripts/validate.py
python3 scripts/eval.py --skill <area>/skills/<skill>
python3 -m unittest scripts.tests_toolchain
```

Use conventional commits (`feat(arbeitsrecht): …`, `fix(mietrecht): …`, `verify(kuendigung): …`). In
the PR, say what changed, which norms it touches, and which citations you verified, with links.

## Conduct and license

Disagree with sources, not opinions ([Code of Conduct](CODE_OF_CONDUCT.md)). Contributions are
accepted under the project's dual license, **Apache-2.0 OR MIT**.
