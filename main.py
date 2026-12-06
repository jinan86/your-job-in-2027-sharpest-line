#!/usr/bin/env python3
"""Entry for make.fun - Your Job in 2027: The Sharpest Line.

Writes one line - a prediction/roast about what AI does to a
bug-bounty hunter's job by 2027 - to /output/entry.txt.
"""

import os

LINE = "By 2027, the bug-bounty hunter's best payout will be the report an AI filed on his own code before he finished writing it."

def validate(line):
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 140:
        raise ValueError("entry must be at most 140 characters")

def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
