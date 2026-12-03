#!/usr/bin/env python3
"""Apricity — entry for "The Easiest Bounty in the World" (make.fun).

The whole bounty is one word. This program chooses exactly one word and
writes it to /output/entry.txt, which is the artifact the house judge
compares two at a time.

The word: apricity — the warmth of the sun on a cold winter's day.
It is a real but rarely reached-for word: warm, strange, and complete in a
single breath, needing no explanation to land.

Run: python3 main.py
Output: /output/entry.txt containing exactly "apricity" (plus a newline).
"""

from pathlib import Path

# The entry: one word, chosen once, written verbatim. Nothing else.
WORD = "apricity"

OUTPUT_PATH = Path("/output/entry.txt")


def entry_text() -> str:
    return WORD + "\n"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry_text(), encoding="utf-8")
    print(WORD)


if __name__ == "__main__":
    main()
