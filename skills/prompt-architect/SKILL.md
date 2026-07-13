---
name: prompt-architect
description: Meta-skill and router for a library of 200 AI prompt patterns across 10 families. Covers designing, structuring, and quality-checking prompts by combining patterns for framing, reasoning, evidence, writing, critique, planning, teaching, data, agentic workflows, and conceptual work. Use when writing or improving a prompt, choosing a prompt pattern or strategy, building prompts for agents or workflows, or reviewing prompt quality before use.
---

# Prompt Architect

This library treats prompt patterning as structured task design: a strong prompt reduces ambiguity, defines the target output, provides relevant context, and includes quality controls. The strongest prompts are usually combinations of patterns, not single-pattern prompts. This skill is the entry point — use it to choose pattern families, combine them with the master formula, and verify the result before use.

## Master prompt formula

```text
Act as a [role]. Complete the following task: [task].
Use this context: [context].
The audience is [audience].
Write in a [tone] tone.
Follow these constraints: [rules].
Return the answer in [format].
Before finalizing, verify that the response meets [quality criteria].
```

## Choosing pattern families

Use this quick guide when choosing patterns:

| Goal | Best Pattern Families |
|---|---|
| Explain something clearly | Teaching, audience, analogy, layered explanation — `teaching-patterns`, `writing-patterns` |
| Rewrite text | Transformation, tone, clarity, conciseness — `writing-patterns` |
| Make a decision | Decision support, scoring, tradeoff analysis — `planning-patterns` |
| Review quality | Rubric, critique, QA, compliance, gap analysis — `critique-patterns` |
| Ground in evidence | Evidence-grounded, citation, fact-checking — `evidence-patterns` |
| Build a system | Workflow, pipeline, multi-agent, governance — `agentic-patterns` |
| Create a theory or framework | Conceptual model, theory-building, taxonomy, maturity model — `conceptual-patterns` |
| Structure data | Extraction, classification, schema, table, data dictionary — `data-patterns` |

For task framing basics (roles, context, output format) start with `framing-patterns`; for analysis and step-by-step thinking use `reasoning-patterns`.

## Recommended combinations

**Academic Writing:** Role or Persona Pattern; Evidence-Grounded Pattern; Citation-Constrained Pattern; Literature Review Pattern; Critique-and-Revise Pattern; Verification Pattern.

**Administrative and Professional Writing:** Audience Targeting Pattern; Tone Control Pattern; Transformation Pattern; Conciseness Pattern; Clarity Enhancement Pattern; Output Format Constraint Pattern.

**Grant Writing and Program Planning:** Context Injection Pattern; Strategic Alignment Pattern; Theory of Change Pattern; Logic Model Pattern; Risk-Mitigation Pattern; Compliance Review Pattern.

**Data Science and Coding:** Direct Instruction Pattern; Stepwise Decomposition Pattern; Code Generation Pattern; Debugging Pattern; Test Case Generation Pattern; Verification Pattern.

**Teaching and Learning:** Audience Targeting Pattern; Layered Explanation Pattern; Explanation-Then-Example Pattern; Scaffolding Pattern; Practice Problem Pattern; Feedback Pattern.

**AI Agent Design:** Workflow Pattern; Prompt Chaining Pattern; Multi-Agent Pattern; Agent Role Separation Pattern; Tool-Use Pattern; Human-in-the-Loop Pattern; Governance Prompt Pattern.

## Quality control checklist

Before using a prompt, check whether it includes:

- A clear task
- A defined audience
- Necessary context
- Required output format
- Relevant constraints
- Evidence or source requirements
- Tone or style guidance
- Criteria for quality
- Verification or review step

## Library map

| Skill | Covers | Patterns |
|---|---|---|
| `framing-patterns` | Core Instruction and Framing Patterns | 20 |
| `reasoning-patterns` | Reasoning and Analysis Patterns | 20 |
| `evidence-patterns` | Evidence, Source, and Grounding Patterns | 20 |
| `writing-patterns` | Writing, Revision, and Communication Patterns | 20 |
| `critique-patterns` | Critique, Evaluation, and Quality Review Patterns | 20 |
| `planning-patterns` | Decision, Planning, and Strategy Patterns | 20 |
| `teaching-patterns` | Teaching, Learning, and Coaching Patterns | 20 |
| `data-patterns` | Data, Coding, and Structured Output Patterns | 20 |
| `agentic-patterns` | Agentic, Workflow, and Orchestration Patterns | 20 |
| `conceptual-patterns` | Advanced Conceptual and Generative Patterns | 20 |

Each family skill has a pattern index in its SKILL.md and full entries (Description, Use When, AI Instruction, Prompt Template, Example Prompt) in its references/patterns.md. When only this skill is installed, the tables above are still self-contained guidance.

## Workflow

1. State the task, audience, output format, and constraints.
2. Pick 1-3 pattern families from the selection guide above.
3. Open those skills' pattern indexes and pick specific patterns.
4. Assemble the prompt with the master prompt formula.
5. Verify the prompt against the quality control checklist before use.
