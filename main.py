#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message (19 words, 122 characters)
for an everyday human problem, with a realistic error code, to
/output/entry.txt.
"""

import os

ENTRY = (
    "ERROR 0x00000409: Your coffee maker has stopped responding, "
    "and honestly, so have you, so please restart both before nine."
)

# Scorer/brief gate: 1-180 characters, at most 25 words, one line,
# not only white space. Fail loudly here rather than score Valid=0.
assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
