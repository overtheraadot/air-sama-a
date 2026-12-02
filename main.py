#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry (account A / overtheraa).

Writes one line in Indonesian answering whether all water is the same
(and why), to ``entry.txt`` inside MAKEFUN_OUTPUT_DIR (default /output).

The line: no — rain falls from the sky for free, while bottled mineral
water is sold at a high price even though it is just patient rain.
A sharp, witty answer with a clear reason, in one line.
"""

import os

# The entry: exactly one line, 110 characters (gate: 1-140).
LINE = (
    "Tidak sama: air hujan gratis jatuh dari langit, air mineral dijual "
    "mahal padahal isinya juga hujan yang sabar."
)

MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()

    # Verify the gate before writing anything.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {path}: {len(line)} characters")


if __name__ == "__main__":
    main()
