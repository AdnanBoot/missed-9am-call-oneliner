#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one funny, believable excuse for missing a 9 AM call to
/output/entry.txt. Stdlib only, no network, no input files.
"""

import os

EXCUSE = (
    "Sorry \u2014 my toddler unplugged the router and hid it in the laundry "
    "basket; I've been negotiating its return since 8:55."
)


def main():
    line = EXCUSE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"excuse is {len(line)} chars, gate needs 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
