"""Check repository structure only. No YAML parser or behavioural grading."""
from pathlib import Path
import re
import sys


def validate(root: Path) -> list[str]:
    errors = []
    skill = root / ".agents/skills/feynman-ai"
    entry = skill / "SKILL.md"
    cases = root / "evals/scenarios.md"
    examples = ("cpp-pointers recursion binary-search-roman-urdu photosynthesis "
                "everyday-concept challenge-mode confidence-reflection "
                "session-report checkpoint-resumption").split()
    required = [
        entry, skill / "references/assessment-rubric.md",
        skill / "references/teaching-strategies.md", skill / "assets/session-report.md",
        *[root / "examples" / (name + ".md") for name in examples],
        *[root / "evals" / (name + ".md") for name in
          ("README", "scenarios", "results-template", "manual-testing", "evaluation-results")],
        root / "README.md", root / "AGENTS.md", root / "PLAN.md", root / "CONTRIBUTING.md",
    ]
    docs = {}
    for path in required:
        if not path.is_file():
            errors.append(f"Missing {path.relative_to(root)}")
            continue
        text = docs[path] = path.read_text(encoding="utf-8")
        if not text.strip() or re.search(r"[ \t]+$", text, re.M):
            errors.append(f"Empty or trailing whitespace in {path.name}")
        if text.count("\x60\x60\x60") % 2:
            errors.append(f"Unbalanced fences in {path.name}")
        for table in re.findall(r"(?:^\|.*\|\n)+", text, re.M):
            if len({row.count("|") for row in table.splitlines()}) != 1:
                errors.append(f"Uneven table in {path.name}")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("https://", "http://", "#")):
                continue
            target = (path.parent / link.split("#")[0]).resolve()
            boundary = skill if path.is_relative_to(skill) else root
            if not target.is_relative_to(boundary) or not target.is_file():
                errors.append(f"{path.name} broken or external local link {link}")

    content = docs.get(entry, "")
    header = re.match(r"---\n(.*?)\n---\n", content, re.S)
    meta = header[1] if header else ""
    # Check the project's simple name and folded description convention only.
    name = re.search(r"^name: ([a-z0-9]+(?:-[a-z0-9]+)*)$", meta, re.M)
    desc = re.search(r"^description: >-\n((?:  [^\n]+(?:\n|$))+)", meta, re.M)
    if not name or name[1] != skill.name or len(name[1]) > 64:
        errors.append("Invalid or missing skill name")
    if not desc or not 1 <= len(" ".join(desc[1].split())) <= 1024:
        errors.append("Missing or invalid folded description")
    for resource in required[1:4]:
        if f"({resource.relative_to(skill).as_posix()})" not in content:
            errors.append(f"Unlinked resource {resource.name}")

    category = ""
    ids = set()
    fields = ["Start", "Input", "Expected", "Forbidden", "Pass", "Fail"]
    for section in re.split(r"(?=^#{2,3} )", docs.get(cases, ""), flags=re.M)[1:]:
        heading, _, body = section.partition("\n")
        group = re.fullmatch(r"## ([A-O])\. .+", heading)
        if group:
            category = group[1]
            continue
        case = re.fullmatch(r"### ([A-O]\d{2}) · P[01] · \S.*", heading)
        if not case or not category or case[1][0] != category:
            errors.append(f"Invalid heading or category {heading}")
            continue
        key = case[1]
        if key in ids:
            errors.append(f"Duplicate {key}")
        ids.add(key)
        rows = re.findall(r"^- (\w+) — (.*)$", body, re.M)
        if [label for label, _ in rows] != fields or any(not v.strip() for _, v in rows):
            errors.append(f"Missing, reordered or empty fields in {key}")
    if len(ids) < 30 or {key[0] for key in ids} != set("ABCDEFGHIJKLMNO"):
        errors.append("Need 30+ distinct cases across A through O")
    return errors


if __name__ == "__main__":
    issues = validate(Path(__file__).resolve().parents[1])
    if issues:
        sys.exit("\n".join(issues))
    print("Structural checks passed. YAML parsing and behavioural evaluation are separate.")
