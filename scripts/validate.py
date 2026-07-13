#!/usr/bin/env python3
"""Validate the prompt-patterns skill library structure and content.

Checks every skill under skills/: frontmatter validity, pattern counts,
index-table/anchor integrity, and banned (employer-specific) strings.
With --index, regenerates docs/PATTERN_INDEX.md from the references files.

Stdlib only. Exit code 0 = clean, 1 = problems found.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
INDEX_PATH = ROOT / "docs" / "PATTERN_INDEX.md"

META_SKILL = "prompt-architect"
FAMILY_SKILLS = {
    "framing-patterns": "Core Instruction and Framing",
    "reasoning-patterns": "Reasoning and Analysis",
    "evidence-patterns": "Evidence, Source, and Grounding",
    "writing-patterns": "Writing, Revision, and Communication",
    "critique-patterns": "Critique, Evaluation, and Quality Review",
    "planning-patterns": "Decision, Planning, and Strategy",
    "teaching-patterns": "Teaching, Learning, and Coaching",
    "data-patterns": "Data, Coding, and Structured Output",
    "agentic-patterns": "Agentic, Workflow, and Orchestration",
    "conceptual-patterns": "Advanced Conceptual and Generative",
}
EXPECTED_PATTERNS_PER_FAMILY = 20
BANNED = re.compile(r"coastline|starfish|nashville", re.IGNORECASE)
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def github_anchor(heading: str) -> str:
    """Approximate GitHub's heading-anchor algorithm."""
    anchor = heading.strip().lower()
    anchor = re.sub(r"[^\w\- ]", "", anchor, flags=re.UNICODE)
    anchor = anchor.replace(" ", "-")
    return anchor


def parse_frontmatter(text: str, path: Path) -> dict:
    if not text.startswith("---\n"):
        err(f"{path}: missing YAML frontmatter")
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        err(f"{path}: unterminated frontmatter")
        return {}
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def check_frontmatter(skill: str, text: str, path: Path) -> None:
    fields = parse_frontmatter(text, path)
    name = fields.get("name", "")
    desc = fields.get("description", "")
    if name != skill:
        err(f"{path}: frontmatter name '{name}' != directory name '{skill}'")
    if not NAME_RE.match(name or " "):
        err(f"{path}: name '{name}' violates naming rules")
    if not desc:
        err(f"{path}: missing description")
    elif len(desc) > 1024:
        err(f"{path}: description is {len(desc)} chars (max 1024)")


def pattern_entries(ref_text: str) -> list[str]:
    return re.findall(r"^## (.+ Pattern)\s*$", ref_text, flags=re.MULTILINE)


def check_family(skill: str) -> list[str]:
    skill_md = SKILLS_DIR / skill / "SKILL.md"
    ref_md = SKILLS_DIR / skill / "references" / "patterns.md"
    if not skill_md.exists():
        err(f"{skill}: missing SKILL.md")
        return []
    if not ref_md.exists():
        err(f"{skill}: missing references/patterns.md")
        return []

    skill_text = skill_md.read_text(encoding="utf-8")
    ref_text = ref_md.read_text(encoding="utf-8")
    check_frontmatter(skill, skill_text, skill_md)

    entries = pattern_entries(ref_text)
    if len(entries) != EXPECTED_PATTERNS_PER_FAMILY:
        err(f"{skill}: {len(entries)} pattern entries, expected {EXPECTED_PATTERNS_PER_FAMILY}")

    for entry in entries:
        block_match = re.search(
            rf"^## {re.escape(entry)}\s*$(.*?)(?=^## |\Z)", ref_text, flags=re.MULTILINE | re.DOTALL
        )
        block = block_match.group(1) if block_match else ""
        for field in ("**Description:**", "**Use When:**", "**AI Instruction:**",
                      "**Prompt Template:**", "**Example Prompt:**"):
            if field not in block:
                err(f"{skill}: entry '{entry}' missing field {field}")

    # Index table rows and link anchors
    links = re.findall(r"\[([^\]]+)\]\(references/patterns\.md#([A-Za-z0-9\-]+)\)", skill_text)
    if len(links) != EXPECTED_PATTERNS_PER_FAMILY:
        err(f"{skill}: SKILL.md index has {len(links)} pattern links, expected {EXPECTED_PATTERNS_PER_FAMILY}")
    valid_anchors = {github_anchor(e) for e in entries}
    for label, anchor in links:
        if anchor not in valid_anchors:
            err(f"{skill}: index link '{label}' -> #{anchor} matches no heading in references/patterns.md")

    for path, text in ((skill_md, skill_text), (ref_md, ref_text)):
        hit = BANNED.search(text)
        if hit:
            err(f"{path}: banned employer-specific string '{hit.group(0)}'")

    return entries


def check_meta() -> None:
    skill_md = SKILLS_DIR / META_SKILL / "SKILL.md"
    if not skill_md.exists():
        err(f"{META_SKILL}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    check_frontmatter(META_SKILL, text, skill_md)
    for family in FAMILY_SKILLS:
        if family not in text:
            err(f"{META_SKILL}: library map does not mention '{family}'")
    hit = BANNED.search(text)
    if hit:
        err(f"{skill_md}: banned employer-specific string '{hit.group(0)}'")


def use_when(ref_text: str, entry: str) -> str:
    block = re.search(
        rf"^## {re.escape(entry)}\s*$(.*?)(?=^## |\Z)", ref_text, flags=re.MULTILINE | re.DOTALL
    )
    if not block:
        return ""
    m = re.search(r"\*\*Use When:\*\*\s*(.+)", block.group(1))
    return m.group(1).strip() if m else ""


def generate_index(family_entries: dict[str, list[str]]) -> None:
    lines = [
        "# Pattern Index",
        "",
        "All patterns in the library, by family. Generated by `scripts/validate.py --index` — do not edit by hand.",
        "",
    ]
    total = 0
    for skill, title in FAMILY_SKILLS.items():
        entries = family_entries.get(skill, [])
        total += len(entries)
        ref_text = (SKILLS_DIR / skill / "references" / "patterns.md").read_text(encoding="utf-8")
        lines += [f"## {title} (`{skill}`)", "", "| Pattern | Use when |", "|---|---|"]
        for entry in entries:
            anchor = github_anchor(entry)
            uw = use_when(ref_text, entry).rstrip(".")
            lines.append(f"| [{entry}](../skills/{skill}/references/patterns.md#{anchor}) | {uw} |")
        lines.append("")
    lines.append(f"**Total: {total} patterns across {len(FAMILY_SKILLS)} families.**")
    INDEX_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {INDEX_PATH.relative_to(ROOT)} ({total} patterns)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", action="store_true", help="regenerate docs/PATTERN_INDEX.md")
    args = parser.parse_args()

    on_disk = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    expected = set(FAMILY_SKILLS) | {META_SKILL}
    for missing in sorted(expected - on_disk):
        err(f"missing skill directory: {missing}")
    for extra in sorted(on_disk - expected):
        err(f"unexpected skill directory: {extra}")

    family_entries = {skill: check_family(skill) for skill in FAMILY_SKILLS}
    check_meta()

    total = sum(len(v) for v in family_entries.values())
    if errors:
        print(f"FAIL — {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK — {len(expected)} skills, {total} patterns, all checks passed.")
    if args.index:
        generate_index(family_entries)
    return 0


if __name__ == "__main__":
    sys.exit(main())
