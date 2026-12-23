#!/usr/bin/env python3
"""Check IDs, evidence citations, and links in the SecondStart specifications.

Usage: python3 scripts/check_spec.py   (exits 1 if any problem is found)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIREMENT = r"SS-[A-Z]+-\d{3}"
DEFINITIONS = {
    "E": "spec/evidence-register.md",
    "G": "spec/conflicts-and-gaps.md",
    "A": "docs/assumptions-and-open-questions.md",
    "Q": "docs/assumptions-and-open-questions.md",
    "D": "docs/decisions.md",
    "P": "docs/decisions.md",
    "SS": "spec/requirements.md",
}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(text, pattern):
    """Return the cells of each table row whose first cell matches pattern."""
    found = []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if line.startswith("|") and re.fullmatch(pattern, cells[0]):
            found.append(cells)
    return found


def spec_files():
    files = [ROOT / "README.md", ROOT / "ideation/README.md"]
    for folder in ("docs", "spec", "profiles", "examples"):
        files += sorted((ROOT / folder).rglob("*.md"))
    return files


def main():
    problems = []

    defined = {}
    for prefix, path in DEFINITIONS.items():
        pattern = REQUIREMENT if prefix == "SS" else prefix + r"\d{3}"
        ids = [row[0] for row in rows(read(path), pattern)]
        problems += [f"{path}: {i} is defined twice" for i in sorted(set(ids)) if ids.count(i) > 1]
        defined[prefix] = set(ids)
    all_ids = set().union(*defined.values())

    # Every source file is registered, and every registered file exists.
    register = {row[0]: row[1].strip("`") for row in rows(read(DEFINITIONS["E"]), r"E\d{3}")}
    sources = {p.name for p in (ROOT / "ideation").iterdir()} - {"README.md", ".gitkeep"}
    problems += [f"ideation/{n}: not in the evidence register" for n in sorted(sources - set(register.values()))]
    problems += [f"evidence register: missing file {n}" for n in sorted(set(register.values()) - sources)]

    sections = {}
    for evidence_id, name in register.items():
        if name in sources:
            headings = re.findall(r"^#{1,2} \**(\d+)\. ", read(f"ideation/{name}"), re.M)
            sections[evidence_id] = set(headings)

    for path in spec_files():
        text = path.read_text(encoding="utf-8")
        name = path.relative_to(ROOT)
        for used in sorted(set(re.findall(rf"\b(?:[EAQDGP]\d{{3}}|{REQUIREMENT})\b", text)) - all_ids):
            problems.append(f"{name}: {used} is not defined")
        for evidence_id, number in sorted(set(re.findall(r"\b(E\d{3}) §(\d+)", text))):
            if evidence_id in sections and number not in sections[evidence_id]:
                problems.append(f"{name}: {evidence_id} has no section {number}")
        for link in re.findall(r"\]\(([^)#\s]+)", text):
            if "://" not in link and not (path.parent / link).exists():
                problems.append(f"{name}: broken link {link}")

    # Requirements and matrix cover the same IDs, and each requirement has a basis.
    matrix = {row[0]: row for row in rows(read("spec/traceability-matrix.md"), REQUIREMENT)}
    for missing in sorted(defined["SS"] ^ set(matrix)):
        problems.append(f"{missing}: present in only one of requirements.md and traceability-matrix.md")
    for row in rows(read(DEFINITIONS["SS"]), REQUIREMENT):
        cited = re.findall(r"E\d{3} §\d+", row[2])
        positions = matrix.get(row[0], ["", ""])[1]
        if not cited and not (row[2] == "Owner direction" and "P" in positions):
            problems.append(f"{row[0]}: no section-level evidence or owner direction")

    traced = set(re.findall(r"\bP\d{3}\b", read("spec/traceability-matrix.md")))
    problems += [f"{p}: position not traced to any requirement" for p in sorted(defined["P"] - traced)]

    for problem in problems:
        print(problem)
    print(f"{len(problems)} problem(s); {len(defined['SS'])} requirements checked")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
