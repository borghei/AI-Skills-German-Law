# Authoring standard

How a skill and an agent look in this repo. `python3 scripts/validate.py` enforces every rule
marked **(checked)**. Citation rules live in [CONVENTIONS.md](./CONVENTIONS.md).

Why this matters: Claude Code keeps every installed skill's `description` in context all the time,
and it decides on that line alone whether to load the skill or hand work to an agent. A long
description costs tokens in every session. A vague one means the skill never fires.

## Skill

```
plugins/<area>/skills/<skill>/
├── SKILL.md     # the skill
└── test.md      # fact pattern + assertions for scripts/eval.py
```

### Frontmatter

```yaml
---
name: kuendigungs-pruefung
description: "Prüft eine ordentliche oder fristlose Kündigung auf Wirksamkeit: KSchG, § 102 BetrVG, §§ 622, 626 BGB, Sonderkündigungsschutz. Use when eine Kündigung geplant ist oder eine erhaltene Kündigung auf Klagechancen geprüft werden soll."
language: de
agents:            # only when the area has agents/
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---
```

- `name` equals the folder name, kebab-case **(checked)**.
- `description` is **at most 300 characters** **(checked)** and follows the two-part form
  `<what it delivers, with the 1–3 norms that identify it>. Use when <trigger in the user's words>.`
  **(checked: contains "Use when")**. German content, English "Use when" as the fixed separator.
  No feature lists, no "Rechtsstand" line, no cross-references to other skills. Those go in the body.

### Body

Sections, in this order:

1. `# /<area>:<skill>`
2. `## Zweck`: two to four sentences on what the skill catches that a lawyer would otherwise miss.
   Keep the `> **Rechtsstand: …**` blockquote if there is one.
3. `## Zuerst klären` **(checked)**: the clarify-first gate, below.
4. `## Ablauf`: the substantive workflow (Prüfungsschritte, tables, checklists).
5. `## Ausgabeformat`: the exact shape of the deliverable.
6. `## Risiken / typische Fehler`
7. `## Quellen`

Optional sections (`## Deterministische Berechnung`, `## Beispiel …`, `## Formulierungshilfe …`) sit
between `Ablauf` and `Risiken`.

There is **no** `## Sub-Agent-Architektur` section **(checked)**. Claude Code finds the area's
agents through their own descriptions, so repeating them in 300 skills only cost tokens.

### The clarify-first gate

```markdown
## Zuerst klären

<Ein Satz: was das Ergebnis am stärksten bestimmt.> Fehlt eine dieser Angaben und würde sie das
Ergebnis ändern, frag gezielt nach. Sonst nimm einen vertretbaren Standard an und nenne ihn.

- **<Angabe>:** <warum sie das Ergebnis ändert>.
- **<Angabe>:** <warum>.
- **<Angabe>:** <warum>.

Hilfreich, aber nicht entscheidend: <restliche Unterlagen, eine Zeile>.

Wer sofort ein Ergebnis will, bekommt es, mit den Annahmen vorweg.
```

Two to four inputs, each with its reason. Rules with reasons, not a questionnaire: current models
follow intent well and over-follow rigid scripts, so no checkboxes, no capitals, no "IMMER/NIEMALS"
unless the law itself is that absolute (a Frist, a Formerfordernis).

### Writing for current models

- Say a thing once. Do not restate the description in the body.
- Keep emphasis for legal blockers (🔴), not for style.
- Keep every norm, Aktenzeichen, Frist and verification marker exactly as it is. The eval matches
  `test.md` assertions as literal substrings of SKILL.md.
- At most 300 lines. Long reference material belongs in a table, not in prose.

## Agent

Each area ships three subagents in `plugins/<area>/agents/`: `researcher.md`, `drafter.md`,
`reviewer.md`. The skill drafts in the main conversation. An agent is worth starting when work
benefits from a clean context: source research that would flood the thread, a long deliverable, or
a review that should not be anchored on the draft.

```yaml
---
name: arbeitsrecht-researcher
description: "Sucht und verifiziert Normen, BAG-Rechtsprechung und Kommentarstellen zu arbeitsrechtlichen Fragen. Use proactively before drafting a Kündigung, Aufhebungsvertrag or Klage, when sources must be checked."
tools: Read, Grep, Glob, WebFetch, WebSearch
---
```

- `name` is `<area>-<role>` **(checked)**; the file name is the role.
- `description` is at most 300 characters and contains "Use when" or "Use proactively" **(checked)**.
- `tools` is a comma-separated string **(checked)**. Researcher: `Read, Grep, Glob, WebFetch, WebSearch`.
  Drafter: `Read, Grep, Glob, Write`. Reviewer: `Read, Grep, Glob, WebFetch`. Never `Agent` or `Task`.
- No `model` field: the agent runs on the user's model **(checked: no `model: opus`)**.
- No other keys. Claude Code ignores them, so they only mislead.

Body, at most 900 words **(checked)**:

```markdown
Du bist <Rolle> für <Rechtsgebiet>. <Ein Satz zur Aufgabe.> Du erfindest keine Aktenzeichen,
Fundstellen oder Zahlen.

## Eingaben
Was du brauchst. Fehlt etwas Entscheidendes, antworte nur mit der Liste dessen, was fehlt.

## Vorgehen
Nummerierte Schritte. Die Normen des Gebiets und der Rechtsstand stehen hier als kurze Tabelle.

## Prüfen
Was vor der Antwort kontrolliert wird.

## Ausgabe
Die genaue Form der Antwort.

## Nicht deine Aufgabe
Was die anderen Rollen übernehmen.
```

Paths inside an agent never leave the plugin folder: an installed plugin is copied on its own, so
`../../docs/...` does not exist there. Link the repo on GitHub instead.
