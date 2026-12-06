#!/usr/bin/env python3
"""Variant B — name from a HABIT.

Our cat is named after something she DOES: every morning at 5 a.m. sharp
she marches across my face until I get up. The name is the hour.

Writes the final one-line entry to /output/entry.txt FIRST, then (wrapped in
try/except so a read-only repo mount still exits 0) copies it to entry.txt
at the repo root.
"""

import os
import shutil

ENTRY = "Her name is Five: every morning at 5 a.m. sharp she marches across my face until I get up."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
