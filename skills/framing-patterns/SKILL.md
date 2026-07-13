---
name: framing-patterns
description: Covers core instruction and framing patterns that define the task, audience, scope, and voice of a prompt before any advanced technique is applied. Use when writing or improving a prompt and you need to state the task plainly, assign a role or persona, target an audience, constrain output format or length, inject context, delimit source text, rank instructions, set task boundaries, or define success criteria. Includes patterns such as Direct Instruction, Role or Persona, Audience Targeting, Output Format Constraint, Delimited Context, Few-Shot Example, Instruction Hierarchy, and Success Criteria.
---
# Core Instruction and Framing Patterns

This family contains the foundational moves of prompt writing: stating the task explicitly, framing who is speaking and who is listening, bounding scope and length, supplying and delimiting context, and defining what a good answer looks like. Reach for these patterns first — nearly every strong prompt is built on two or three of them before any reasoning, workflow, or evaluation technique is layered on top.

## Pattern index

| Pattern | Use when |
|---|---|
| [Direct Instruction](references/patterns.md#direct-instruction-pattern) | The task is simple, bounded, and needs no heavy reasoning or specialized context |
| [Role or Persona](references/patterns.md#role-or-persona-pattern) | Domain perspective, vocabulary, or professional standards matter |
| [Audience Targeting](references/patterns.md#audience-targeting-pattern) | The answer must fit a specific knowledge level, role, or stakeholder group |
| [Output Format Constraint](references/patterns.md#output-format-constraint-pattern) | Consistency, reuse, automation, or readability matters |
| [Tone Control](references/patterns.md#tone-control-pattern) | Writing emails, announcements, executive or scholarly text, feedback, or sensitive topics |
| [Length Bounding](references/patterns.md#length-bounding-pattern) | The response must fit a defined space or communication format |
| [Context Injection](references/patterns.md#context-injection-pattern) | Generic answers are not sufficient |
| [Delimited Context](references/patterns.md#delimited-context-pattern) | The AI must distinguish source text from instructions |
| [Few-Shot Example](references/patterns.md#few-shot-example-pattern) | Classification, tagging, style imitation, extraction, or repeated workflows |
| [Zero-Shot](references/patterns.md#zero-shot-pattern) | Common tasks where instructions alone are sufficient |
| [Instruction Hierarchy](references/patterns.md#instruction-hierarchy-pattern) | Some instructions matter more than others |
| [Primary Objective](references/patterns.md#primary-objective-pattern) | A task could be optimized in several directions |
| [Task Boundary](references/patterns.md#task-boundary-pattern) | Scope creep or unwanted additions are likely |
| [Success Criteria](references/patterns.md#success-criteria-pattern) | Quality must be evaluated against explicit standards |
| [Audience Knowledge Calibration](references/patterns.md#audience-knowledge-calibration-pattern) | The same audience has uneven expertise |
| [Reading-Level](references/patterns.md#reading-level-pattern) | Instructional, public-facing, or accessibility-focused content |
| [Disciplinary Lens](references/patterns.md#disciplinary-lens-pattern) | Analysis changes depending on disciplinary assumptions |
| [Institutional Voice](references/patterns.md#institutional-voice-pattern) | College, agency, nonprofit, or company communications |
| [Stakeholder Perspective](references/patterns.md#stakeholder-perspective-pattern) | Policy, planning, change management, or communication strategy |
| [Intent Clarification](references/patterns.md#intent-clarification-pattern) | The prompt is ambiguous but likely has an underlying goal |

## How to apply

1. Scan the index and pick 1-3 patterns that match the task at hand.
2. Open each linked entry in [references/patterns.md](references/patterns.md) and follow its AI Instruction.
3. Adapt the entry's Prompt Template with the task's specifics; the Example Prompt shows a filled-in version.
4. Strong prompts combine patterns across families — e.g., a framing pattern plus a reasoning or verification pattern.
5. For the master prompt formula, cross-family selection guide, and quality-control checklist, see the sibling skill `prompt-architect`.
