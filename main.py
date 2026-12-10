#!/usr/bin/env python3
"""Alarm clock excuse entry for make.fun.

The bounty asks for one line an alarm clock would believe, capped at
140 characters. This build ships version 3, the witness variant.
"""

import os

ENTRY_LINE = "My alarm clock saw everything: I said 7:15 at 6:30, 6:39, and 6:48, and it waited until 7:15 to tell anyone."


def emit(text):
    target = "/output/entry.txt"
    folder = os.path.dirname(target)
    if not os.path.isdir(folder):
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    if not 1 <= len(ENTRY_LINE) <= 140:
        raise SystemExit("entry line outside the 1..140 character cap")
    emit(ENTRY_LINE)
