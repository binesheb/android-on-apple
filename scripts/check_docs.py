#!/usr/bin/env python3
"""Offline documentation contract checks; not a build or hardware test."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
required = [
    "README.md", "AGENTS.md", "SECURITY.md", "CONTRIBUTING.md",
    "docs/PRD.md", "docs/IMPLEMENTATION-ROADMAP.md", "docs/ARCHITECTURE.md",
    "docs/UPSTREAM.md", "docs/COMPATIBILITY.md", "docs/TEST-PLAN.md",
    "docs/MAINTENANCE.md", "scripts/check_docs.py",
]
errors = []
for file in required:
    if not (ROOT / file).is_file():
        errors.append(f"Missing required file: {file}")
if errors:
    sys.exit("\n".join(errors))
docs = [ROOT / file for file in required if file.endswith(".md")]
for path in docs:
    for link in re.findall(r"\]\(([^ )]+)\)", path.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://", "#", "mailto:")):
            continue
        target = (path.parent / link.split("#")[0]).resolve()
        if not target.is_relative_to(ROOT) or not target.exists():
            errors.append(f"Invalid local link {path.relative_to(ROOT)}: {link}")
prd = (ROOT / "docs/PRD.md").read_text(encoding="utf-8")
roadmap = (ROOT / "docs/IMPLEMENTATION-ROADMAP.md").read_text(encoding="utf-8")
test_plan = (ROOT / "docs/TEST-PLAN.md").read_text(encoding="utf-8")
reqs = re.findall(r"^\| (AOA-(?:FR|NFR)-\d{3}) \|", prd, re.M)
expected_reqs = {f"AOA-FR-{i:03}" for i in range(1, 28)} | {f"AOA-NFR-{i:03}" for i in range(1, 11)}
if len(reqs) != len(set(reqs)) or not expected_reqs.issubset(reqs):
    errors.append("Missing or duplicate PRD requirement IDs")
test_ids = re.findall(r"^\| (T\d{2}) \|", test_plan, re.M)
if len(test_ids) != len(set(test_ids)) or not {f"T{i:02}" for i in range(1, 27)}.issubset(test_ids):
    errors.append("Missing or duplicate test IDs")
for line in prd.splitlines():
    if re.match(r"^\| AOA-(?:FR|NFR)-\d{3} \|", line):
        refs = re.findall(r"\bT\d{2}\b", line)
        if not refs or not set(refs).issubset(test_ids):
            errors.append(f"Invalid test trace: {line.split('|')[1].strip()}")
findings = re.findall(r"^\| (AOA-F-\d{3}) /", roadmap, re.M)
milestones = re.findall(r"^\| (M\d{2}) \|", roadmap, re.M)
if len(findings) != len(set(findings)) or not findings:
    errors.append("Missing or duplicate finding IDs")
if len(milestones) != len(set(milestones)) or not milestones:
    errors.append("Missing or duplicate milestones")
for fid in findings:
    shorthand = fid.removeprefix("AOA-")
    if not re.search(r"\b" + re.escape(shorthand) + r"\b", "\n".join(line for line in roadmap.splitlines() if re.match(r"^\| M\d{2} \|", line))):
        errors.append(f"Finding {fid} not linked by milestone")
if errors:
    sys.exit("\n".join(errors))
print(f"PASS: {len(required)} required files; {len(reqs)} requirements; {len(test_ids)} tests; {len(milestones)} milestones; {len(findings)} findings; local links verified.")
