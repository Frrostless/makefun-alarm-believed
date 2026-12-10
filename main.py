#!/usr/bin/env python3
"""The Alarm Clock Believed It — a one-line late excuse in ≤140 characters.

Version 3: Two alarms
"""

import os

LINE = "I set two alarms: 6:30 for my conscience, 7:15 for my body. Both went off. One of us listened."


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
