#!/usr/bin/env python3
"""Funniest Excuse for Being Late to Work — one-line excuse writer.

Writes a single line: the funniest excuse for being late to work.
Entry for make.fun bounty
u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.

Usage: python3 main.py [output_dir]
Writes entry.txt into the output directory (default: /output).
Deterministic, stdlib only, no network.
"""

import os
import sys

LINE = (
    "Sorry, boss — I followed my GPS into a funeral procession at 8:03 "
    "and was too polite to leave, so I mourned a stranger."
)


MIN_CHARS = 100
MAX_CHARS = 125


def validate(line):
    """The brief asks for one line: a single sentence, 100-125 chars."""
    if "\n" in line or not line.endswith("."):
        raise ValueError("entry must be exactly one line ending in a period")
    if line.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )


def main():
    validate(LINE)
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    # Read back and verify the written file matches the line exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the line")
    print(f"Wrote {out_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
