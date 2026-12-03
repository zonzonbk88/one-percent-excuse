#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes the fixed entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Offline, standard library only.

Entry: a confession — the speaker has been lying about the percentage
since 4%, and this is their first honest number. Gate: 1-200 chars,
not only whitespace, ends with a period. No sentence-count limit:
the line contains two periods ("4%." and "number.").
"""

import os

MAX_LEN = 200

ENTRY = "Confession: I've been lying about the percentage since 4%. This is my first honest number."


def verify_entry(text: str) -> None:
    """Gate check per the competition rules: UTF-8 text, 1-200 chars,
    not only whitespace, ends with a period. The rules impose no
    sentence count — this entry has two periods ("4%." and "number."),
    so do NOT assert exactly one sentence."""
    t = text.strip()
    assert 1 <= len(t) <= MAX_LEN, f"entry length {len(t)} outside 1-{MAX_LEN}"
    assert t and not t.isspace(), "entry must not be only whitespace"
    assert t.endswith("."), "entry must end with a period"


def main() -> None:
    verify_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt does not match the entry exactly"


if __name__ == "__main__":
    main()
