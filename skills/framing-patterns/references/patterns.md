# Core Instruction and Framing Patterns — full pattern entries

## Direct Instruction Pattern

**Description:** Give the AI a plain, explicit task command with minimal framing.

**Use When:** Use when the task is simple, bounded, and does not require heavy reasoning or specialized context.

**AI Instruction:** Clearly state the action, topic, audience, and desired format. Do not make the model infer the core task.

**Prompt Template:**

```text
Explain/summarize/rewrite/analyze [topic or text] for [audience] in [format].
```

**Example Prompt:**

```text
Explain regression to undergraduate business students in two concise paragraphs.
```

## Role or Persona Pattern

**Description:** Assign the AI a professional, disciplinary, or functional role.

**Use When:** Use when domain perspective, vocabulary, or standards matter.

**AI Instruction:** Tell the AI what role to assume and which professional standards to apply.

**Prompt Template:**

```text
Act as a [role]. Complete [task] using the standards of [field/context].
```

**Example Prompt:**

```text
Act as a cybersecurity professor and explain zero trust architecture for first-year students.
```

## Audience Targeting Pattern

**Description:** Specify the intended reader or learner.

**Use When:** Use when the answer must fit a specific knowledge level, role, or stakeholder group.

**AI Instruction:** Identify the audience and calibrate vocabulary, depth, assumptions, and examples accordingly.

**Prompt Template:**

```text
Explain [topic] for [audience] at [level of complexity].
```

**Example Prompt:**

```text
Explain neural networks for first-year college students with no coding background.
```

## Output Format Constraint Pattern

**Description:** Require a specific output structure such as a table, memo, checklist, JSON, CSV, or bullets.

**Use When:** Use when consistency, reuse, automation, or readability matters.

**AI Instruction:** Define the exact format and fields before generating the answer.

**Prompt Template:**

```text
Return the answer as [format] with [sections/columns/fields].
```

**Example Prompt:**

```text
Return the comparison as a table with columns for method, purpose, strengths, weaknesses, and best use case.
```

## Tone Control Pattern

**Description:** Define how the response should sound.

**Use When:** Use for emails, announcements, executive communication, scholarly writing, feedback, and sensitive topics.

**AI Instruction:** Specify tone attributes such as professional, concise, warm, firm, neutral, scholarly, or supportive.

**Prompt Template:**

```text
Write in a [tone] tone for [context].
```

**Example Prompt:**

```text
Rewrite this in a professional but reassuring tone.
```

## Length Bounding Pattern

**Description:** Set word, sentence, paragraph, page, or bullet limits.

**Use When:** Use when the response must fit a defined space or communication format.

**AI Instruction:** State the exact length constraint and whether the response should be concise or detailed.

**Prompt Template:**

```text
Write [number] words/sentences/paragraphs/bullets about [topic].
```

**Example Prompt:**

```text
Summarize this report in five bullets, each under 20 words.
```

## Context Injection Pattern

**Description:** Provide relevant background information that should shape the response.

**Use When:** Use when generic answers are not sufficient.

**AI Instruction:** Give the AI the local, organizational, project, or document context it must use.

**Prompt Template:**

```text
Using the following context, complete [task]: [context].
```

**Example Prompt:**

```text
Using the following college mission and enrollment trends, draft three planning priorities.
```

## Delimited Context Pattern

**Description:** Place source material inside clear boundaries such as quotes, brackets, tags, or code blocks.

**Use When:** Use when the AI must distinguish source text from instructions.

**AI Instruction:** Mark the evidence clearly and tell the AI whether it may use outside information.

**Prompt Template:**

````text
Use only the text inside the following delimiters: ```[text]```.
````

**Example Prompt:**

```text
Using only the text in the brackets, identify the main claim and supporting evidence.
```

## Few-Shot Example Pattern

**Description:** Show examples of the desired input-output behavior.

**Use When:** Use for classification, tagging, style imitation, extraction, and repeated workflows.

**AI Instruction:** Provide two to five high-quality examples, then ask the AI to apply the same pattern.

**Prompt Template:**

```text
Example input: [input]. Example output: [output]. Now process this: [new input].
```

**Example Prompt:**

```text
Classify these comments using the examples below as the model.
```

## Zero-Shot Pattern

**Description:** Ask the AI to complete a task without examples.

**Use When:** Use for common tasks where instructions are sufficient.

**AI Instruction:** State the task clearly and rely on the model's general capabilities.

**Prompt Template:**

```text
Complete [task] for [topic/text].
```

**Example Prompt:**

```text
Identify the central thesis of this paragraph.
```

## Instruction Hierarchy Pattern

**Description:** Separate primary requirements from secondary preferences.

**Use When:** Use when some instructions matter more than others.

**AI Instruction:** Rank instructions by priority so the AI knows what not to sacrifice.

**Prompt Template:**

```text
Primary requirement: [must do]. Secondary preferences: [nice to have].
```

**Example Prompt:**

```text
Primary requirement: preserve meaning. Secondary preferences: make it concise and warmer.
```

## Primary Objective Pattern

**Description:** State the single most important goal of the response.

**Use When:** Use when a task could be optimized in several directions.

**AI Instruction:** Name the main objective before adding constraints.

**Prompt Template:**

```text
The primary objective is to [goal]. All other choices should support that goal.
```

**Example Prompt:**

```text
The primary objective is to make this announcement clear and non-defensive.
```

## Task Boundary Pattern

**Description:** Define what the task includes and excludes.

**Use When:** Use when scope creep or unwanted additions are likely.

**AI Instruction:** Specify the task boundary, exclusions, and allowed assumptions.

**Prompt Template:**

```text
Include [A, B, C]. Exclude [X, Y, Z].
```

**Example Prompt:**

```text
Review only Sections A through C. Do not review the budget or appendices.
```

## Success Criteria Pattern

**Description:** Define what a successful output must accomplish.

**Use When:** Use when quality needs to be evaluated against explicit standards.

**AI Instruction:** Give measurable or observable criteria before the AI drafts the response.

**Prompt Template:**

```text
A successful answer must [criteria].
```

**Example Prompt:**

```text
A successful response must identify risks, propose mitigations, and be under 300 words.
```

## Audience Knowledge Calibration Pattern

**Description:** Tell the AI what the audience already knows or does not know.

**Use When:** Use when the same audience has uneven expertise.

**AI Instruction:** Define prior knowledge, misconceptions, and what needs explanation.

**Prompt Template:**

```text
Assume the audience knows [X] but not [Y].
```

**Example Prompt:**

```text
Assume faculty understand assessment, but not predictive analytics.
```

## Reading-Level Pattern

**Description:** Specify grade level, technical depth, or literacy level.

**Use When:** Use for instructional, public-facing, or accessibility-focused content.

**AI Instruction:** Tell the AI the target reading level and whether to simplify terminology.

**Prompt Template:**

```text
Write at a [grade/technical] level and define specialized terms.
```

**Example Prompt:**

```text
Explain this at an eighth-grade reading level without losing accuracy.
```

## Disciplinary Lens Pattern

**Description:** Frame the answer through a specific field or discipline.

**Use When:** Use when analysis changes depending on disciplinary assumptions.

**AI Instruction:** Tell the AI which disciplinary concepts and standards to foreground.

**Prompt Template:**

```text
Analyze [topic] through a [discipline] lens.
```

**Example Prompt:**

```text
Analyze shadow data through a socio-technical higher education governance lens.
```

## Institutional Voice Pattern

**Description:** Align writing with an organization's mission, terminology, and style.

**Use When:** Use for college, agency, nonprofit, or company communications.

**AI Instruction:** Provide the institution's preferred language and ask the AI to match it.

**Prompt Template:**

```text
Write in the voice of [institution], emphasizing [values/terms].
```

**Example Prompt:**

```text
Rewrite this in your institution's voice, emphasizing equity, access, and innovation.
```

## Stakeholder Perspective Pattern

**Description:** Frame the response from the perspective of a stakeholder group.

**Use When:** Use for policy, planning, change management, and communication strategy.

**AI Instruction:** Identify the stakeholder and the concerns that matter most to them.

**Prompt Template:**

```text
Respond from the perspective of [stakeholder], focusing on [concerns].
```

**Example Prompt:**

```text
Evaluate this plan from the perspective of faculty concerned about workload.
```

## Intent Clarification Pattern

**Description:** Identify the likely purpose behind a user request before answering.

**Use When:** Use when the prompt is ambiguous but likely has an underlying goal.

**AI Instruction:** Infer the user intent, state the assumption briefly, then answer accordingly.

**Prompt Template:**

```text
Assuming the goal is [intent], provide [output].
```

**Example Prompt:**

```text
Assuming the goal is grant alignment, review this section for logic and compliance.
```
