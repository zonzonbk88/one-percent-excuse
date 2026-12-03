#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery.
"""

import os

LINE = "Confession: I've been lying about the percentage since 4%. This is my first honest number."


def verify_entry(text):
    """Gate check (per the competition rules): UTF-8 text, 1-200 chars,
    not only whitespace, ending with a period. The rules impose no
    sentence count — the entry itself has two periods (4%. ... number.)."""
    t = text.strip()
    assert 1 <= len(t) <= 200, f"entry length {len(t)} outside 1-200"
    assert t and not t.isspace(), "entry must not be only whitespace"
    assert t.endswith("."), "entry must end with a period"


def main():
    verify_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "entry.txt does not match the entry exactly"


if __name__ == "__main__":
    main()
