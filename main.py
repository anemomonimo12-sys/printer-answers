#!/usr/bin/env python3
"""The Printer Finally Answers — writes the printer's one-line comeback to /output/entry.txt.

One line, 122 characters, straight from the machine that counted every sheet."""

import os

LINE = "ERROR 41: paper jam. Correction: paper hostage. I have printed 41,208 pages for people who thump me, and today I keep one."

def validate(line):
    """Check the line is non-empty and at most 200 chars (gate allows 1-240)."""
    if not line or not line.strip():
        raise ValueError("line must not be empty")
    if len(line) > 200:
        raise ValueError("line exceeds 200 characters")
    return line


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE) + "\n")

if __name__ == "__main__":
    main()
