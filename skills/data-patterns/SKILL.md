---
name: data-patterns
description: Prompt patterns for data work, coding, and machine-readable output — classifying, extracting, normalizing, and structuring information, plus generating and improving code. Use when tagging or categorizing items, extracting fields from text, enforcing JSON/schema-constrained or CSV output, building tables or data dictionaries, generating or reviewing code, debugging errors, writing regex or unit tests, cleaning datasets, or engineering features for modeling. Includes patterns such as Classification, Extraction, JSON / Schema-Constrained, CSV Output, Code Generation, Debugging, Regex Generation, and Data Cleaning.
---
# Data, Coding, and Structured Output Patterns

This family covers prompts that turn messy input into structured, machine-usable output and prompts that produce or improve code. Reach for it when the deliverable is categorized, extracted, or normalized data; a specific output format (JSON, CSV, table, data dictionary); or code artifacts — generation, explanation, review, debugging, tests, regex, cleaning, and feature engineering.

## Pattern index

| Pattern | Use when |
|---|---|
| [Classification](references/patterns.md#classification-pattern) | Survey coding, triage, tagging, and qualitative analysis |
| [Extraction](references/patterns.md#extraction-pattern) | Pulling fields from documents, emails, transcripts, research articles, and forms |
| [Tagging](references/patterns.md#tagging-pattern) | Content management, media, LMS, and datasets |
| [Canonicalization](references/patterns.md#canonicalization-pattern) | Messy labels, names, departments, and categories |
| [Normalization](references/patterns.md#normalization-pattern) | Data preparation and text cleanup |
| [JSON / Schema-Constrained](references/patterns.md#json--schema-constrained-pattern) | Automation, extraction, APIs, and structured workflows |
| [CSV Output](references/patterns.md#csv-output-pattern) | Spreadsheet import and data workflows |
| [Table Construction](references/patterns.md#table-construction-pattern) | Comparison, mapping, and structured summaries |
| [Data Dictionary](references/patterns.md#data-dictionary-pattern) | Analytics, dashboards, databases, and research datasets |
| [Code Generation](references/patterns.md#code-generation-pattern) | Scripts, functions, automation, and analysis |
| [Code Explanation](references/patterns.md#code-explanation-pattern) | Learning, debugging, documentation, and review |
| [Code Review](references/patterns.md#code-review-pattern) | Software quality and learning |
| [Debugging](references/patterns.md#debugging-pattern) | Code fails or behaves unexpectedly |
| [Pseudocode](references/patterns.md#pseudocode-pattern) | Planning algorithms or communicating technical workflows |
| [Algorithm Design](references/patterns.md#algorithm-design-pattern) | Coding, data science, automation, and optimization |
| [Test Case Generation](references/patterns.md#test-case-generation-pattern) | Validation and quality assurance |
| [Unit Test](references/patterns.md#unit-test-pattern) | Software development |
| [Regex Generation](references/patterns.md#regex-generation-pattern) | Extraction, validation, and text cleaning |
| [Data Cleaning](references/patterns.md#data-cleaning-pattern) | Analysis preparation and reporting |
| [Feature Engineering](references/patterns.md#feature-engineering-pattern) | Predictive modeling and analytics |

## How to apply

1. Scan the index and pick the 1-3 patterns that match the task; most data prompts need one structuring pattern plus one format pattern.
2. Open the linked entry in [references/patterns.md](references/patterns.md) and follow its AI Instruction while filling in its Prompt Template.
3. Be explicit about categories, fields, columns, schemas, or rules — these patterns work best when the target structure is fully specified up front.
4. Strong prompts combine patterns across families (role, context, quality control) — see the sibling skill `prompt-architect` for the master prompt formula, cross-family selection guide, and quality-control checklist.
