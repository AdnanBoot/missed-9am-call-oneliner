#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one funny, believable excuse for missing the 9 AM call to
/output/entry.txt: a single line, UTF-8, 1-120 characters.
"""

import os

EXCUSE = "My cat sat on my laptop, muted the call, then stared into the camera like it was the one running the meeting."

def main():
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 120, f"excuse is {len(line)} chars"
    assert "\n" not in line, "excuse must be a single line"
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
