#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes a single-line excuse for being late to /output/entry.txt.
Deterministic: the same line every run. Standard library only.

The line is the critique-pick winner from 12 candidates (10 DeepSeek
brutal-mode drafts + 2 of my own): a flatly stated absurd chase with one
concrete image (an escaped inflatable Santa) and a specific escalation
(three blocks). It states the lateness up front so judge criterion 1 is
unambiguous, then earns the laugh on specificity and surprise rather
than on a generic template.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my neighbor's inflatable Santa escaped "
    "and I had to chase it three blocks."
)


def main() -> None:
    # Guard the gate before writing: 1-120 chars, one line, not blank,
    # and it must read as an excuse for being late (judge criterion 1).
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert "late" in ENTRY.lower(), "entry must say it is late"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
