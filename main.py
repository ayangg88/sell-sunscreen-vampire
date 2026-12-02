#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes the winning one-liner to /output/entry.txt.
Gate: UTF-8 text of 1 to 199 characters, not only white space.
"""

import os

ENTRY = "The sun has been trying to kill you for six hundred years. Ghost it: SPF 50, vampire, and the only thing burning at noon is the barbecue."


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} chars; gate needs 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the line above, nothing more.
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
