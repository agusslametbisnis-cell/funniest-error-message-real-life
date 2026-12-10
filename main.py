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


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
