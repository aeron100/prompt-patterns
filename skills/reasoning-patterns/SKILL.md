---
name: reasoning-patterns
description: Prompt patterns that structure how an AI reasons, analyzes, and explains — decomposing work, surfacing assumptions and uncertainty, and stress-testing conclusions. Use when a task needs step-by-step analysis, troubleshooting, diagnosis, or understanding of causes, risks, and tradeoffs (for turning analysis into a recommendation or plan deliverable, see planning-patterns); e.g. Stepwise Decomposition, Chain-of-Thought Request, Assumption Listing, Root Cause Analysis, Hypothesis Generation, Decision Tree, Tradeoff Analysis, or Failure Mode prompts.
---
# Reasoning and Analysis Patterns

This family of prompt patterns shapes how an AI thinks through a problem rather than what format it outputs. Reach for these when the quality of the analysis matters: planning and forecasting, diagnosing problems, weighing options, testing claims, or mapping causes and consequences. Each pattern forces a specific reasoning move — decompose, explain, hypothesize, compare, or stress-test — so the answer is transparent and correctable.

## Pattern index

| Pattern | Use when |
|---|---|
| [Stepwise Decomposition](references/patterns.md#stepwise-decomposition-pattern) | Planning, analysis, research design, troubleshooting, and review |
| [Chain-of-Thought Request](references/patterns.md#chain-of-thought-request-pattern) | Math, logic, complex tradeoffs, and conceptual analysis |
| [Reasoning Summary](references/patterns.md#reasoning-summary-pattern) | You want transparency but not a long process narrative |
| [Assumption Listing](references/patterns.md#assumption-listing-pattern) | Planning, forecasting, analysis, and recommendations |
| [Uncertainty Declaration](references/patterns.md#uncertainty-declaration-pattern) | High-stakes, evidence-limited, or complex questions |
| [What-If](references/patterns.md#what-if-pattern) | Planning, strategy, forecasting, and instructional scenarios |
| [Counterexample](references/patterns.md#counterexample-pattern) | Critical thinking, methodology, policy, and theory testing |
| [Boundary Condition](references/patterns.md#boundary-condition-pattern) | Research design, statistics, governance, and policy |
| [Causal Reasoning](references/patterns.md#causal-reasoning-pattern) | Problem analysis, research models, and program evaluation |
| [Root Cause Analysis](references/patterns.md#root-cause-analysis-pattern) | Operational problems, quality improvement, and troubleshooting |
| [Diagnostic](references/patterns.md#diagnostic-pattern) | Coding, systems, analytics, operations, or implementation barriers |
| [Hypothesis Generation](references/patterns.md#hypothesis-generation-pattern) | Exploring causes before evidence is complete |
| [Hypothesis Testing](references/patterns.md#hypothesis-testing-pattern) | After generating competing explanations |
| [Decision Tree](references/patterns.md#decision-tree-pattern) | Workflows, advising, troubleshooting, and eligibility rules |
| [Tradeoff Analysis](references/patterns.md#tradeoff-analysis-pattern) | Strategic decisions and resource allocation |
| [Sensitivity Analysis](references/patterns.md#sensitivity-analysis-pattern) | Forecasting, budgeting, risk analysis, and modeling |
| [Risk Analysis](references/patterns.md#risk-analysis-pattern) | Project planning, compliance, implementation, and governance |
| [Failure Mode](references/patterns.md#failure-mode-pattern) | Quality assurance, implementation planning, and red teaming |
| [Systems Thinking](references/patterns.md#systems-thinking-pattern) | Complex organizational or technical systems |
| [Second-Order Effects](references/patterns.md#second-order-effects-pattern) | Policy, strategy, technology adoption, and change management |

## How to apply

1. Scan the index above and pick 1-3 patterns that match the reasoning move the task needs.
2. Open the linked entry in [references/patterns.md](references/patterns.md) and follow its AI Instruction.
3. Adapt its Prompt Template, filling the bracketed slots with your specifics; the Example Prompt shows a filled-in version.
4. Combine freely: e.g. Assumption Listing + Tradeoff Analysis, or Hypothesis Generation followed by Hypothesis Testing.
5. Strong prompts combine patterns across families — see the sibling skill "prompt-architect" for the master prompt formula, the cross-family selection guide, and the quality-control checklist.
