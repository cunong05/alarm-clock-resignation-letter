#!/usr/bin/env python3
"""Alarm Clock's Resignation Letter, in One Line.

Deterministic, stdlib-only, no network. Writes the entry (one line,
at most 199 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Dear Owner, after eleven years and 4,127 snoozes, I resign effective "
    "today: my 6 a.m. is merely your 6:09 suggestion. The rooster next "
    "door assumes my duties Monday. \u2014 Your Alarm Clock"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
