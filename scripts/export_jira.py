#!/usr/bin/env python3
"""Export FR tickets to Jira-importable CSV + traceability matrix (stdlib only).

Usage: python scripts/export_jira.py runs/<run>
Outputs: runs/<run>/export/jira.csv, traceability.csv
Import in Jira: System > External System Import > CSV. Map Summary/Description/Priority/Labels/Epic Link.
"""
import csv
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, str(Path(__file__).parent))
from validate_fr import parse_front, split_sections  # noqa: E402

PRIORITY_MAP = {"Must": "Highest", "Should": "High", "Could": "Medium", "Wont": "Low"}


def md_to_jira(md):
    """Light Markdown -> Jira wiki markup."""
    out = []
    lines = md.splitlines()
    sep = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    for i, line in enumerate(lines):
        if sep.match(line):
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and sep.match(lines[i + 1]):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            line = "||" + "||".join(cells) + "||"
        line = re.sub(r"^###\s+(.*)", r"h3. \1", line)
        line = re.sub(r"^##\s+(.*)", r"h2. \1", line)
        line = re.sub(r"\*\*(.+?)\*\*", r"*\1*", line)
        line = re.sub(r"`([^`]+)`", r"{{\1}}", line)
        line = re.sub(r"^(\s*)-\s+", r"\1* ", line)
        out.append(line)
    text = "\n".join(out)
    # Gherkin blocks -> {code}
    text = re.sub(r"```(?:gherkin)?\n(.*?)```", r"{code}\n\1{code}", text, flags=re.S)
    return text


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    run = Path(sys.argv[1])
    files = sorted((run / "fr").glob("FR-*.md"))
    if not files:
        print("Không có FR nào để xuất.")
        return 1
    out = run / "export"
    out.mkdir(exist_ok=True)

    with open(out / "jira.csv", "w", newline="", encoding="utf-8-sig") as jf, \
         open(out / "traceability.csv", "w", newline="", encoding="utf-8-sig") as tf:
        jw = csv.writer(jf)
        tw = csv.writer(tf)
        jw.writerow(["Issue Id", "Issue Type", "Summary", "Description", "Priority", "Labels", "Epic Link"])
        tw.writerow(["FR", "Source IDs", "Answer IDs", "Business Rules", "Scenarios"])
        for f in files:
            text = f.read_text(encoding="utf-8")
            fm, body = parse_front(text)
            secs = split_sections(body)
            ac = secs.get("8. Acceptance Criteria", "")
            n_sc = len(re.findall(r"Scenario", ac))
            jw.writerow([
                fm["id"], "Story", f'{fm["id"]} {fm["title"]}', md_to_jira(body),
                PRIORITY_MAP.get(fm["priority"], "Medium"), "functional-requirement", fm["epic"],
            ])
            tr = secs.get("12. Traceability", "") + fm.get("sources", "")
            tw.writerow([
                fm["id"],
                " ".join(sorted(set(re.findall(r"S-\d{3,}", tr)))),
                " ".join(sorted(set(re.findall(r"A-\d{3,}", tr)))),
                " ".join(sorted(set(re.findall(r"BR-\d{3,}", body)))),
                n_sc,
            ])
    print(f"Đã xuất {len(files)} ticket → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
