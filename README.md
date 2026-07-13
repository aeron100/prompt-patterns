# prompt-patterns

**200 reusable AI prompt patterns, packaged as [Agent Skills](https://agentskills.io) you can hook into your AI tools.**

[![validate](https://github.com/aeron100/prompt-patterns/actions/workflows/validate.yml/badge.svg)](https://github.com/aeron100/prompt-patterns/actions/workflows/validate.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Prompt patterning is structured task design: a strong prompt states the task, audience, context, format, constraints, and quality criteria — and the strongest prompts *combine* patterns rather than relying on one. This library packages a complete pattern reference as eleven installable skills, so your AI assistant can pull in exactly the patterns a task needs, and so you can browse and copy them yourself.

## What's inside

| Skill | Covers | Patterns |
|---|---|---:|
| [`prompt-architect`](skills/prompt-architect/SKILL.md) | Entry point: master prompt formula, pattern selection guide, combination recipes, quality checklist | — |
| [`framing-patterns`](skills/framing-patterns/SKILL.md) | Core instruction and framing: roles, audience, format, tone, context, scope, success criteria | 20 |
| [`reasoning-patterns`](skills/reasoning-patterns/SKILL.md) | Reasoning and analysis: decomposition, root cause, hypotheses, tradeoffs, risk, systems thinking | 20 |
| [`evidence-patterns`](skills/evidence-patterns/SKILL.md) | Evidence and grounding: citations, source comparison, fact-checking, no-hallucination, audit trails | 20 |
| [`writing-patterns`](skills/writing-patterns/SKILL.md) | Writing and revision: transformation, summarization, tone, memos, emails, plain language | 20 |
| [`critique-patterns`](skills/critique-patterns/SKILL.md) | Critique and quality review: rubrics, red teaming, compliance, logic/coherence/completeness checks | 20 |
| [`planning-patterns`](skills/planning-patterns/SKILL.md) | Decisions, planning, strategy: prioritization, roadmaps, logic models, scenarios, decision memos | 20 |
| [`teaching-patterns`](skills/teaching-patterns/SKILL.md) | Teaching and coaching: Socratic prompting, scaffolding, worked examples, quizzes, feedback | 20 |
| [`data-patterns`](skills/data-patterns/SKILL.md) | Data, coding, structured output: extraction, classification, JSON/CSV schemas, code gen, debugging | 20 |
| [`agentic-patterns`](skills/agentic-patterns/SKILL.md) | Agents and orchestration: prompt chaining, multi-agent roles, RAG, human-in-the-loop, governance | 20 |
| [`conceptual-patterns`](skills/conceptual-patterns/SKILL.md) | Conceptual and generative: taxonomies, frameworks, theories, maturity models, ecosystems | 20 |

Every pattern entry has the same five fields: **Description**, **Use When**, **AI Instruction**, **Prompt Template**, and **Example Prompt**. Browse the full catalog in [docs/PATTERN_INDEX.md](docs/PATTERN_INDEX.md).

## Install

### Claude Code (plugin — recommended)

```
/plugin marketplace add aeron100/prompt-patterns
/plugin install prompt-patterns@prompt-patterns
```

Skills become available as `prompt-patterns:prompt-architect`, `prompt-patterns:reasoning-patterns`, etc. Claude invokes them automatically when a task matches, or you can ask for one by name.

### Claude Code (manual copy)

Copy any skill folder into `~/.claude/skills/` (personal) or `<project>/.claude/skills/` (per-project):

```bash
git clone https://github.com/aeron100/prompt-patterns.git
cp -r prompt-patterns/skills/* ~/.claude/skills/
```

### Claude.ai and Claude desktop

Zip a skill folder (the folder containing `SKILL.md`) and upload it under **Settings → Capabilities → Skills**.

### Other agents and tools

Skills follow the open [Agent Skills](https://agentskills.io) format (`SKILL.md` with `name`/`description` frontmatter + progressive-disclosure references), supported by a growing set of agent tools — GitHub Copilot CLI, Codex, Gemini CLI, and others. Point your tool's skills directory at the folders in [`skills/`](skills/).

No skills support at all? Everything is plain markdown — open any [`references/patterns.md`](skills/framing-patterns/references/patterns.md) and copy the template you need into ChatGPT, Gemini, or anywhere else.

## Use

Once installed, just work — your agent pulls in the right family when a task matches. Or steer it explicitly:

> Use the **prompt-architect** skill to design a prompt that turns my meeting notes into an executive briefing.

> Apply the **evidence-patterns** skill: review this draft and flag unsupported claims.

> Using **agentic-patterns**, design a researcher–writer–editor workflow for my literature review.

Each `SKILL.md` is a compact router (a pattern index table plus usage guidance); the full pattern entries live in `references/patterns.md` and are loaded only when needed, keeping context cost low.

## Combining patterns

The heart of the method is the master prompt formula (see `prompt-architect`):

```text
Act as a [role]. Complete the following task: [task].
Use this context: [context].
The audience is [audience].
Write in a [tone] tone.
Follow these constraints: [rules].
Return the answer in [format].
Before finalizing, verify that the response meets [quality criteria].
```

`prompt-architect` also carries ready-made combination recipes (academic writing, professional communication, grant planning, data science, teaching, and AI agent design) and a pre-flight quality checklist.

## Repository layout

```
skills/                  # 11 Agent Skills (SKILL.md + references/patterns.md)
docs/PATTERN_INDEX.md    # generated index of all 200 patterns
docs/source-reference.md # the original consolidated reference, verbatim
docs/DESIGN.md           # project design decisions
scripts/validate.py      # structure validation + index generation (stdlib only)
.claude-plugin/          # Claude Code plugin + marketplace manifests
```

## Contributing

Additions and corrections welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Every pattern keeps the same five-field structure, and `python3 scripts/validate.py` must pass (CI enforces it).

## License

[MIT](LICENSE) © Aeron Zentner
