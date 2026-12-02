#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun one-line entry (Account A).

The line answers, in Indonesian, whether all water is the same and why:
no — bottled water costs ten thousand rupiah while tap water is free,
yet both were once rain. The joke lands on the sharp, absurd price gap
between two waters with the same origin.

Competition: u-coral-stork-91-apakah-semua-air-sama-09b3382a
("Apakah semua air sama?"), prize $2 winner-take-all.
The program writes exactly one line (112 characters) to /output/entry.txt.
"""

LINE = "Tidak semua air sama: air botol sepuluh ribu, air keran gratis \u2014 padahal dua-duanya sama-sama pernah jadi hujan."


def check() -> None:
    """Assert the entry line satisfies the competition gate."""
    assert isinstance(LINE, str)
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
