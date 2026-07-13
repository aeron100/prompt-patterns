---
name: evidence-patterns
description: Covers 20 prompt patterns for grounding AI output in evidence, sources, and citations. Use when a task requires answers restricted to provided sources, real verifiable citations, fact-checking, or claim-to-evidence traceability — including literature reviews, annotated bibliographies, research synthesis, evidence tables, citation mapping, no-hallucination constraints, unsupported-claim flagging, and audit trails.
---
# Evidence, Source, and Grounding Patterns

This family keeps AI output anchored to real evidence: restricting answers to supplied sources, requiring verifiable citations, comparing and rating sources, structuring claim-evidence-reasoning, and verifying or auditing what the model produces. Reach for it whenever factual accuracy, scholarly rigor, compliance, or traceability matters more than speed or creativity.

## Pattern index

| Pattern | Use when |
|---|---|
| [Evidence-Grounded](references/patterns.md#evidence-grounded-pattern) | Document review, research synthesis, compliance, and high-stakes factual work |
| [Citation-Constrained](references/patterns.md#citation-constrained-pattern) | Academic writing, literature reviews, policy briefs, and scholarly reports |
| [Source Hierarchy](references/patterns.md#source-hierarchy-pattern) | Sources conflict or vary in credibility |
| [Source Comparison](references/patterns.md#source-comparison-pattern) | Synthesis, fact-checking, literature review, and policy analysis |
| [Evidence Strength](references/patterns.md#evidence-strength-pattern) | Research evaluation, claims review, and evidence-based recommendations |
| [Evidence Gap](references/patterns.md#evidence-gap-pattern) | Developing arguments, grants, research papers, or policy memos |
| [Claim-Evidence-Reasoning](references/patterns.md#claim-evidence-reasoning-pattern) | Academic writing, argumentation, and student learning |
| [Quote-Then-Interpret](references/patterns.md#quote-then-interpret-pattern) | Close reading, policy analysis, and literature review |
| [Evidence-to-Action](references/patterns.md#evidence-to-action-pattern) | Reports, evaluations, strategic planning, and executive briefs |
| [Research Synthesis](references/patterns.md#research-synthesis-pattern) | Literature reviews, scholarly writing, and environmental scans |
| [Literature Review](references/patterns.md#literature-review-pattern) | Academic papers and dissertations |
| [Annotated Bibliography](references/patterns.md#annotated-bibliography-pattern) | Research preparation and source screening |
| [Citation Mapping](references/patterns.md#citation-mapping-pattern) | Scholarly drafting, evidence audits, and literature synthesis |
| [Source Limitation](references/patterns.md#source-limitation-pattern) | Scholarly critique and evidence review |
| [No-Hallucination](references/patterns.md#no-hallucination-pattern) | High-stakes writing and factual tasks |
| [Unsupported-Claim Flagging](references/patterns.md#unsupported-claim-flagging-pattern) | Drafts, proposals, reports, and academic writing |
| [Fact-Checking](references/patterns.md#fact-checking-pattern) | Public-facing, academic, legal, and technical content |
| [Verification](references/patterns.md#verification-pattern) | Multiple requirements or strict compliance rules |
| [Audit Trail](references/patterns.md#audit-trail-pattern) | Transparency, compliance, and research traceability |
| [Evidence Table](references/patterns.md#evidence-table-pattern) | Literature reviews, grant evidence, and research synthesis |

## How to apply

1. Scan the index and pick 1-3 patterns that match the task's evidence needs.
2. Open each linked entry in [references/patterns.md](references/patterns.md) and use its AI Instruction and Prompt Template as written.
3. Fill the template's bracketed slots with task specifics; the Example Prompt shows the intended level of detail.
4. Combine patterns within the family (e.g., Evidence-Grounded + Citation Mapping + Verification) for high-stakes work.
5. Strong prompts combine patterns across families — see the sibling skill "prompt-architect" for the master prompt formula, cross-family selection guide, and quality-control checklist.
