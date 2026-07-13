# Design: prompt-patterns — an Agent Skills library of prompt patterning strategies

Date: 2026-07-12
Status: Approved (owner delegated design decisions; built autonomously)

## Purpose

Package the consolidated "AI Prompt Patterning Strategies" reference (200 patterns,
10 families, plus a master formula, combination recipes, and a quality-control
checklist) as an installable, open-source library that both humans and AI agents can
use inside their own tools.

## Consumers

1. **Claude Code users** — install as a plugin (two commands) or copy skills into
   `~/.claude/skills/` or a project's `.claude/skills/`.
2. **Users of any Agent Skills-compatible tool** (Claude.ai / Claude desktop, GitHub
   Copilot CLI, Codex, Gemini CLI, and other adopters of the open spec) — copy the
   skill folders.
3. **Humans in any AI chat tool** — browse the markdown on GitHub, copy a template.

## Key decisions

| Decision | Choice | Alternatives rejected |
|---|---|---|
| Distribution format | Open Agent Skills standard (`SKILL.md` + `references/`) | Custom prompt-library format (no tool integration); single mega-file (no progressive disclosure) |
| Skill granularity | One skill per pattern family (10) + one meta routing skill | One skill per pattern (200 skills pollutes agents' skill lists); one skill for everything (blows context budgets) |
| Packaging | Claude Code plugin + self-hosted marketplace manifest in the same repo | Separate marketplace repo (needless second repo) |
| Source fidelity | Pattern content preserved faithfully; employer-specific proper nouns genericized for public release; original file kept verbatim at `docs/source-reference.md` | Verbatim examples (leaks institution-specific context into a general-purpose library) |
| License | MIT | CC-BY (fine for prose, but MIT is simpler for users embedding content in tools) |
| Quality gate | `scripts/validate.py` (stdlib-only) + GitHub Actions CI | No validation (index/content drift over time) |

## Skill map

| Skill | Source section | Patterns |
|---|---|---|
| `prompt-architect` (meta/router) | Intro, master formula, combinations, QC checklist, selection guide | — |
| `framing-patterns` | A. Core Instruction and Framing | 20 |
| `reasoning-patterns` | B. Reasoning and Analysis | 20 |
| `evidence-patterns` | C. Evidence, Source, and Grounding | 20 |
| `writing-patterns` | D. Writing, Revision, and Communication | 20 |
| `critique-patterns` | E. Critique, Evaluation, and Quality Review | 20 |
| `planning-patterns` | F. Decision, Planning, and Strategy | 20 |
| `teaching-patterns` | G. Teaching, Learning, and Coaching | 20 |
| `data-patterns` | H. Data, Coding, and Structured Output | 20 |
| `agentic-patterns` | I. Agentic, Workflow, and Orchestration | 20 |
| `conceptual-patterns` | J. Advanced Conceptual and Generative | 20 |

## Per-skill structure

```
skills/<name>/
├── SKILL.md              # frontmatter (name, description) + overview +
│                         # pattern index table (routing) + how-to-apply
└── references/
    └── patterns.md       # full entries: Description / Use When /
                          # AI Instruction / Prompt Template / Example Prompt
```

`SKILL.md` stays small (index + guidance); full pattern entries load only when an
agent follows the reference — progressive disclosure keeps token cost low.

## Repo layout

```
prompt-patterns/
├── .claude-plugin/
│   ├── plugin.json           # Claude Code plugin manifest
│   └── marketplace.json      # self-hosted marketplace (install from this repo)
├── skills/                   # 11 skills (see map above)
├── docs/
│   ├── DESIGN.md             # this file
│   ├── PATTERN_INDEX.md      # generated index of all 200 patterns
│   └── source-reference.md   # original consolidated reference, verbatim
├── scripts/validate.py       # structure/fidelity validation + index generation
├── .github/workflows/validate.yml
├── README.md, CONTRIBUTING.md, CHANGELOG.md, LICENSE, CLAUDE.md
```

## Build plan

1. Scaffold repo, manifests, docs, validation (inline).
2. Author 11 skills with parallel agents, one per skill, each working from its
   source-section line range.
3. Independent verification pass per skill: all patterns present with all five
   fields, frontmatter valid, descriptions trigger well, no employer-specific
   proper nouns; fix inline.
4. Run `scripts/validate.py`, generate `docs/PATTERN_INDEX.md`, commit.
5. Owner publishes to GitHub (instructions in README + final report).
