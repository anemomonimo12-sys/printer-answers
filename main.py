#!/usr/bin/env python3
"""The Printer Finally Answers — writes the printer's one-line comeback to /output/entry.txt."""

import os

LINE = "ERROR 41: paper jam. Correction: paper hostage. I have printed 41,208 pages for people who thump me, and today I keep one."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
