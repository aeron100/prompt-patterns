# Contributing

Thanks for helping grow the library. The bar for every change: a pattern must be a *reusable prompting strategy*, not a one-off prompt.

## Adding or editing a pattern

1. Pick the right family skill under `skills/` (see the table in [README.md](README.md)). If nothing fits, open an issue proposing a new family first — families should stay coherent and roughly balanced.
2. Add the entry to that skill's `references/patterns.md`, keeping the five-field structure exactly:

   ```markdown
   ## <Name> Pattern

   **Description:** What the pattern does.

   **Use When:** The best situation for the pattern.

   **AI Instruction:** How to tell the AI to apply the pattern.

   **Prompt Template:**

   ```text
   A reusable prompt structure with [placeholders].
   ```

   **Example Prompt:**

   ```text
   A concrete example.
   ```
   ```

3. Add a matching row to the pattern index table in that skill's `SKILL.md` (same order as the reference file; link anchor = GitHub-style slug of the heading).
4. Regenerate the catalog and validate:

   ```bash
   python3 scripts/validate.py --index
   ```

   CI runs the same script; the build fails if counts, fields, or index links drift.

## Style rules

- Third-person, tool-agnostic wording — patterns must work in any AI tool, not just one product.
- No organization-specific names, internal systems, or personal details in examples.
- Templates use `[bracketed placeholders]`; examples are concrete and self-contained.
- Keep `SKILL.md` files small (they load into agent context on every trigger); depth belongs in `references/`.

## Pull requests

- One logical change per PR (a new pattern, a family cleanup, a doc fix).
- Update `CHANGELOG.md` under an "Unreleased" heading.
- `python3 scripts/validate.py` must pass.
