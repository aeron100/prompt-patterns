# Evidence, Source, and Grounding Patterns — full pattern entries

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
