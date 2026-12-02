#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry (account A / overtheraa).

Writes one line in Indonesian answering whether all water is the same
(and why), to ``entry.txt`` inside MAKEFUN_OUTPUT_DIR (default /output).

The line, and why it fits the judge's brief (criteria in order):
  1. On subject: a one-line answer — no, not all water is the same —
     with a reason (free rain vs. expensive bottled water).
  2. Wit: the punch is "hujan yang sabar" — patient rain, bottled and
     sold back to us at a high price.
  3. Sharpness: a crisp point about price, not a vague observation
     about taste or source.
  4. Clarity: plain Indonesian, understood on the first read.
  5. Originality: the joke is the economics of rain, not the usual
     "air mineral vs. air keran" comparison.
"""

import os
import sys

# The entry line. Gate: 1-140 characters.
LINE = (
    "Tidak sama: air hujan gratis jatuh dari langit, air mineral dijual "
    "mahal padahal isinya juga hujan yang sabar."
)

MAX_CHARS = 140
OUTPUT_NAME = "entry.txt"


def check_line(line: str) -> str:
    """Return the cleaned line, or raise if it fails the sealed gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if any(ch in cleaned for ch in ("\n", "\r")):
        raise ValueError("entry line must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(cleaned)} chars, over the "
            f"{MAX_CHARS}-char limit"
        )
    return cleaned


def write_entry(line: str) -> str:
    """Write the validated line to the output dir; return the path."""
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main() -> int:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"Wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
