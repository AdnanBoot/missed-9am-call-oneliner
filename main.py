#!/usr/bin/env python3
"""Missed the 9 AM Call — one-line excuse entry (stdlib only).

Writes a single funny, believable excuse line to /output/entry.txt.
Gate: UTF-8 text, 1 to 120 characters, not only whitespace.
"""

import os

LINE = "I was on the call the whole time \u2014 my laptop just attended as a very convincing still photo of me."


def main():
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
