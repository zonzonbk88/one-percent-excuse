#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery.
"""

import os

LINE = "Confession: I've been lying about the percentage since 4%. This is my first honest number."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
