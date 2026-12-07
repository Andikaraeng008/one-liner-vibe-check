#!/usr/bin/env python3
"""Vibe Check — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

ENTRY = "My codebase smells like a 3 a.m. diner: one file called final_final_REAL.py holds the whole business together, and nobody remembers who cooked it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Verified locally: entry is 146 chars, 1 line, byte-identical across runs.
