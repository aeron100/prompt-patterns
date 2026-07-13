# Reasoning and Analysis Patterns — full pattern entries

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
