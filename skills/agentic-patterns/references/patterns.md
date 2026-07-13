# Agentic, Workflow, and Orchestration Patterns — full pattern entries

## Workflow Pattern

**Description:** Structure a task as stages, inputs, actions, and outputs.

**Use When:** Use for repeatable business, research, or technical processes.

**AI Instruction:** Define phases, roles, decision points, and deliverables.

**Prompt Template:**

```text
Design a workflow for [task] with inputs, steps, outputs, and checkpoints.
```

**Example Prompt:**

```text
Design a workflow for program review data validation.
```

## Prompt Chaining Pattern

**Description:** Use one prompt's output as the next prompt's input.

**Use When:** Use for complex tasks that require staged processing.

**AI Instruction:** Break the task into linked prompts with explicit handoffs.

**Prompt Template:**

```text
Step 1 produces [output]. Step 2 uses it to [task].
```

**Example Prompt:**

```text
First extract themes, then cluster them, then write a summary.
```

## Pipeline Pattern

**Description:** Design a repeatable multi-step AI process.

**Use When:** Use for automation, research, media tagging, and data workflows.

**AI Instruction:** Define end-to-end stages, inputs, tools, validation, and outputs.

**Prompt Template:**

```text
Create an AI pipeline for [workflow].
```

**Example Prompt:**

```text
Create a pipeline for scanning photos, assigning tags, and exporting CSVs.
```

## Multi-Agent Pattern

**Description:** Assign multiple expert roles to solve a task.

**Use When:** Use for interdisciplinary review and complex design.

**AI Instruction:** Give each agent a defined role and synthesize their outputs.

**Prompt Template:**

```text
Use agents with roles [roles] to analyze [task], then synthesize.
```

**Example Prompt:**

```text
Use a data scientist, instructional designer, and privacy officer to review this AI plan.
```

## Agent Role Separation Pattern

**Description:** Give each agent a distinct responsibility.

**Use When:** Use when one agent should not perform all tasks.

**AI Instruction:** Separate planning, research, drafting, review, and validation roles.

**Prompt Template:**

```text
Define agents with responsibilities, inputs, outputs, and constraints.
```

**Example Prompt:**

```text
Define separate agents for image analysis, tag validation, and CSV export.
```

## Planner-Executor Pattern

**Description:** One agent plans while another executes.

**Use When:** Use for complex tasks requiring strategy and implementation.

**AI Instruction:** Create a plan first, then execute according to the plan.

**Prompt Template:**

```text
Planner: create the plan. Executor: complete the steps. Reviewer: verify quality.
```

**Example Prompt:**

```text
Use planner-executor-reviewer roles to build a grant narrative section.
```

## Researcher-Writer-Editor Pattern

**Description:** Separate evidence gathering, drafting, and revision.

**Use When:** Use for academic, policy, and report writing.

**AI Instruction:** Assign research, synthesis, drafting, and editing stages.

**Prompt Template:**

```text
Researcher gathers evidence, writer drafts, editor revises.
```

**Example Prompt:**

```text
Use researcher-writer-editor workflow for a paper on AI fluency.
```

## Reviewer-Agent Pattern

**Description:** Add an independent review stage.

**Use When:** Use to improve quality and reduce errors.

**AI Instruction:** Have a reviewer agent evaluate outputs against criteria.

**Prompt Template:**

```text
After drafting, have a reviewer agent check [criteria].
```

**Example Prompt:**

```text
After generating tags, have a reviewer agent flag low-confidence tags.
```

## Human-in-the-Loop Pattern

**Description:** Build in human approval or oversight.

**Use When:** Use for high-stakes, sensitive, or judgment-heavy tasks.

**AI Instruction:** Define where a human must review, approve, or correct output.

**Prompt Template:**

```text
Identify human review points for [workflow].
```

**Example Prompt:**

```text
Require human approval before publishing AI-generated student advice.
```

## Tool-Use Pattern

**Description:** Direct AI to use external tools where appropriate.

**Use When:** Use for current data, files, calculations, code execution, retrieval, and integration.

**AI Instruction:** Specify which tools to use and when tool output is authoritative.

**Prompt Template:**

```text
Use [tool/source] to complete [task], then synthesize results.
```

**Example Prompt:**

```text
Use uploaded files to summarize the grant narrative.
```

## Retrieval-Augmented Generation Pattern

**Description:** Require AI to retrieve source material before answering.

**Use When:** Use for knowledge bases, documents, research, and current information.

**AI Instruction:** Search or retrieve first, then answer grounded in retrieved sources.

**Prompt Template:**

```text
Retrieve relevant sources from [repository], then answer with citations.
```

**Example Prompt:**

```text
Retrieve institutional policy documents before drafting the compliance summary.
```

## Memory Refresh Pattern

**Description:** Provide prior context before continuing a task.

**Use When:** Use for long-running projects, recurring workflows, and document revisions.

**AI Instruction:** Restate prior decisions, constraints, and current version before proceeding.

**Prompt Template:**

```text
Use this prior context before continuing: [memory/context].
```

**Example Prompt:**

```text
Use the prior design assumptions from your internal planning tool before revising Section D.
```

## State Tracking Pattern

**Description:** Maintain task status, decisions, and unresolved issues.

**Use When:** Use for project management and multi-turn workflows.

**AI Instruction:** Track completed items, open questions, decisions, and next steps.

**Prompt Template:**

```text
Create a state tracker with completed, pending, decisions, and risks.
```

**Example Prompt:**

```text
Track open items from this grant review session.
```

## Task Handoff Pattern

**Description:** Convert output into instructions for another agent or person.

**Use When:** Use for delegation, agent systems, and project management.

**AI Instruction:** Write clear handoff instructions with inputs, outputs, standards, and constraints.

**Prompt Template:**

```text
Create a task handoff for [person/agent] to complete [task].
```

**Example Prompt:**

```text
Create handoff instructions for an AI app to write the literature review.
```

## Agent Skill Pattern

**Description:** Define reusable capabilities an AI agent should have.

**Use When:** Use for building agentic systems and skill libraries.

**AI Instruction:** Describe skill purpose, inputs, procedures, outputs, and guardrails.

**Prompt Template:**

```text
Create a skill definition for [capability].
```

**Example Prompt:**

```text
Create a skill for validating AI-generated photo tags.
```

## Markdown Skill File Pattern

**Description:** Document agent behavior in reusable markdown instruction files.

**Use When:** Use for agent configuration and repeatable workflows.

**AI Instruction:** Write structured markdown with role, purpose, process, inputs, outputs, and constraints.

**Prompt Template:**

```text
Create a markdown skill file for [agent/task].
```

**Example Prompt:**

```text
Create a markdown skill file for an academic citation reviewer.
```

## Orchestration Architecture Pattern

**Description:** Design how agents, tools, data, and workflows interact.

**Use When:** Use for complex AI systems and multi-agent applications.

**AI Instruction:** Map components, information flow, control flow, and validation layers.

**Prompt Template:**

```text
Design an orchestration architecture for [AI system].
```

**Example Prompt:**

```text
Design an orchestration architecture for a multimodal media tagging app.
```

## Framework Engineering Pattern

**Description:** Create a reusable conceptual or operational framework.

**Use When:** Use for research, strategy, governance, and training.

**AI Instruction:** Define dimensions, components, relationships, and use cases.

**Prompt Template:**

```text
Develop a framework for [concept/problem].
```

**Example Prompt:**

```text
Develop a framework for AI fluency in higher education.
```

## Boundary Prompt Pattern

**Description:** Define what the AI system may and may not do.

**Use When:** Use for safety, governance, scope control, and workflow reliability.

**AI Instruction:** Set behavioral, ethical, procedural, and domain boundaries.

**Prompt Template:**

```text
Create boundary instructions for [AI system].
```

**Example Prompt:**

```text
Create boundary instructions for an AI advising assistant.
```

## Governance Prompt Pattern

**Description:** Embed ethics, privacy, security, and compliance rules into AI behavior.

**Use When:** Use for institutional AI, regulated data, and student-facing tools.

**AI Instruction:** State governance principles, prohibited actions, escalation points, and audit requirements.

**Prompt Template:**

```text
Create governance instructions for [AI use case].
```

**Example Prompt:**

```text
Create governance instructions for AI use in student services.
```
