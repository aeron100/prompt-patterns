---
name: agentic-patterns
description: Prompt patterns for agentic, workflow, and orchestration design — structuring multi-step AI processes, multi-agent systems, and governed automation. Use when designing workflows or pipelines, chaining prompts, assigning multi-agent roles (planner-executor, researcher-writer-editor, reviewer agents), adding human-in-the-loop checkpoints, directing tool use or retrieval-augmented generation, tracking state across turns, writing task handoffs or agent skill definitions, designing orchestration architectures, or setting boundary and governance rules for AI systems.
---

# Agentic, Workflow, and Orchestration Patterns

This family covers prompt patterns for building structured, multi-step, and multi-agent AI processes: defining workflows and pipelines, splitting work across specialized agent roles, grounding output in tools and retrieved sources, maintaining state and context over time, and constraining behavior with boundaries and governance. Reach for these patterns when a task is bigger than a single prompt — when it needs stages, roles, checkpoints, or rules of engagement.

## Pattern index

| Pattern | Use when |
|---------|----------|
| [Workflow](references/patterns.md#workflow-pattern) | Repeatable business, research, or technical processes |
| [Prompt Chaining](references/patterns.md#prompt-chaining-pattern) | Complex tasks that require staged processing |
| [Pipeline](references/patterns.md#pipeline-pattern) | Automation, research, media tagging, and data workflows |
| [Multi-Agent](references/patterns.md#multi-agent-pattern) | Interdisciplinary review and complex design |
| [Agent Role Separation](references/patterns.md#agent-role-separation-pattern) | One agent should not perform all tasks |
| [Planner-Executor](references/patterns.md#planner-executor-pattern) | Complex tasks requiring strategy and implementation |
| [Researcher-Writer-Editor](references/patterns.md#researcher-writer-editor-pattern) | Academic, policy, and report writing |
| [Reviewer-Agent](references/patterns.md#reviewer-agent-pattern) | Improving quality and reducing errors |
| [Human-in-the-Loop](references/patterns.md#human-in-the-loop-pattern) | High-stakes, sensitive, or judgment-heavy tasks |
| [Tool-Use](references/patterns.md#tool-use-pattern) | Current data, files, calculations, code execution, retrieval, and integration |
| [Retrieval-Augmented Generation](references/patterns.md#retrieval-augmented-generation-pattern) | Knowledge bases, documents, research, and current information |
| [Memory Refresh](references/patterns.md#memory-refresh-pattern) | Long-running projects, recurring workflows, and document revisions |
| [State Tracking](references/patterns.md#state-tracking-pattern) | Project management and multi-turn workflows |
| [Task Handoff](references/patterns.md#task-handoff-pattern) | Delegation, agent systems, and project management |
| [Agent Skill](references/patterns.md#agent-skill-pattern) | Building agentic systems and skill libraries |
| [Markdown Skill File](references/patterns.md#markdown-skill-file-pattern) | Agent configuration and repeatable workflows |
| [Orchestration Architecture](references/patterns.md#orchestration-architecture-pattern) | Complex AI systems and multi-agent applications |
| [Framework Engineering](references/patterns.md#framework-engineering-pattern) | Research, strategy, governance, and training |
| [Boundary Prompt](references/patterns.md#boundary-prompt-pattern) | Safety, governance, scope control, and workflow reliability |
| [Governance Prompt](references/patterns.md#governance-prompt-pattern) | Institutional AI, regulated data, and student-facing tools |

## How to apply

1. Scan the index above and pick 1-3 patterns that match your task; most agentic prompts pair a structural pattern (Workflow, Pipeline, Multi-Agent) with a control pattern (Reviewer-Agent, Human-in-the-Loop, Boundary Prompt).
2. Open the linked entry in [references/patterns.md](references/patterns.md) and follow its AI Instruction while adapting its Prompt Template to your specifics.
3. Keep the entry's Example Prompt nearby as a calibration point for scope and tone.
4. Strong prompts combine patterns across families — see the sibling skill `prompt-architect` for the master prompt formula, cross-family selection guide, and quality-control checklist.
5. For agent systems, layer in State Tracking, Task Handoff, and Governance Prompt patterns so behavior stays auditable across steps and sessions.
