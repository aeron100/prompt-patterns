# Data, Coding, and Structured Output Patterns — full pattern entries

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
