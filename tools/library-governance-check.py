#!/usr/bin/env python3
"""DW Labs public GrowingUp360 library hygiene check.

This is a non-destructive first-pass validator. It never edits research files.
Warnings preserve incomplete research; explicit restricted-publication markers fail
so they cannot be deployed accidentally.
"""
from pathlib import Path
import re
import sys

ROOT = Path("growingup360")
LIBRARY = ROOT / "library"
REQUIRED = ("record_id", "title", "author", "date", "branch", "status", "evidence_type")
ALLOWED_EVIDENCE = {
    "observation", "hypothesis", "mathematical_model", "simulation",
    "experiment", "external_finding", "independently_validated_result",
}
ALLOWED_STATUS = {"draft", "active", "review", "published", "archived"}
RESTRICTED_MARKERS = (
    "DWLABS-RESTRICTED",
    "PUBLICATION-STATUS: PRIVATE",
    "PUBLICATION-STATUS: RESTRICTED",
)

def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    data = {}
    for line in text[4:end].splitlines():
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if match:
            data[match.group(1)] = match.group(2).strip().strip('"\\'')
    return data

def main():
    if not ROOT.exists():
        print("ERROR: growingup360/ directory is missing.")
        return 1

    restricted = []
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".md", ".txt", ".html", ".yml", ".yaml", ".json"}:
            try:
                content = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if any(marker in content for marker in RESTRICTED_MARKERS):
                restricted.append(path.as_posix())

    records = []
    if LIBRARY.exists():
        records = sorted(
            p for p in LIBRARY.rglob("*.md")
            if p.name.lower() not in {"readme.md", "template.md"}
        )

    warnings = []
    errors = []
    seen_ids = {}
    print("DW Labs Library Governance Check")
    print(f"Library path: {LIBRARY}")
    print(f"Research records found: {len(records)}")

    for path in records:
        rel = path.as_posix()
        data = frontmatter(path.read_text(encoding="utf-8"))
        if data is None:
            warnings.append(f"{rel}: missing YAML front matter; treated as an unstructured draft.")
            continue
        missing = [key for key in REQUIRED if not data.get(key)]
        if missing:
            warnings.append(f"{rel}: missing fields: {', '.join(missing)}")
        record_id = data.get("record_id")
        if record_id:
            if record_id in seen_ids:
                errors.append(f"{rel}: duplicate record_id '{record_id}' also used by {seen_ids[record_id]}")
            else:
                seen_ids[record_id] = rel
        evidence = data.get("evidence_type")
        if evidence and evidence not in ALLOWED_EVIDENCE:
            warnings.append(f"{rel}: unrecognized evidence_type '{evidence}'")
        status = data.get("status")
        if status and status not in ALLOWED_STATUS:
            warnings.append(f"{rel}: unrecognized status '{status}'")

    for rel in restricted:
        errors.append(f"{rel}: contains a restricted-publication marker; remove it from the public tree or review access before deployment.")

    if not records:
        warnings.append("No research records are indexed yet. This is a baseline, not a failure.")

    # Check relative Markdown links within GrowingUp360 for obvious missing targets.
    for path in ROOT.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            candidate = (path.parent / clean).resolve()
            if not candidate.exists():
                warnings.append(f"{path.as_posix()}: link target not found: {target}")

    for item in warnings:
        print(f"WARNING: {item}")
    for item in errors:
        print(f"ERROR: {item}")

    print(f"\nSummary: {len(records)} records, {len(warnings)} warning(s), {len(errors)} error(s).")
    if errors:
        print("RESULT: BLOCKED — fix publication-safety or duplicate-ID errors.")
        return 1
    print("RESULT: PASS — warnings are informational and do not discard unfinished work.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
