#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off - make.fun entry.

Writes a single office joke (1-199 characters) to /output/entry.txt.
Deterministic: same output on every run, no network, no randomness.
"""
import os
from pathlib import Path

JOKE = "My boss said our team needs to think outside the box, so now everyone works from the hallway."

def main():
    if os.path.isdir("/output"):
        out_path = Path("/output/entry.txt")
    else:
        out_path = Path(__file__).resolve().parent / "output" / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(JOKE, encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
