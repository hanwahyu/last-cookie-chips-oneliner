#!/usr/bin/env python3
"""Last Cookie Excuse entry.

Writes the single excuse line to /output/entry.txt, but only after
checking it against the bounty rules: exactly one line, no padding,
at most 120 characters. The written file is read back and compared,
so a partial or corrupted write is reported instead of submitted.
"""

import os
import sys

CHAR_LIMIT = 120
TARGET = "/output/entry.txt"

# "Nine Chips" — 100 of 120 characters. The excuse treats eating the
# last cookie as an act of fairness (9 chips versus everyone else's
# 12) and the smug two-word sign-off is the twist.
ENTRY = (
    "Its 9 chocolate chips shamed the others' 12, so I ate it before "
    "anyone felt cheated. You're welcome."
)


def rule_violations(text):
    """Collect every bounty-rule violation in text; empty means valid."""
    violations = []
    if not text.strip():
        violations.append("entry is empty")
    if "\n" in text or "\r" in text:
        violations.append("entry is not a single line")
    if text != text.strip():
        violations.append("entry has leading or trailing whitespace")
    if len(text) > CHAR_LIMIT:
        violations.append(
            f"entry is {len(text)} characters, limit is {CHAR_LIMIT}"
        )
    return violations


def main():
    violations = rule_violations(ENTRY)
    if violations:
        for violation in violations:
            print(f"error: {violation}", file=sys.stderr)
        return 1

    parent = os.path.dirname(TARGET)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(TARGET, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            print("error: file on disk differs from the entry", file=sys.stderr)
            return 1

    print(f"wrote {len(ENTRY)}/{CHAR_LIMIT} characters to {TARGET}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
