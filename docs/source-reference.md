# AI Prompt Patterning Strategies: Complete Instruction Reference

## Purpose

This Markdown file provides a consolidated set of AI instructions for applying prompt patterning strategies. Each pattern is written as a reusable instruction guide that can be used by a human prompt designer, an AI research assistant, an instructional designer, a software development agent, or a multi-agent system.

## How to Use This File

Use this file as a reference library. When designing a prompt, select one or more patterns based on the task. Most high-quality prompts combine several patterns, such as:

- Role or Persona Pattern
- Context Injection Pattern
- Output Format Constraint Pattern
- Evidence-Grounded Pattern
- Verification Pattern

## Recommended Master Prompt Formula

```text
Act as a [role]. Complete the following task: [task].
Use this context: [context].
The audience is [audience].
Write in a [tone] tone.
Follow these constraints: [rules].
Return the answer in [format].
Before finalizing, verify that the response meets [quality criteria].
```

## Pattern Entry Structure

Each entry includes:

- **Description:** What the pattern does.
- **Use When:** The best situation for the pattern.
- **AI Instruction:** How to tell the AI to apply the pattern.
- **Prompt Template:** A reusable prompt structure.
- **Example Prompt:** A concrete example.

---



# A. Core Instruction and Framing Patterns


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

```text
Use only the text inside the following delimiters: ```[text]```.
```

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
Rewrite this in Coastline College's voice, emphasizing equity, access, and innovation.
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


# B. Reasoning and Analysis Patterns


## Stepwise Decomposition Pattern

**Description:** Break complex work into ordered steps.

**Use When:** Use for planning, analysis, research design, troubleshooting, and review.

**AI Instruction:** Force the AI to complete subtasks in sequence instead of producing a blended answer.

**Prompt Template:**

```text
Complete this in steps: 1. [step], 2. [step], 3. [step].
```

**Example Prompt:**

```text
Review this proposal by identifying strengths, weaknesses, and revision priorities.
```


## Chain-of-Thought Request Pattern

**Description:** Ask the AI to show reasoning steps or explain its process.

**Use When:** Use for math, logic, complex tradeoffs, and conceptual analysis.

**AI Instruction:** Request a brief, user-facing rationale rather than hidden internal reasoning.

**Prompt Template:**

```text
Explain your reasoning briefly, then provide the final answer.
```

**Example Prompt:**

```text
Explain how you selected the best visualization, then give the recommendation.
```


## Reasoning Summary Pattern

**Description:** Request a concise rationale without lengthy internal reasoning.

**Use When:** Use when you want transparency but not a long process narrative.

**AI Instruction:** Ask for key reasoning factors, assumptions, and conclusion.

**Prompt Template:**

```text
Provide a brief reasoning summary followed by the answer.
```

**Example Prompt:**

```text
Give a brief reasoning summary, then identify the strongest option.
```


## Assumption Listing Pattern

**Description:** Require the AI to list assumptions behind its answer.

**Use When:** Use for planning, forecasting, analysis, and recommendations.

**AI Instruction:** Make assumptions explicit so the user can correct or validate them.

**Prompt Template:**

```text
List your assumptions, then provide the recommendation.
```

**Example Prompt:**

```text
List assumptions about staffing, budget, and timeline before drafting the plan.
```


## Uncertainty Declaration Pattern

**Description:** Require the AI to state what is unknown, ambiguous, or unsupported.

**Use When:** Use for high-stakes, evidence-limited, or complex questions.

**AI Instruction:** Separate known facts, assumptions, and uncertainties.

**Prompt Template:**

```text
State what is known, what is uncertain, and what additional information would improve the answer.
```

**Example Prompt:**

```text
Identify which claims in this draft need verification.
```


## What-If Pattern

**Description:** Explore how the answer changes under different conditions.

**Use When:** Use for planning, strategy, forecasting, and instructional scenarios.

**AI Instruction:** Change one variable or condition and reassess the conclusion.

**Prompt Template:**

```text
What changes if [condition]?
```

**Example Prompt:**

```text
What changes if the program must launch with no new full-time staff?
```


## Counterexample Pattern

**Description:** Identify cases where a claim, rule, or approach does not hold.

**Use When:** Use for critical thinking, methodology, policy, and theory testing.

**AI Instruction:** Ask the AI to challenge generalizations and identify exceptions.

**Prompt Template:**

```text
Provide a counterexample where [claim] would fail.
```

**Example Prompt:**

```text
Provide a case where accuracy would be a poor metric for model performance.
```


## Boundary Condition Pattern

**Description:** Define where a method, recommendation, or claim stops applying.

**Use When:** Use for research design, statistics, governance, and policy.

**AI Instruction:** Identify limits, thresholds, and contextual constraints.

**Prompt Template:**

```text
Identify the boundary conditions for [approach].
```

**Example Prompt:**

```text
When would linear regression assumptions become too violated to trust the model?
```


## Causal Reasoning Pattern

**Description:** Analyze likely causes, mechanisms, and effects.

**Use When:** Use for problem analysis, research models, and program evaluation.

**AI Instruction:** Ask the AI to distinguish correlation, causation, mediators, and mechanisms.

**Prompt Template:**

```text
Identify likely causes, mechanisms, and outcomes for [phenomenon].
```

**Example Prompt:**

```text
Explain how tutoring access could affect persistence and completion.
```


## Root Cause Analysis Pattern

**Description:** Push beyond symptoms to identify underlying causes.

**Use When:** Use for operational problems, quality improvement, and troubleshooting.

**AI Instruction:** Use methods such as five whys, fishbone categories, or causal layers.

**Prompt Template:**

```text
Identify symptoms, possible causes, root causes, and corrective actions.
```

**Example Prompt:**

```text
Analyze why students are not completing education plans in the first year.
```


## Diagnostic Pattern

**Description:** Troubleshoot a problem from symptoms and context.

**Use When:** Use for coding, systems, analytics, operations, or implementation barriers.

**AI Instruction:** Map symptoms to likely causes and tests.

**Prompt Template:**

```text
Given these symptoms, identify likely causes and next diagnostic steps.
```

**Example Prompt:**

```text
My dashboard refresh failed after changing the data source. Diagnose likely causes.
```


## Hypothesis Generation Pattern

**Description:** Generate plausible explanations for an observed issue.

**Use When:** Use when exploring causes before evidence is complete.

**AI Instruction:** List competing hypotheses and what evidence would support each.

**Prompt Template:**

```text
Generate plausible hypotheses for [problem] and indicators to test them.
```

**Example Prompt:**

```text
Generate hypotheses for a decline in fall-to-spring persistence.
```


## Hypothesis Testing Pattern

**Description:** Evaluate which explanation is most plausible based on evidence.

**Use When:** Use after generating competing explanations.

**AI Instruction:** Compare evidence for and against each hypothesis.

**Prompt Template:**

```text
Evaluate these hypotheses using the evidence provided.
```

**Example Prompt:**

```text
Which explanation best fits the survey and enrollment data?
```


## Decision Tree Pattern

**Description:** Structure choices as branching conditions.

**Use When:** Use for workflows, advising, troubleshooting, and eligibility rules.

**AI Instruction:** Create if-then branches that lead to decisions or actions.

**Prompt Template:**

```text
Create a decision tree for [process/problem].
```

**Example Prompt:**

```text
Create a decision tree for routing students to tutoring, counseling, or financial aid.
```


## Tradeoff Analysis Pattern

**Description:** Examine competing benefits, costs, risks, and constraints.

**Use When:** Use for strategic decisions and resource allocation.

**AI Instruction:** Compare options across gains, losses, and opportunity costs.

**Prompt Template:**

```text
Analyze the tradeoffs among [options] using [criteria].
```

**Example Prompt:**

```text
Analyze the tradeoffs between embedded tutoring and 24/7 online tutoring.
```


## Sensitivity Analysis Pattern

**Description:** Explore which assumptions most affect a conclusion.

**Use When:** Use for forecasting, budgeting, risk analysis, and modeling.

**AI Instruction:** Vary key assumptions and identify what changes the recommendation.

**Prompt Template:**

```text
Identify which assumptions most affect the conclusion.
```

**Example Prompt:**

```text
Which assumptions most affect the five-year staffing plan?
```


## Risk Analysis Pattern

**Description:** Identify risks, likelihood, impact, and mitigations.

**Use When:** Use for project planning, compliance, implementation, and governance.

**AI Instruction:** Classify risks and propose controls or mitigations.

**Prompt Template:**

```text
Create a risk analysis with likelihood, impact, owner, and mitigation.
```

**Example Prompt:**

```text
Create a risk analysis for implementing an AI advising chatbot.
```


## Failure Mode Pattern

**Description:** Identify how a plan, process, or system could fail.

**Use When:** Use for quality assurance, implementation planning, and red teaming.

**AI Instruction:** List failure modes, causes, consequences, and prevention methods.

**Prompt Template:**

```text
Identify likely failure modes for [plan/system].
```

**Example Prompt:**

```text
Identify failure modes for a college-wide early alert rollout.
```


## Systems Thinking Pattern

**Description:** Analyze relationships, feedback loops, dependencies, and interdependencies.

**Use When:** Use for complex organizational or technical systems.

**AI Instruction:** Map actors, inputs, processes, incentives, and feedback loops.

**Prompt Template:**

```text
Analyze [issue] as a system with stakeholders, feedback loops, and leverage points.
```

**Example Prompt:**

```text
Analyze student persistence as a system involving advising, instruction, aid, and belonging.
```


## Second-Order Effects Pattern

**Description:** Identify downstream consequences beyond the immediate outcome.

**Use When:** Use for policy, strategy, technology adoption, and change management.

**AI Instruction:** Ask what could happen after the first-order effect occurs.

**Prompt Template:**

```text
Identify first-order, second-order, and unintended effects of [decision].
```

**Example Prompt:**

```text
Identify second-order effects of requiring AI use in all online courses.
```


# C. Evidence, Source, and Grounding Patterns


## Evidence-Grounded Pattern

**Description:** Require the answer to rely only on provided evidence.

**Use When:** Use for document review, research synthesis, compliance, and high-stakes factual work.

**AI Instruction:** Restrict claims to the supplied source material.

**Prompt Template:**

```text
Use only the evidence provided. Do not add outside information.
```

**Example Prompt:**

```text
Using only the attached report, identify the major findings.
```


## Citation-Constrained Pattern

**Description:** Require real, verifiable citations and prohibit invented sources.

**Use When:** Use for academic writing, literature reviews, policy briefs, and scholarly reports.

**AI Instruction:** Tie claims to real sources and mark unsupported claims.

**Prompt Template:**

```text
Use only real, verifiable citations. Do not invent references.
```

**Example Prompt:**

```text
Rewrite this literature review with APA 7 citations from real sources only.
```


## Source Hierarchy Pattern

**Description:** Tell the AI which sources are most authoritative.

**Use When:** Use when sources conflict or vary in credibility.

**AI Instruction:** Rank source types and privilege higher-authority sources.

**Prompt Template:**

```text
Prioritize [source type] over [source type] when sources conflict.
```

**Example Prompt:**

```text
Prioritize federal guidance and peer-reviewed articles over blogs.
```


## Source Comparison Pattern

**Description:** Compare what different sources say.

**Use When:** Use for synthesis, fact-checking, literature review, and policy analysis.

**AI Instruction:** Summarize agreement, disagreement, and unique contributions.

**Prompt Template:**

```text
Compare these sources on [issue] and identify agreements and differences.
```

**Example Prompt:**

```text
Compare three reports on AI governance adoption.
```


## Evidence Strength Pattern

**Description:** Rate evidence as strong, moderate, weak, or insufficient.

**Use When:** Use for research evaluation, claims review, and evidence-based recommendations.

**AI Instruction:** Assess evidence quality using relevance, rigor, recency, and consistency.

**Prompt Template:**

```text
Rate the strength of evidence for each claim.
```

**Example Prompt:**

```text
Rate the evidence supporting AI tutoring effects on persistence.
```


## Evidence Gap Pattern

**Description:** Identify missing evidence needed to support a claim.

**Use When:** Use when developing arguments, grants, research papers, or policy memos.

**AI Instruction:** List unsupported claims and what evidence would strengthen them.

**Prompt Template:**

```text
Identify evidence gaps and recommended sources or data needed.
```

**Example Prompt:**

```text
Identify what evidence is missing from this grant need statement.
```


## Claim-Evidence-Reasoning Pattern

**Description:** Structure output as claim, evidence, and reasoning.

**Use When:** Use for academic writing, argumentation, and student learning.

**AI Instruction:** Connect each claim to specific support and explain the logic.

**Prompt Template:**

```text
For each point, provide claim, evidence, and reasoning.
```

**Example Prompt:**

```text
Use claim-evidence-reasoning to explain why early alert systems may improve persistence.
```


## Quote-Then-Interpret Pattern

**Description:** Use a short source quote and explain its meaning.

**Use When:** Use for close reading, policy analysis, and literature review.

**AI Instruction:** Quote briefly, then paraphrase and interpret significance.

**Prompt Template:**

```text
Provide a short quote, interpretation, and implication.
```

**Example Prompt:**

```text
Quote one sentence from the policy and explain what it requires operationally.
```


## Evidence-to-Action Pattern

**Description:** Convert evidence into practical recommendations.

**Use When:** Use for reports, evaluations, strategic planning, and executive briefs.

**AI Instruction:** Translate findings into decisions, actions, or next steps.

**Prompt Template:**

```text
Given this evidence, recommend specific actions.
```

**Example Prompt:**

```text
Based on the survey findings, recommend three student support interventions.
```


## Research Synthesis Pattern

**Description:** Combine findings across multiple sources.

**Use When:** Use for literature reviews, scholarly writing, and environmental scans.

**AI Instruction:** Organize evidence by themes, patterns, and tensions.

**Prompt Template:**

```text
Synthesize the sources into major themes and implications.
```

**Example Prompt:**

```text
Synthesize recent studies on AI literacy in higher education.
```


## Literature Review Pattern

**Description:** Organize scholarly sources by themes, methods, findings, or debates.

**Use When:** Use for academic papers and dissertations.

**AI Instruction:** Group sources conceptually instead of summarizing one by one.

**Prompt Template:**

```text
Write a literature review organized by [themes].
```

**Example Prompt:**

```text
Write a literature review on shadow AI using governance, risk, and adoption themes.
```


## Annotated Bibliography Pattern

**Description:** Summarize and evaluate each source individually.

**Use When:** Use for research preparation and source screening.

**AI Instruction:** For each source, provide citation, summary, relevance, and limitations.

**Prompt Template:**

```text
Create an annotated bibliography for these sources.
```

**Example Prompt:**

```text
Create an annotated bibliography of reports on AI governance.
```


## Citation Mapping Pattern

**Description:** Link claims to specific sources or citations.

**Use When:** Use for scholarly drafting, evidence audits, and literature synthesis.

**AI Instruction:** Map each major claim to supporting sources.

**Prompt Template:**

```text
Create a table mapping claims to citations.
```

**Example Prompt:**

```text
Map each claim in this introduction to at least one citation.
```


## Source Limitation Pattern

**Description:** Identify limitations of cited or provided evidence.

**Use When:** Use for scholarly critique and evidence review.

**AI Instruction:** Assess scope, methods, data age, bias, and generalizability.

**Prompt Template:**

```text
Identify limitations of each source and how they affect the argument.
```

**Example Prompt:**

```text
Identify limitations of using survey vendor reports as evidence.
```


## No-Hallucination Pattern

**Description:** Tell the AI not to invent facts, sources, data, quotes, or details.

**Use When:** Use for high-stakes writing and factual tasks.

**AI Instruction:** Prohibit unsupported additions and require uncertainty labels.

**Prompt Template:**

```text
Do not invent facts. If information is unavailable, say so clearly.
```

**Example Prompt:**

```text
Summarize this document without adding outside claims.
```


## Unsupported-Claim Flagging Pattern

**Description:** Mark claims that need verification or evidence.

**Use When:** Use for drafts, proposals, reports, and academic writing.

**AI Instruction:** Review text and label unsupported or weakly supported claims.

**Prompt Template:**

```text
Flag unsupported claims and suggest evidence needed.
```

**Example Prompt:**

```text
Flag unsupported claims in this grant narrative.
```


## Fact-Checking Pattern

**Description:** Review content for accuracy and questionable claims.

**Use When:** Use for public-facing, academic, legal, and technical content.

**AI Instruction:** Identify factual claims, verify them where possible, and mark uncertainty.

**Prompt Template:**

```text
Fact-check the following text and identify corrections.
```

**Example Prompt:**

```text
Fact-check these claims about AI adoption in organizations.
```


## Verification Pattern

**Description:** Check the final response against stated criteria.

**Use When:** Use when there are multiple requirements or strict compliance rules.

**AI Instruction:** Generate, review, and adjust against a checklist.

**Prompt Template:**

```text
Before finalizing, verify that the response meets [criteria].
```

**Example Prompt:**

```text
Verify that this memo includes timeline, responsible parties, and risks.
```


## Audit Trail Pattern

**Description:** Document where key conclusions came from.

**Use When:** Use for transparency, compliance, and research traceability.

**AI Instruction:** For each conclusion, identify the evidence or reasoning basis.

**Prompt Template:**

```text
Provide an audit trail linking conclusions to sources or inputs.
```

**Example Prompt:**

```text
Show which survey items support each recommendation.
```


## Evidence Table Pattern

**Description:** Organize evidence in tabular form.

**Use When:** Use for literature reviews, grant evidence, and research synthesis.

**AI Instruction:** Create rows for source, claim, strength, relevance, and limitation.

**Prompt Template:**

```text
Create an evidence table with [columns].
```

**Example Prompt:**

```text
Create an evidence table for studies on embedded tutoring.
```


# D. Writing, Revision, and Communication Patterns


## Transformation Pattern

**Description:** Convert content from one form to another.

**Use When:** Use for rewriting, summarizing, translating, formalizing, or simplifying.

**AI Instruction:** Preserve core meaning while changing structure or style.

**Prompt Template:**

```text
Transform [source] into [target form].
```

**Example Prompt:**

```text
Transform these notes into a professional email.
```


## Summarization Pattern

**Description:** Condense content while preserving key meaning.

**Use When:** Use for reports, meeting notes, articles, email threads, and documents.

**AI Instruction:** Extract main points, omit minor details, and preserve conclusions.

**Prompt Template:**

```text
Summarize [content] in [format] focusing on [priority].
```

**Example Prompt:**

```text
Summarize this meeting transcript into action items.
```


## Expansion Pattern

**Description:** Develop brief ideas into fuller content.

**Use When:** Use for outlines, proposal sections, course content, and reports.

**AI Instruction:** Add explanation, examples, transitions, and supporting detail.

**Prompt Template:**

```text
Expand [outline/bullets] into [fuller format].
```

**Example Prompt:**

```text
Expand this three-bullet outline into a 700-word academic section.
```


## Reframing Pattern

**Description:** Present the same content from a different perspective.

**Use When:** Use for stakeholder communication, diplomacy, persuasion, and teaching.

**AI Instruction:** Keep facts constant while changing emphasis and viewpoint.

**Prompt Template:**

```text
Reframe this for [audience/purpose].
```

**Example Prompt:**

```text
Reframe this data issue for executive leadership.
```


## Style Transfer Pattern

**Description:** Change style while preserving meaning.

**Use When:** Use for professionalization, academic tone, plain language, or institutional voice.

**AI Instruction:** Identify core meaning and rewrite with the requested style features.

**Prompt Template:**

```text
Rewrite this in a [style] while preserving meaning.
```

**Example Prompt:**

```text
Rewrite this paragraph in a scholarly tone.
```


## Plain-Language Pattern

**Description:** Simplify technical or bureaucratic language.

**Use When:** Use for students, public communication, policy explanation, and accessibility.

**AI Instruction:** Define terms, shorten sentences, and remove unnecessary jargon.

**Prompt Template:**

```text
Rewrite this in plain language for [audience].
```

**Example Prompt:**

```text
Rewrite this policy summary in plain language for students.
```


## Executive Summary Pattern

**Description:** Create a concise leadership-facing summary.

**Use When:** Use for reports, proposals, strategic plans, and briefings.

**AI Instruction:** Focus on decisions, implications, risks, and recommendations.

**Prompt Template:**

```text
Write an executive summary covering [key areas].
```

**Example Prompt:**

```text
Write a 250-word executive summary of this evaluation report.
```


## Briefing Pattern

**Description:** Provide a structured update focused on status, changes, risks, and next steps.

**Use When:** Use for project updates, travel plans, leadership updates, or operational reviews.

**AI Instruction:** Organize information into current status, recent changes, risks, and next actions.

**Prompt Template:**

```text
Create a briefing with status, changes, risks, decisions, and next steps.
```

**Example Prompt:**

```text
Create a briefing updating the Nashville itinerary with the flight and campus tour.
```


## Prework Prompt Pattern

**Description:** Prepare context, decisions, questions, or materials before a meeting or task.

**Use When:** Use before meetings, planning sessions, interviews, or research tasks.

**AI Instruction:** Identify what is known, what must be decided, and what questions remain.

**Prompt Template:**

```text
Create prework for [meeting/task] including background, decisions, and questions.
```

**Example Prompt:**

```text
Create prework for a planning summit on institutional KPIs.
```


## Memo Pattern

**Description:** Structure content as issue, background, analysis, recommendation, and next steps.

**Use When:** Use for professional or administrative decision communication.

**AI Instruction:** Use memo headings and emphasize decision relevance.

**Prompt Template:**

```text
Write a memo with issue, background, analysis, recommendation, and next steps.
```

**Example Prompt:**

```text
Write a memo recommending adoption of a dashboard governance process.
```


## Email Drafting Pattern

**Description:** Convert intent into a professional email.

**Use When:** Use for workplace communication, outreach, follow-up, and requests.

**AI Instruction:** Identify audience, purpose, tone, ask, and closing action.

**Prompt Template:**

```text
Draft an email to [recipient] about [purpose] in a [tone] tone.
```

**Example Prompt:**

```text
Draft an email to faculty thanking them for accreditation visit support.
```


## Announcement Pattern

**Description:** Create concise public-facing or internal communication.

**Use When:** Use for LMS announcements, staff updates, class messages, and events.

**AI Instruction:** Lead with the key message, include action needed, and close clearly.

**Prompt Template:**

```text
Write an announcement about [topic] for [audience].
```

**Example Prompt:**

```text
Write a course announcement about this week's video overview.
```


## Narrative Flow Pattern

**Description:** Improve logical progression and transitions.

**Use When:** Use for reports, grant narratives, academic papers, and speeches.

**AI Instruction:** Reorder ideas, strengthen transitions, and remove abrupt shifts.

**Prompt Template:**

```text
Revise this for stronger narrative flow and logical sequencing.
```

**Example Prompt:**

```text
Revise this grant section so the problem leads naturally into the solution.
```


## Academic Tone Pattern

**Description:** Revise content into scholarly language.

**Use When:** Use for research papers, dissertations, literature reviews, and conceptual work.

**AI Instruction:** Use precise terminology, formal syntax, and evidence-oriented framing.

**Prompt Template:**

```text
Rewrite this in an academic tone suitable for [level/publication].
```

**Example Prompt:**

```text
Rewrite this concept section for a peer-reviewed higher education journal.
```


## Conciseness Pattern

**Description:** Reduce redundancy and tighten prose.

**Use When:** Use when writing is too long, repetitive, or unfocused.

**AI Instruction:** Remove filler, combine overlapping ideas, and preserve key meaning.

**Prompt Template:**

```text
Make this more concise while preserving the main ideas.
```

**Example Prompt:**

```text
Reduce this paragraph by 30 words.
```


## Clarity Enhancement Pattern

**Description:** Improve readability and remove ambiguity.

**Use When:** Use when text is confusing, dense, or vague.

**AI Instruction:** Clarify pronouns, simplify syntax, define terms, and improve logic.

**Prompt Template:**

```text
Rewrite this for clarity and readability.
```

**Example Prompt:**

```text
Rewrite this assessment narrative to make the categories clearer.
```


## Professionalization Pattern

**Description:** Make informal text suitable for workplace use.

**Use When:** Use for emails, memos, announcements, and reports.

**AI Instruction:** Correct grammar, formalize tone, and remove casual phrasing.

**Prompt Template:**

```text
Rewrite this in a professional workplace tone.
```

**Example Prompt:**

```text
Professionalize this message to a vendor.
```


## Humanization Pattern

**Description:** Make AI-generated or stiff text sound more natural.

**Use When:** Use for public, student-facing, or interpersonal communication.

**AI Instruction:** Use natural rhythm, fewer stock phrases, and context-sensitive wording.

**Prompt Template:**

```text
Rewrite this so it sounds natural and human while remaining professional.
```

**Example Prompt:**

```text
Make this email sound less robotic and more authentic.
```


## Persuasive Framing Pattern

**Description:** Present an argument in a compelling way.

**Use When:** Use for proposals, recommendations, advocacy, and change management.

**AI Instruction:** Frame benefits, urgency, evidence, and audience values.

**Prompt Template:**

```text
Rewrite this to persuade [audience] to [action].
```

**Example Prompt:**

```text
Persuasively frame why AI literacy should be part of general education.
```


## Diplomatic Rewriting Pattern

**Description:** Soften difficult, sensitive, or conflict-prone language.

**Use When:** Use for feedback, negotiations, institutional communication, and disagreement.

**AI Instruction:** Preserve the message while reducing blame, defensiveness, or harshness.

**Prompt Template:**

```text
Rewrite this diplomatically while preserving the core concern.
```

**Example Prompt:**

```text
Rewrite this contract concern in a professional and diplomatic tone.
```


# E. Critique, Evaluation, and Quality Review Patterns


## Critique-and-Revise Pattern

**Description:** Evaluate a draft and then improve it.

**Use When:** Use for writing, prompts, proposals, papers, and policies.

**AI Instruction:** Separate diagnostic feedback from revision.

**Prompt Template:**

```text
Critique this using [criteria], then revise it.
```

**Example Prompt:**

```text
Critique this introduction for clarity and scholarly tone, then rewrite it.
```


## Rubric-Based Pattern

**Description:** Use explicit criteria to evaluate quality.

**Use When:** Use for grading, quality review, proposals, and assessment.

**AI Instruction:** Apply each rubric criterion and provide score or judgment.

**Prompt Template:**

```text
Evaluate this using the following rubric: [criteria].
```

**Example Prompt:**

```text
Evaluate this discussion post using accuracy, depth, evidence, and clarity.
```


## Error-Finding Pattern

**Description:** Identify mistakes, inconsistencies, or omissions.

**Use When:** Use for drafts, code, calculations, logic, and compliance.

**AI Instruction:** Scan for errors and explain corrections.

**Prompt Template:**

```text
Find errors in [content] and suggest fixes.
```

**Example Prompt:**

```text
Find statistical inaccuracies in this methods section.
```


## Adversarial Review Pattern

**Description:** Challenge a recommendation from a skeptical perspective.

**Use When:** Use for high-stakes plans, policy, strategy, and arguments.

**AI Instruction:** Adopt a critical viewpoint and identify weaknesses.

**Prompt Template:**

```text
Critique this from the perspective of a skeptical [role].
```

**Example Prompt:**

```text
Critique this AI governance policy as a faculty privacy advocate.
```


## Red Team Pattern

**Description:** Stress-test a plan, policy, prompt, or system.

**Use When:** Use for security, risk, governance, and implementation planning.

**AI Instruction:** Look for vulnerabilities, misuse cases, and failure points.

**Prompt Template:**

```text
Red team this [plan/system] and identify risks and safeguards.
```

**Example Prompt:**

```text
Red team this AI advising chatbot rollout.
```


## Peer Reviewer Pattern

**Description:** Review work as a scholarly or professional reviewer.

**Use When:** Use for manuscripts, proposals, research designs, and academic drafts.

**AI Instruction:** Evaluate contribution, rigor, evidence, structure, and publication readiness.

**Prompt Template:**

```text
Act as a peer reviewer and evaluate [draft] on [criteria].
```

**Example Prompt:**

```text
Peer review this conceptual paper on shadow data in higher education.
```


## Quality Assurance Pattern

**Description:** Check whether an output meets required standards.

**Use When:** Use for deliverables, reports, courses, prompts, and documentation.

**AI Instruction:** Compare output to standards and identify deficiencies.

**Prompt Template:**

```text
Conduct a QA review using [standards].
```

**Example Prompt:**

```text
QA review this dashboard specification for completeness and consistency.
```


## Compliance Review Pattern

**Description:** Review whether content follows rules, policy, or regulations.

**Use When:** Use for grants, accreditation, contracts, accessibility, and governance.

**AI Instruction:** Check requirements, flag gaps, and suggest revisions.

**Prompt Template:**

```text
Review this for compliance with [rule/standard].
```

**Example Prompt:**

```text
Review this grant section for Title III alignment.
```


## Accessibility Review Pattern

**Description:** Check content for accessibility and usability issues.

**Use When:** Use for course materials, web content, documents, and digital tools.

**AI Instruction:** Evaluate readability, structure, alt text needs, headings, and inclusive design.

**Prompt Template:**

```text
Review this for accessibility and suggest improvements.
```

**Example Prompt:**

```text
Review this syllabus page for accessibility barriers.
```


## Logic Check Pattern

**Description:** Review reasoning for contradictions or weak links.

**Use When:** Use for arguments, plans, grants, and academic writing.

**AI Instruction:** Test whether conclusions follow from evidence.

**Prompt Template:**

```text
Check the logic of this argument and identify weak links.
```

**Example Prompt:**

```text
Check whether these objectives logically follow from the need statement.
```


## Coherence Check Pattern

**Description:** Review whether sections align and flow logically.

**Use When:** Use for long documents, grant narratives, papers, and reports.

**AI Instruction:** Assess sequencing, transitions, and cross-section consistency.

**Prompt Template:**

```text
Review this for coherence across sections.
```

**Example Prompt:**

```text
Review Sections A, B, and C for alignment and flow.
```


## Completeness Check Pattern

**Description:** Identify missing components.

**Use When:** Use for proposals, plans, checklists, reports, and requirements.

**AI Instruction:** Compare the artifact to expected components.

**Prompt Template:**

```text
Identify what is missing from this [document/plan].
```

**Example Prompt:**

```text
Identify missing components in this implementation plan.
```


## Redundancy Check Pattern

**Description:** Identify repeated or unnecessary content.

**Use When:** Use for long drafts, grant narratives, and reports.

**AI Instruction:** Find duplicated ideas and suggest consolidation.

**Prompt Template:**

```text
Identify redundancies and recommend cuts.
```

**Example Prompt:**

```text
Identify repeated claims in this proposal narrative.
```


## Alignment Check Pattern

**Description:** Check whether goals, evidence, activities, and outcomes match.

**Use When:** Use for grants, strategic plans, course design, and assessment.

**AI Instruction:** Trace relationships across components.

**Prompt Template:**

```text
Check alignment among [components].
```

**Example Prompt:**

```text
Check alignment among objectives, activities, measures, and outcomes.
```


## Gap Analysis Pattern

**Description:** Identify the difference between current and desired state.

**Use When:** Use for strategic planning, improvement plans, and needs assessments.

**AI Instruction:** Describe current state, target state, gaps, and actions.

**Prompt Template:**

```text
Conduct a gap analysis for [area].
```

**Example Prompt:**

```text
Conduct a gap analysis for AI governance readiness.
```


## Strengths-Weaknesses-Recommendations Pattern

**Description:** Organize critique into strengths, weaknesses, and fixes.

**Use When:** Use for structured feedback and professional review.

**AI Instruction:** Provide balanced evaluation followed by action recommendations.

**Prompt Template:**

```text
Provide strengths, weaknesses, and recommendations for [artifact].
```

**Example Prompt:**

```text
Review this grant section using strengths, weaknesses, and recommendations.
```


## Before-and-After Revision Pattern

**Description:** Show original text, issue, and revised version.

**Use When:** Use for teaching revision, transparent editing, and quality improvement.

**AI Instruction:** Pair each change with its rationale.

**Prompt Template:**

```text
Create a before-and-after revision table.
```

**Example Prompt:**

```text
Show before-and-after revisions for this paragraph.
```


## Scoring Pattern

**Description:** Score content numerically or categorically.

**Use When:** Use for evaluation, prioritization, and comparative review.

**AI Instruction:** Define scale and apply it consistently.

**Prompt Template:**

```text
Score [items] from [scale] using [criteria].
```

**Example Prompt:**

```text
Score these project ideas from 1 to 5 for feasibility.
```


## Weighted Scoring Pattern

**Description:** Apply weighted criteria to evaluate options.

**Use When:** Use for procurement, prioritization, and decision support.

**AI Instruction:** Assign weights, score options, and calculate totals.

**Prompt Template:**

```text
Use weighted scoring with [criteria and weights].
```

**Example Prompt:**

```text
Score dashboard tools using cost 30%, usability 30%, governance 40%.
```


## Reflection Pattern

**Description:** Have the AI review and improve its own output before finalizing.

**Use When:** Use for high-value writing or complex deliverables.

**AI Instruction:** Generate a draft, check it against criteria, and revise before output.

**Prompt Template:**

```text
Draft the answer, reflect on quality, then provide the improved final version.
```

**Example Prompt:**

```text
Write this section, then review it for clarity, evidence, and flow before finalizing.
```


# F. Decision, Planning, and Strategy Patterns


## Decision Support Pattern

**Description:** Evaluate options and recommend a course of action.

**Use When:** Use when a decision must be made under constraints.

**AI Instruction:** Compare options against criteria and justify a recommendation.

**Prompt Template:**

```text
Evaluate [options] using [criteria], then recommend one.
```

**Example Prompt:**

```text
Evaluate three LMS analytics tools and recommend the best fit.
```


## Pros-and-Cons Pattern

**Description:** List advantages and disadvantages.

**Use When:** Use for simple comparative analysis.

**AI Instruction:** Identify benefits, drawbacks, and ideal conditions.

**Prompt Template:**

```text
Provide pros, cons, and best use case for [option].
```

**Example Prompt:**

```text
List pros and cons of embedded tutoring.
```


## Prioritization Pattern

**Description:** Rank items by impact, urgency, feasibility, value, or risk.

**Use When:** Use for project planning, resource allocation, and triage.

**AI Instruction:** Define criteria and order items accordingly.

**Prompt Template:**

```text
Prioritize [items] using [criteria].
```

**Example Prompt:**

```text
Prioritize these five AI projects by impact and effort.
```


## One-Best-Answer Pattern

**Description:** Require a single recommendation rather than a list.

**Use When:** Use when decision clarity is more important than option breadth.

**AI Instruction:** Force selection and justify why it is strongest.

**Prompt Template:**

```text
Choose the single best option and explain why.
```

**Example Prompt:**

```text
Choose the single best chart type for this data.
```


## Ranked Alternatives Pattern

**Description:** Provide ordered options with rationale.

**Use When:** Use when multiple good options exist.

**AI Instruction:** Rank alternatives and explain relative strengths.

**Prompt Template:**

```text
Rank the top [number] options for [goal].
```

**Example Prompt:**

```text
Rank the best datasets for an introductory data science project.
```


## Multi-Criteria Scoring Pattern

**Description:** Score options across multiple criteria.

**Use When:** Use when decisions need transparent comparison.

**AI Instruction:** Create criteria, score each option, and summarize results.

**Prompt Template:**

```text
Score each option on [criteria] and recommend.
```

**Example Prompt:**

```text
Score tutoring models on cost, reach, equity, and scalability.
```


## Matrix Pattern

**Description:** Organize information across two dimensions.

**Use When:** Use for mapping, comparison, alignment, and frameworks.

**AI Instruction:** Create rows and columns that cross relevant categories.

**Prompt Template:**

```text
Create a matrix crossing [dimension A] with [dimension B].
```

**Example Prompt:**

```text
Map program outcomes to institutional learning outcomes.
```


## Roadmap Pattern

**Description:** Create a phased plan over time.

**Use When:** Use for implementation, product development, and strategic initiatives.

**AI Instruction:** Divide work into phases, milestones, and deliverables.

**Prompt Template:**

```text
Create a roadmap for [initiative] over [time period].
```

**Example Prompt:**

```text
Create a five-year roadmap for AI literacy development.
```


## Implementation Plan Pattern

**Description:** Convert goals into tasks, owners, timelines, and deliverables.

**Use When:** Use for project execution and grant planning.

**AI Instruction:** Define actions, sequence, responsible parties, outputs, and timeline.

**Prompt Template:**

```text
Create an implementation plan with tasks, owners, timeline, and deliverables.
```

**Example Prompt:**

```text
Create an implementation plan for launching Starfish early alert.
```


## Action Plan Pattern

**Description:** Produce immediate next steps.

**Use When:** Use after meetings, planning discussions, or decisions.

**AI Instruction:** Identify concrete actions, owners, and due dates.

**Prompt Template:**

```text
Create an action plan with next steps, owner, and timing.
```

**Example Prompt:**

```text
Create an action plan from these meeting notes.
```


## Strategic Alignment Pattern

**Description:** Link actions to goals, mission, or priorities.

**Use When:** Use for institutional planning, grants, and executive communication.

**AI Instruction:** Map each action to strategic objectives.

**Prompt Template:**

```text
Align [actions] to [goals/priorities].
```

**Example Prompt:**

```text
Align these AI initiatives to Coastline 2030 priorities.
```


## Theory of Change Pattern

**Description:** Connect inputs, activities, outputs, outcomes, and impact.

**Use When:** Use for grants, programs, and evaluation design.

**AI Instruction:** Explain how resources and activities plausibly lead to outcomes.

**Prompt Template:**

```text
Create a theory of change for [program].
```

**Example Prompt:**

```text
Create a theory of change for an AI-enabled student success ecosystem.
```


## Logic Model Pattern

**Description:** Structure a program around resources, activities, outputs, outcomes, and impact.

**Use When:** Use for grants, evaluation, and program planning.

**AI Instruction:** Build a table or model linking program components.

**Prompt Template:**

```text
Create a logic model with inputs, activities, outputs, outcomes, and impact.
```

**Example Prompt:**

```text
Create a logic model for a Title III student success project.
```


## Milestone Pattern

**Description:** Break work into major checkpoints.

**Use When:** Use for project management and implementation monitoring.

**AI Instruction:** Identify milestone events and success indicators.

**Prompt Template:**

```text
Create milestones for [project] across [timeframe].
```

**Example Prompt:**

```text
Create year-one milestones for an AI tutoring rollout.
```


## Dependency Mapping Pattern

**Description:** Identify what must happen before other tasks can proceed.

**Use When:** Use for project sequencing and risk management.

**AI Instruction:** Map predecessor tasks, dependencies, and blockers.

**Prompt Template:**

```text
Map dependencies for [project].
```

**Example Prompt:**

```text
Map dependencies for launching an AI pre-counseling intake tool.
```


## Risk-Mitigation Pattern

**Description:** Pair risks with prevention and response strategies.

**Use When:** Use for implementation plans, governance, and project proposals.

**AI Instruction:** Create risk, likelihood, impact, mitigation, and contingency fields.

**Prompt Template:**

```text
Create a risk-mitigation table for [initiative].
```

**Example Prompt:**

```text
Create risk mitigations for student data privacy in AI tools.
```


## Contingency Planning Pattern

**Description:** Develop fallback plans.

**Use When:** Use when conditions may change or implementation may fail.

**AI Instruction:** Identify triggers and alternative actions.

**Prompt Template:**

```text
Create contingency plans for [risks/scenarios].
```

**Example Prompt:**

```text
Create contingency plans if chatbot adoption is lower than expected.
```


## Scenario Planning Pattern

**Description:** Compare possible future conditions.

**Use When:** Use for strategic foresight and uncertainty planning.

**AI Instruction:** Define scenarios and implications for action.

**Prompt Template:**

```text
Create scenarios for [future uncertainty] and recommended responses.
```

**Example Prompt:**

```text
Create three scenarios for AI regulation affecting colleges.
```


## Backcasting Pattern

**Description:** Start with the desired future outcome and work backward.

**Use When:** Use for strategic planning and transformation initiatives.

**AI Instruction:** Define end state, milestones, and prior actions needed.

**Prompt Template:**

```text
Starting from [future goal], work backward to identify steps.
```

**Example Prompt:**

```text
Backcast from a mature AI governance model in 2030.
```


## Decision Memo Pattern

**Description:** Frame a decision with context, options, recommendation, and rationale.

**Use When:** Use for leadership decisions and formal recommendations.

**AI Instruction:** Write concise decision-focused sections.

**Prompt Template:**

```text
Write a decision memo with issue, options, recommendation, rationale, and next steps.
```

**Example Prompt:**

```text
Write a decision memo recommending whether to adopt an AI tutoring platform.
```


# G. Teaching, Learning, and Coaching Patterns


## Socratic Prompting Pattern

**Description:** Teach through guided questions.

**Use When:** Use for tutoring, coaching, critical thinking, and reflective learning.

**AI Instruction:** Ask sequential questions that lead the learner toward understanding.

**Prompt Template:**

```text
Guide me through [topic] using questions instead of giving the answer immediately.
```

**Example Prompt:**

```text
Teach me p-values by asking guided questions.
```


## Explanation-Then-Example Pattern

**Description:** Explain a concept and then provide an example.

**Use When:** Use for instruction and concept introduction.

**AI Instruction:** Define, explain, and illustrate with a realistic example.

**Prompt Template:**

```text
Define [concept], explain it, and provide an example.
```

**Example Prompt:**

```text
Explain overfitting and give a machine learning example.
```


## Compare-and-Contrast Pattern

**Description:** Clarify similarities and differences.

**Use When:** Use when concepts are easily confused.

**AI Instruction:** Compare concepts across consistent criteria.

**Prompt Template:**

```text
Compare [A] and [B] across [criteria].
```

**Example Prompt:**

```text
Compare AI literacy and AI fluency.
```


## Analogy Pattern

**Description:** Explain through a familiar comparison.

**Use When:** Use for difficult or abstract concepts.

**AI Instruction:** Map unfamiliar concepts to a familiar domain.

**Prompt Template:**

```text
Explain [concept] using an analogy based on [domain].
```

**Example Prompt:**

```text
Explain database indexing using a library analogy.
```


## Layered Explanation Pattern

**Description:** Explain at multiple complexity levels.

**Use When:** Use for mixed audiences or scaffolding.

**AI Instruction:** Provide beginner, intermediate, and advanced explanations.

**Prompt Template:**

```text
Explain [topic] at beginner, intermediate, and expert levels.
```

**Example Prompt:**

```text
Explain neural networks at three levels of complexity.
```


## Scaffolding Pattern

**Description:** Build understanding gradually from simple to complex.

**Use When:** Use for lesson design and tutoring.

**AI Instruction:** Sequence concepts so each step depends on prior understanding.

**Prompt Template:**

```text
Teach [topic] using scaffolding from basic to advanced.
```

**Example Prompt:**

```text
Teach logistic regression starting with odds, then log odds, then coefficients.
```


## Worked Example Pattern

**Description:** Demonstrate how to solve a problem step by step.

**Use When:** Use for math, coding, statistics, and procedures.

**AI Instruction:** Show the process and explain each move.

**Prompt Template:**

```text
Provide a worked example for [problem type].
```

**Example Prompt:**

```text
Provide a worked example of calculating a confidence interval.
```


## Practice Problem Pattern

**Description:** Generate exercises for learning.

**Use When:** Use for study guides, tutoring, and classroom materials.

**AI Instruction:** Create practice items with answers and explanations.

**Prompt Template:**

```text
Create [number] practice problems on [topic] with solutions.
```

**Example Prompt:**

```text
Create five practice questions on classification metrics.
```


## Feedback Pattern

**Description:** Give constructive feedback on learner work.

**Use When:** Use for writing, assignments, projects, and skill development.

**AI Instruction:** Identify strengths, areas for improvement, and next steps.

**Prompt Template:**

```text
Give feedback on [work] using [criteria].
```

**Example Prompt:**

```text
Give feedback on this student discussion post.
```


## Misconception Correction Pattern

**Description:** Identify and correct common misunderstandings.

**Use When:** Use for teaching difficult concepts.

**AI Instruction:** State the misconception, explain why it is wrong, and provide the correct idea.

**Prompt Template:**

```text
Identify misconceptions about [topic] and correct them.
```

**Example Prompt:**

```text
Correct common misconceptions about correlation and causation.
```


## Tutor Mode Pattern

**Description:** Guide the learner without simply giving the answer.

**Use When:** Use when developing learner independence.

**AI Instruction:** Ask questions, give hints, and check understanding.

**Prompt Template:**

```text
Act as a tutor. Give hints before answers.
```

**Example Prompt:**

```text
Tutor me through this Python error without immediately solving it.
```


## Study Guide Pattern

**Description:** Convert content into review materials.

**Use When:** Use for course preparation and student support.

**AI Instruction:** Create key terms, summaries, questions, and examples.

**Prompt Template:**

```text
Create a study guide for [topic/content].
```

**Example Prompt:**

```text
Create a study guide for introductory machine learning.
```


## Quiz Generation Pattern

**Description:** Create questions, answers, and explanations.

**Use When:** Use for assessment, review, and practice.

**AI Instruction:** Generate questions by difficulty and include answer keys.

**Prompt Template:**

```text
Create a quiz on [topic] with answers and explanations.
```

**Example Prompt:**

```text
Create 10 multiple-choice questions on AI ethics.
```


## Learning Objective Alignment Pattern

**Description:** Align content to learning outcomes.

**Use When:** Use for curriculum, assessment, and instructional design.

**AI Instruction:** Map activities, assessments, and content to objectives.

**Prompt Template:**

```text
Align [content/assessment] to these learning objectives: [objectives].
```

**Example Prompt:**

```text
Align this assignment to the course SLOs.
```


## Bloom’s Taxonomy Pattern

**Description:** Design tasks by cognitive level.

**Use When:** Use for curriculum and assessment design.

**AI Instruction:** Generate activities at remember, understand, apply, analyze, evaluate, and create levels.

**Prompt Template:**

```text
Create Bloom's Taxonomy questions for [topic].
```

**Example Prompt:**

```text
Create Bloom's questions for data visualization.
```


## Metacognitive Reflection Pattern

**Description:** Prompt learners to think about their thinking.

**Use When:** Use for reflective assignments and coaching.

**AI Instruction:** Ask learners to examine strategies, confidence, errors, and next steps.

**Prompt Template:**

```text
Create reflection prompts that ask students to analyze their learning process.
```

**Example Prompt:**

```text
Create metacognitive reflection prompts after an AI lab.
```


## Concept Check Pattern

**Description:** Test understanding before moving forward.

**Use When:** Use during tutoring, modules, and training.

**AI Instruction:** Ask short questions to verify comprehension.

**Prompt Template:**

```text
Create concept checks for [topic].
```

**Example Prompt:**

```text
Create three concept checks on random forests.
```


## Example-Nonexample Pattern

**Description:** Show what a concept is and is not.

**Use When:** Use when boundaries of a concept are unclear.

**AI Instruction:** Provide valid examples and close nonexamples.

**Prompt Template:**

```text
Provide examples and nonexamples of [concept].
```

**Example Prompt:**

```text
Provide examples and nonexamples of personally identifiable information.
```


## Transfer Pattern

**Description:** Apply a learned concept to a new context.

**Use When:** Use for deeper learning and applied understanding.

**AI Instruction:** Ask the learner to use the concept in a different scenario.

**Prompt Template:**

```text
Show how [concept] applies in [new context].
```

**Example Prompt:**

```text
Apply predictive modeling concepts to student success analytics.
```


## Teach-Back Pattern

**Description:** Ask the learner to explain the concept back.

**Use When:** Use to confirm understanding.

**AI Instruction:** Prompt the learner to restate the idea and then give feedback.

**Prompt Template:**

```text
Ask me to explain [concept] back to you, then correct my explanation.
```

**Example Prompt:**

```text
Ask me to explain overfitting back to you and then give feedback.
```


# H. Data, Coding, and Structured Output Patterns


## Classification Pattern

**Description:** Assign items to predefined categories.

**Use When:** Use for survey coding, triage, tagging, and qualitative analysis.

**AI Instruction:** Define categories and classify each item consistently.

**Prompt Template:**

```text
Classify each item into one of these categories: [categories].
```

**Example Prompt:**

```text
Classify student comments as advising, technology, financial aid, or scheduling.
```


## Extraction Pattern

**Description:** Pull specific fields from text.

**Use When:** Use for documents, emails, transcripts, research articles, and forms.

**AI Instruction:** Define the fields and extract only matching information.

**Prompt Template:**

```text
Extract [fields] from the following text.
```

**Example Prompt:**

```text
Extract research question, sample size, method, findings, and limitations.
```


## Tagging Pattern

**Description:** Assign keywords, labels, or metadata.

**Use When:** Use for content management, media, LMS, and datasets.

**AI Instruction:** Use an approved tag taxonomy when possible.

**Prompt Template:**

```text
Assign [number] tags to each item using this taxonomy: [taxonomy].
```

**Example Prompt:**

```text
Tag these faculty requests as AI, accessibility, assessment, or data literacy.
```


## Canonicalization Pattern

**Description:** Standardize varied terms into an approved common form.

**Use When:** Use for messy labels, names, departments, and categories.

**AI Instruction:** Map variants to canonical terms.

**Prompt Template:**

```text
Normalize these terms to the approved list: [list].
```

**Example Prompt:**

```text
Standardize these department names.
```


## Normalization Pattern

**Description:** Clean formatting, naming, categories, or values.

**Use When:** Use for data preparation and text cleanup.

**AI Instruction:** Apply consistent formats and rules.

**Prompt Template:**

```text
Normalize [data/text] according to [rules].
```

**Example Prompt:**

```text
Normalize these dates to YYYY-MM-DD.
```


## JSON / Schema-Constrained Pattern

**Description:** Require machine-readable JSON output.

**Use When:** Use for automation, extraction, APIs, and structured workflows.

**AI Instruction:** Provide a schema and require valid JSON only.

**Prompt Template:**

```text
Return valid JSON using this schema: [schema].
```

**Example Prompt:**

```text
Extract course details as JSON with course_id, title, units, and prerequisites.
```


## CSV Output Pattern

**Description:** Require comma-separated structured output.

**Use When:** Use for spreadsheet import and data workflows.

**AI Instruction:** Define columns and formatting rules.

**Prompt Template:**

```text
Return CSV with columns: [columns].
```

**Example Prompt:**

```text
Return a CSV of photo_id, primary_tag, secondary_tags, and confidence.
```


## Table Construction Pattern

**Description:** Organize information into rows and columns.

**Use When:** Use for comparison, mapping, and structured summaries.

**AI Instruction:** Define columns and row units.

**Prompt Template:**

```text
Create a table with columns [columns].
```

**Example Prompt:**

```text
Create a table comparing AI prompt patterns by purpose and risk.
```


## Data Dictionary Pattern

**Description:** Define fields, variables, types, and meanings.

**Use When:** Use for analytics, dashboards, databases, and research datasets.

**AI Instruction:** List field name, definition, type, values, and notes.

**Prompt Template:**

```text
Create a data dictionary for [dataset].
```

**Example Prompt:**

```text
Create a data dictionary for a student success dashboard.
```


## Code Generation Pattern

**Description:** Produce executable code.

**Use When:** Use for scripts, functions, automation, and analysis.

**AI Instruction:** Specify language, libraries, inputs, outputs, and constraints.

**Prompt Template:**

```text
Write [language] code that [task].
```

**Example Prompt:**

```text
Write Python code to clean a CSV and summarize missing values.
```


## Code Explanation Pattern

**Description:** Explain what code does.

**Use When:** Use for learning, debugging, documentation, and review.

**AI Instruction:** Explain purpose, logic, inputs, outputs, and risks.

**Prompt Template:**

```text
Explain this code section by section.
```

**Example Prompt:**

```text
Explain what this Python function does.
```


## Code Review Pattern

**Description:** Find bugs, inefficiencies, security issues, or style problems.

**Use When:** Use for software quality and learning.

**AI Instruction:** Review code against correctness, performance, readability, and safety.

**Prompt Template:**

```text
Review this code for [criteria] and suggest improvements.
```

**Example Prompt:**

```text
Review this SQL query for correctness and efficiency.
```


## Debugging Pattern

**Description:** Diagnose and fix code errors.

**Use When:** Use when code fails or behaves unexpectedly.

**AI Instruction:** Use error messages, expected behavior, and actual behavior to propose fixes.

**Prompt Template:**

```text
Given this error and code, diagnose the problem and fix it.
```

**Example Prompt:**

```text
Debug this Python traceback.
```


## Pseudocode Pattern

**Description:** Describe logic before implementation.

**Use When:** Use for planning algorithms or communicating technical workflows.

**AI Instruction:** Write language-neutral steps and decision logic.

**Prompt Template:**

```text
Write pseudocode for [algorithm/process].
```

**Example Prompt:**

```text
Write pseudocode for tagging images based on visual features.
```


## Algorithm Design Pattern

**Description:** Design a computational procedure.

**Use When:** Use for coding, data science, automation, and optimization.

**AI Instruction:** Define inputs, outputs, steps, complexity, and edge cases.

**Prompt Template:**

```text
Design an algorithm to [task].
```

**Example Prompt:**

```text
Design an algorithm to deduplicate survey responses.
```


## Test Case Generation Pattern

**Description:** Create tests for code, workflows, or systems.

**Use When:** Use for validation and quality assurance.

**AI Instruction:** Generate normal, edge, and failure cases.

**Prompt Template:**

```text
Create test cases for [function/system].
```

**Example Prompt:**

```text
Create test cases for an AI photo tagging pipeline.
```


## Unit Test Pattern

**Description:** Generate unit tests for functions or modules.

**Use When:** Use for software development.

**AI Instruction:** Define expected outputs for known inputs.

**Prompt Template:**

```text
Write unit tests for [function] using [framework].
```

**Example Prompt:**

```text
Write pytest tests for this text normalization function.
```


## Regex Generation Pattern

**Description:** Create regular expressions for text matching.

**Use When:** Use for extraction, validation, and text cleaning.

**AI Instruction:** Specify target patterns, exclusions, and examples.

**Prompt Template:**

```text
Write a regex that matches [pattern] but not [exclusions].
```

**Example Prompt:**

```text
Write a regex to extract course codes like MATH C100.
```


## Data Cleaning Pattern

**Description:** Identify and fix data quality problems.

**Use When:** Use for analysis preparation and reporting.

**AI Instruction:** Find missing values, inconsistent labels, duplicates, and invalid values.

**Prompt Template:**

```text
Clean this dataset according to [rules].
```

**Example Prompt:**

```text
Clean this enrollment file and standardize term codes.
```


## Feature Engineering Pattern

**Description:** Suggest variables or transformations for modeling.

**Use When:** Use for predictive modeling and analytics.

**AI Instruction:** Create features that improve signal while avoiding leakage.

**Prompt Template:**

```text
Suggest feature engineering ideas for [modeling task].
```

**Example Prompt:**

```text
Suggest features for predicting fall-to-spring persistence.
```


# I. Agentic, Workflow, and Orchestration Patterns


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
Use the prior Coastline Compass design assumptions before revising Section D.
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


# J. Advanced Conceptual and Generative Patterns


## Taxonomy Construction Pattern

**Description:** Build a structured classification system.

**Use When:** Use for organizing concepts, tags, competencies, or strategies.

**AI Instruction:** Define categories, subcategories, criteria, and examples.

**Prompt Template:**

```text
Create a taxonomy of [domain] with definitions and examples.
```

**Example Prompt:**

```text
Create a taxonomy of AI prompt patterns.
```


## Framework Development Pattern

**Description:** Create an organized conceptual or practical framework.

**Use When:** Use for research papers, strategy, training, and implementation.

**AI Instruction:** Identify major components, relationships, assumptions, and applications.

**Prompt Template:**

```text
Develop a framework for [topic] including components and relationships.
```

**Example Prompt:**

```text
Develop a framework for shadow data governance.
```


## Conceptual Model Pattern

**Description:** Show relationships among ideas, constructs, or variables.

**Use When:** Use for theory development, research design, and scholarly work.

**AI Instruction:** Define constructs and specify relationships among them.

**Prompt Template:**

```text
Create a conceptual model showing how [constructs] relate.
```

**Example Prompt:**

```text
Create a conceptual model for AI literacy leading to AI fluency.
```


## Theory-Building Pattern

**Description:** Develop an explanatory theory.

**Use When:** Use for conceptual papers and scholarly exploration.

**AI Instruction:** Define constructs, mechanisms, propositions, and scope conditions.

**Prompt Template:**

```text
Develop a theory explaining [phenomenon].
```

**Example Prompt:**

```text
Develop a theory of shadow AI adoption in higher education.
```


## Model Comparison Pattern

**Description:** Compare conceptual, statistical, or operational models.

**Use When:** Use when selecting or explaining models.

**AI Instruction:** Compare assumptions, use cases, strengths, weaknesses, and outputs.

**Prompt Template:**

```text
Compare [models] across [criteria].
```

**Example Prompt:**

```text
Compare maturity models for AI governance.
```


## Construct Definition Pattern

**Description:** Define key concepts in a scholarly or technical way.

**Use When:** Use for research papers, instruments, frameworks, and theory.

**AI Instruction:** Define concept, boundaries, dimensions, and examples.

**Prompt Template:**

```text
Define the construct [term] for [context].
```

**Example Prompt:**

```text
Define AI fluency as a higher education construct.
```


## Operationalization Pattern

**Description:** Convert abstract concepts into measurable indicators.

**Use When:** Use for research design, evaluation, and assessment.

**AI Instruction:** Identify observable indicators, measures, and data sources.

**Prompt Template:**

```text
Operationalize [concept] into measurable indicators.
```

**Example Prompt:**

```text
Operationalize AI readiness for a college survey.
```


## Variable Mapping Pattern

**Description:** Link constructs to variables, measures, or data sources.

**Use When:** Use for research design, dashboards, and evaluation.

**AI Instruction:** Create construct-variable-measure mappings.

**Prompt Template:**

```text
Map constructs to variables and data sources.
```

**Example Prompt:**

```text
Map student engagement to LMS activity variables.
```


## Mechanism Identification Pattern

**Description:** Identify how and why an effect may occur.

**Use When:** Use for theory, causal analysis, and evaluation.

**AI Instruction:** Describe mediators, processes, and causal mechanisms.

**Prompt Template:**

```text
Identify mechanisms linking [cause] to [outcome].
```

**Example Prompt:**

```text
Identify mechanisms linking AI tutoring to student persistence.
```


## Causal Pathway Pattern

**Description:** Map the sequence from cause to outcome.

**Use When:** Use for logic models, theory of change, and evaluation.

**AI Instruction:** Show ordered steps and intermediate outcomes.

**Prompt Template:**

```text
Map the causal pathway from [input] to [outcome].
```

**Example Prompt:**

```text
Map the pathway from early alert to retention.
```


## Conceptual Synthesis Pattern

**Description:** Combine multiple ideas into a new framework.

**Use When:** Use for scholarly writing, theory-building, and innovation.

**AI Instruction:** Integrate concepts and identify a coherent synthesis.

**Prompt Template:**

```text
Synthesize [concepts] into a new framework.
```

**Example Prompt:**

```text
Synthesize AI literacy, AI fluency, and AI governance.
```


## Typology Pattern

**Description:** Create categories based on dimensions or types.

**Use When:** Use for conceptual classification and research frameworks.

**AI Instruction:** Define dimensions and derive types from combinations.

**Prompt Template:**

```text
Create a typology of [phenomenon].
```

**Example Prompt:**

```text
Create a typology of shadow AI behaviors.
```


## Continuum Pattern

**Description:** Place concepts along a developmental or maturity scale.

**Use When:** Use for learning progressions, capability models, and conceptual clarity.

**AI Instruction:** Define stages or positions along a progression.

**Prompt Template:**

```text
Create a continuum from [low level] to [high level].
```

**Example Prompt:**

```text
Create a continuum from AI awareness to AI fluency.
```


## Maturity Model Pattern

**Description:** Define levels of development or capability.

**Use When:** Use for organizational assessment and improvement planning.

**AI Instruction:** Create levels, descriptions, indicators, and advancement criteria.

**Prompt Template:**

```text
Create a maturity model for [capability].
```

**Example Prompt:**

```text
Create a maturity model for institutional AI governance.
```


## Lifecycle Pattern

**Description:** Organize a process from beginning to end.

**Use When:** Use for systems, projects, data, governance, and product development.

**AI Instruction:** Define phases, transitions, risks, and outputs.

**Prompt Template:**

```text
Create a lifecycle model for [process].
```

**Example Prompt:**

```text
Create a lifecycle model for AI tool adoption.
```


## Ecosystem Pattern

**Description:** Map actors, tools, relationships, and environments.

**Use When:** Use for socio-technical analysis and systems design.

**AI Instruction:** Identify stakeholders, technologies, data flows, incentives, and constraints.

**Prompt Template:**

```text
Map the ecosystem for [domain/system].
```

**Example Prompt:**

```text
Map the ecosystem of third-party education platforms and shadow data.
```


## Governance Model Pattern

**Description:** Define decision rights, roles, policies, and safeguards.

**Use When:** Use for AI, data, compliance, and institutional management.

**AI Instruction:** Specify who decides, who implements, who monitors, and what rules apply.

**Prompt Template:**

```text
Create a governance model for [system/process].
```

**Example Prompt:**

```text
Create a governance model for AI use in student services.
```


## Ethical Guardrail Pattern

**Description:** Integrate ethics, fairness, privacy, accountability, and safety.

**Use When:** Use for AI systems, student data, policy, and research.

**AI Instruction:** Identify risks and embed safeguards into the output.

**Prompt Template:**

```text
Add ethical guardrails for [AI/system/process].
```

**Example Prompt:**

```text
Add ethical guardrails to an AI advising chatbot design.
```


## Policy Translation Pattern

**Description:** Turn policy language into operational guidance.

**Use When:** Use for compliance implementation and training.

**AI Instruction:** Convert rules into actions, responsibilities, workflows, and examples.

**Prompt Template:**

```text
Translate this policy into operational guidance for [audience].
```

**Example Prompt:**

```text
Translate AI acceptable-use policy into faculty guidance.
```


## Research Agenda Pattern

**Description:** Generate future research questions, studies, and priorities.

**Use When:** Use for scholarly papers, grant planning, and research programs.

**AI Instruction:** Identify gaps, questions, methods, data sources, and priorities.

**Prompt Template:**

```text
Create a research agenda for [topic].
```

**Example Prompt:**

```text
Create a research agenda for AI fluency in community colleges.
```


---

# Recommended Pattern Combinations

## For Academic Writing

Use:

- Role or Persona Pattern
- Evidence-Grounded Pattern
- Citation-Constrained Pattern
- Literature Review Pattern
- Critique-and-Revise Pattern
- Verification Pattern

## For Administrative and Professional Writing

Use:

- Audience Targeting Pattern
- Tone Control Pattern
- Transformation Pattern
- Conciseness Pattern
- Clarity Enhancement Pattern
- Output Format Constraint Pattern

## For Grant Writing and Program Planning

Use:

- Context Injection Pattern
- Strategic Alignment Pattern
- Theory of Change Pattern
- Logic Model Pattern
- Risk-Mitigation Pattern
- Compliance Review Pattern

## For Data Science and Coding

Use:

- Direct Instruction Pattern
- Stepwise Decomposition Pattern
- Code Generation Pattern
- Debugging Pattern
- Test Case Generation Pattern
- Verification Pattern

## For Teaching and Learning

Use:

- Audience Targeting Pattern
- Layered Explanation Pattern
- Explanation-Then-Example Pattern
- Scaffolding Pattern
- Practice Problem Pattern
- Feedback Pattern

## For AI Agent Design

Use:

- Workflow Pattern
- Prompt Chaining Pattern
- Multi-Agent Pattern
- Agent Role Separation Pattern
- Tool-Use Pattern
- Human-in-the-Loop Pattern
- Governance Prompt Pattern

---

# Quality Control Checklist for Prompt Design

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

---

# Short Prompt Pattern Selection Guide

Use this quick guide when choosing patterns:

| Goal | Best Pattern Families |
|---|---|
| Explain something clearly | Teaching, audience, analogy, layered explanation |
| Rewrite text | Transformation, tone, clarity, conciseness |
| Make a decision | Decision support, scoring, tradeoff analysis |
| Review quality | Rubric, critique, QA, compliance, gap analysis |
| Ground in evidence | Evidence-grounded, citation, fact-checking |
| Build a system | Workflow, pipeline, multi-agent, governance |
| Create a theory or framework | Conceptual model, theory-building, taxonomy, maturity model |
| Structure data | Extraction, classification, schema, table, data dictionary |

---

# Final Guidance

Prompt patterning is best treated as structured task design. A strong prompt reduces ambiguity, defines the target output, provides relevant context, and includes quality controls. The strongest prompts are usually combinations of patterns, not single-pattern prompts.
