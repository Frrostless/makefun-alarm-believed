#!/usr/bin/env python3
"""The Alarm Clock Believed It — a one-line late excuse in ≤140 characters.

Version 2: Five nine-minute instalments
"""

import os

LINE = "The alarm went off at 6:30. I negotiated it down to 7:15 in five nine-minute instalments."


def main():
    assert 1 <= len(LINE) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
