#!/usr/bin/env python3
"""One Line, One Excuse - entry #3.

Writes one funny sentence - an excuse for a game studio delaying its
biggest game yet again - to /output/entry.txt as UTF-8 text of 1-200
characters, one line and nothing else.
"""

import os

LINE = "We're delaying the game again because our translator rendered 'save the kingdom' as 'season the kingdom' in 14 languages, and playtesters keep trying to eat the king."

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """The gate only accepts UTF-8 text of 1-200 characters, one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.strip() != line:
        raise ValueError("line must not start or end with whitespace")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be one sentence ending in a single period")
    return line


def write_entry(line):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(validate(line))


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
