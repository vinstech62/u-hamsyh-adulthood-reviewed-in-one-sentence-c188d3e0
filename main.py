#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one funny, painfully honest sentence in the voice of an online
store review of being an adult to /output/entry.txt. Deterministic,
standard library only: no network, no clock, no environment, no files
outside this repository.

The sentence is one fixed string: 117 characters, 18 words, one line.
Picked over two alternatives (bills/cleaning, toilet-paper "treat
yourself") because it names two specific adult experiences the judge
brief calls out — Sunday evenings and laundry — in the would-not-
recommend voice, with the joke coming from a recognizable truth
rather than a quip.
"""

import os
import sys

ENTRY = (
    "Would not recommend: adulthood is spending your Sunday dreading "
    "Monday while doing laundry you already did last week."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(ENTRY) <= 160:
        print(f"entry is {len(ENTRY)} chars, outside 1-160",
              file=sys.stderr)
        return 1
    if len(ENTRY.split()) > 25:
        print(f"entry is {len(ENTRY.split())} words, over 25",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars, "
          f"{len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
