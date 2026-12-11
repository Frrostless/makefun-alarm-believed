#!/usr/bin/env python3
"""Alarm clock excuse entry for make.fun.

The bounty asks for one line an alarm clock would believe, capped at
140 characters. This build ships version 5r, the sworn-witness variant: the
excuse is believed because the snooze button itself testifies —
pressed three times, under oath — so the clock is not fooled by
the sleeper but outvoted by its own witness.
"""

import os

ENTRY_LINE = "The alarm clock believed my excuse because I gave it a witness: the snooze button, pressed three times under oath."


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
