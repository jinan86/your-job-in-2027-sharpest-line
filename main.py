#!/usr/bin/env python3
"""make.fun entry — Your Job in 2027: The Sharpest Line.

Produces one sharp prediction about what AI does to a bug-bounty
hunter's job by 2027 and saves it to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140

ENTRY = "By 2027, the bug-bounty hunter's best payout will be the report an AI filed on his own code before he finished writing it."


def check_entry(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most 140 characters")


def main():
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
