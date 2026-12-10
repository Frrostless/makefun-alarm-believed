#!/usr/bin/env python3
"""Alarm clock excuse entry for make.fun.

The bounty asks for one line an alarm clock would believe, capped at
140 characters. This build ships version 4, the deal variant, entered
as the alternate to version 3.
"""

import os

ENTRY_LINE = "My alarm clock would vouch for me: it watched me pick 7:15 at 6:30, 6:39, and 6:48, then ring at 7:15 like we had a deal."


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
