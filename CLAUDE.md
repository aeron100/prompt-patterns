# CLAUDE.md

## Project

prompt-patterns — 200 AI prompt patterns packaged as Agent Skills (11 skills under
`skills/`), distributed as a Claude Code plugin and as plain markdown. See
`docs/DESIGN.md` for the architecture and decisions.

## Rules

- Every pattern entry keeps the five-field structure (Description, Use When,
  AI Instruction, Prompt Template, Example Prompt). Never drop or merge fields.
- `SKILL.md` files stay small (index + guidance); full entries live in
  `references/patterns.md`. A skill's frontmatter `name` must match its directory.
- Content is tool-agnostic and organization-neutral: no employer-, product-, or
  person-specific names in patterns or examples.
- After any content change: run `python3 scripts/validate.py --index` and commit the
  regenerated `docs/PATTERN_INDEX.md`. CI fails if validation or the index drifts.
- Keep `README.md` (skill table), `CHANGELOG.md`, and the `prompt-architect` library
  map in sync when skills are added, renamed, or resized.
- `docs/source-reference.md` is the verbatim original source — never edit it.
