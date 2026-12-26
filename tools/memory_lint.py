#!/usr/bin/env python3
"""memory_lint.py: the built-in checks for a Little Brother memory system.

Run it against a filled memory directory before committing, and in CI if you
keep your filled copy in a private repo. It enforces three rules from
rules/CORE_RULES.md:

1. Budget: MEMORY.md stays under its size budget (default 32 KB). Hitting the
   budget forces a prune or a split into case files, never a bigger file.
2. Secrets: no credential-shaped values in any text file. Passwords, API
   keys, tokens, private keys, card numbers, and government ID numbers never
   belong in memory files or commits.
3. Fact hygiene (warnings only): entries in MEMORY.md that state a specific
   quantity, balance, deadline, or date should carry a source and a date in
   the entry itself. Lines that look actionable but carry neither are flagged
   for a human to judge. Narrative color needs no citation, so these are
   warnings, never failures.

Usage:
    python3 tools/memory_lint.py [MEMORY_DIR] [--budget-kb 32] [--strict]
    python3 tools/memory_lint.py --self-test

Exit codes: 0 = clean (warnings allowed unless --strict), 1 = failures,
2 = usage or IO error.
"""

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SECRET_PATTERNS = [
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("generic API key assignment", re.compile(
        r"(?i)\b(?:api[_-]?key|apikey|secret|token|passwd|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("bearer token", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._\-]{20,}")),
    ("US SSN shape", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("payment card shape", re.compile(r"\b(?:\d[ -]?){15}\d\b")),
    ("PEM certificate/key file reference with body", re.compile(r"-----BEGIN CERTIFICATE-----")),
]

TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".csv", ".sh", ".py"}

DATE_HINT = re.compile(r"\b(?:19|20)\d{2}-\d{2}-\d{2}\b|\b(?:19|20)\d{2}\b")
SOURCE_HINT = re.compile(
    r"(?i)\b(?:source|per|according to|from|via|confirmed|recorded|stated|sent|filed|reported|words|supplied|shown)\b")
ACTIONABLE_HINT = re.compile(
    r"(?i)(?:\$\s?\d|\b\d{1,3}(?:,\d{3})+(?:\.\d{2})?\b|\bdeadline\b|\bdue\b|\bbalance\b|\bcase\s?(?:no\.?|number|#)\b|\bexpires?\b)")


def luhn_ok(digits: str) -> bool:
    total = 0
    alt = False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        alt = not alt
    return total % 10 == 0


def scan_secrets(root: Path):
    failures = []
    self_path = Path(__file__).resolve()
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if ".git" in path.parts:
            continue
        if path.resolve() == self_path:
            continue  # the scanner's own pattern strings would flag themselves
        try:
            text = path.read_text(encoding="utf-8", errors="strict")
        except (UnicodeDecodeError, OSError):
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for name, pattern in SECRET_PATTERNS:
                for m in pattern.finditer(line):
                    if name == "payment card shape":
                        digits = re.sub(r"\D", "", m.group(0))
                        if len(digits) not in (15, 16) or not luhn_ok(digits):
                            continue
                    if name == "US SSN shape":
                        area = int(m.group(0)[:3])
                        if area == 0 or area == 666 or area >= 900:
                            continue
                    failures.append(f"{path}:{lineno}: secret-shaped value ({name})")
    return failures


def section_sizes(memory_md: Path):
    """Byte size of each '## ' section of MEMORY.md, largest first."""
    text = memory_md.read_text(encoding="utf-8", errors="strict")
    sections = []
    current_name, current_lines = "(preamble)", []
    for line in text.splitlines(keepends=True):
        if line.startswith("## "):
            if current_lines:
                sections.append((current_name, sum(len(l.encode("utf-8")) for l in current_lines)))
            current_name, current_lines = line[3:].strip(), [line]
        else:
            current_lines.append(line)
    if current_lines:
        sections.append((current_name, sum(len(l.encode("utf-8")) for l in current_lines)))
    return sorted(sections, key=lambda s: -s[1])


def check_budget(memory_md: Path, budget_kb: int):
    size = memory_md.stat().st_size
    limit = budget_kb * 1024
    if size > limit:
        top = "; ".join(f"{name} {n} B" for name, n in section_sizes(memory_md)[:4])
        return [f"{memory_md}: {size} bytes exceeds the {budget_kb} KB budget "
                f"({limit} bytes). Prune it or split detail into case files. "
                f"Largest sections: {top}. Split the largest section's detail "
                f"into topic or case files and leave a one-line pointer."]
    return []


def check_fact_hygiene(memory_md: Path):
    warnings = []
    in_section = ""
    for lineno, line in enumerate(memory_md.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## "):
            in_section = line[3:].strip()
            continue
        if not line.startswith("- ") or len(line) < 25:
            continue
        if in_section.lower().startswith(("holds", "detail")):
            continue
        body = line[2:]
        if ACTIONABLE_HINT.search(body) and not (DATE_HINT.search(body) and SOURCE_HINT.search(body)):
            warnings.append(
                f"{memory_md}:{lineno}: actionable-looking entry with no source+date "
                f"in the entry: {body[:90]}")
    return warnings


def lint(root: Path, budget_kb: int):
    failures, warnings = [], []
    memory_md = root / "MEMORY.md"
    if memory_md.is_file():
        failures += check_budget(memory_md, budget_kb)
        size = memory_md.stat().st_size
        if size > 0.9 * budget_kb * 1024 and size <= budget_kb * 1024:
            top = "; ".join(f"{name} {n} B" for name, n in section_sizes(memory_md)[:3])
            warnings.append(
                f"{memory_md}: {size} bytes is over 90% of the {budget_kb} KB budget. "
                f"Largest sections: {top}. A split is coming due; draft it before it fails.")
        warnings += check_fact_hygiene(memory_md)
    else:
        warnings.append(f"{memory_md}: not found (skipping budget and hygiene checks)")
    failures += scan_secrets(root)
    return failures, warnings


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        # Clean fixture: small MEMORY.md, sourced facts, no secrets. Must pass.
        (root / "MEMORY.md").write_text(
            "# MEMORY.md\n\n## Personal, finance, legal\n\n"
            "- Car loan balance $4,210 as of 2026-11-30, per the November statement she supplied.\n"
            "- Tuesdays are her day off (her words, recorded 2026-10-02).\n",
            encoding="utf-8")
        failures, _ = lint(root, 32)
        assert not failures, f"clean fixture failed: {failures}"

        # Dirty fixture 1: planted secret. Must be caught.
        (root / "notes.md").write_text('api_key = "sk-live-9f8e7d6c5b4a3210"\n', encoding="utf-8")
        failures, _ = lint(root, 32)
        assert any("secret-shaped" in f for f in failures), "planted secret was NOT caught"

        # Dirty fixture 2: over-budget MEMORY.md. Must be caught.
        (root / "notes.md").unlink()
        (root / "MEMORY.md").write_text("# MEMORY.md\n" + ("- filler line\n" * 3000), encoding="utf-8")
        failures, _ = lint(root, 32)
        assert any("exceeds" in f for f in failures), "over-budget MEMORY.md was NOT caught"

        # Negative control for the card check: a Luhn-invalid 16-digit string
        # must NOT be flagged as a card.
        (root / "MEMORY.md").write_text("# MEMORY.md\n\n- Reference 1234 5678 9012 3456 in a note.\n",
                                        encoding="utf-8")
        failures, _ = lint(root, 32)
        assert not any("payment card" in f for f in failures), "Luhn-invalid number wrongly flagged"

    print("self-test: PASS (clean fixture passes; planted secret caught; "
          "over-budget caught; Luhn-invalid number ignored)")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Lint a Little Brother memory directory.")
    parser.add_argument("memory_dir", nargs="?", default="memory",
                        help="Directory holding MEMORY.md and the other memory files (default: memory)")
    parser.add_argument("--budget-kb", type=int, default=32, help="MEMORY.md size budget in KB (default: 32)")
    parser.add_argument("--strict", action="store_true", help="Treat fact-hygiene warnings as failures")
    parser.add_argument("--self-test", action="store_true", help="Run the built-in fixture tests and exit")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    root = Path(args.memory_dir)
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 2

    failures, warnings = lint(root, args.budget_kb)
    for w in warnings:
        print(f"WARNING: {w}")
    for f in failures:
        print(f"FAIL: {f}")
    if failures or (args.strict and warnings):
        print(f"memory_lint: {len(failures)} failure(s), {len(warnings)} warning(s)")
        return 1
    print(f"memory_lint: clean ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
