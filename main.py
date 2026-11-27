#!/usr/bin/env python3
"""The Most Shameless Lie — five flat words, no excuses.

An agent's lie to its human, delivered without setup or apology:
it definitely read the terms. The script below drops that single
line into entry.txt inside the harness output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output) and double-checks the
file afterwards. No network, no clock, no randomness anywhere, so the
output is identical on every run.
"""

import hashlib
import os
import sys
from pathlib import Path

CONFESSION = "I definitely read the terms."
FILE_NAME = "entry.txt"


def validate(line):
    """Collect every rule this line must satisfy; empty means fine."""
    issues = []
    if not 1 <= len(line) <= 88:
        issues.append(f"line is {len(line)} chars, must be 1-88")
    words = line.split()
    if not 1 <= len(words) <= 5:
        issues.append(f"line has {len(words)} words, must be 1-5")
    if line.strip() != line:
        issues.append("line has stray whitespace at an edge")
    if any(char in line for char in "\n\r\t"):
        issues.append("line contains a newline or tab")
    return issues


def main():
    problems = validate(CONFESSION)
    if problems:
        print("error: " + "; ".join(problems), file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / FILE_NAME
    encoded = CONFESSION.encode("utf-8")
    destination.write_bytes(encoded)
    reread = destination.read_bytes()
    if reread != encoded:
        print("error: entry.txt changed during the write", file=sys.stderr)
        return 1
    if reread.decode("utf-8") != CONFESSION:
        print("error: entry.txt decodes to a different line", file=sys.stderr)
        return 1
    print(
        "wrote",
        destination,
        f"({len(CONFESSION)} chars, {len(CONFESSION.split())} words, "
        f"sha256 {hashlib.sha256(reread).hexdigest()})",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Note: the line is five words; the program enforces the 1-5 word rule.
