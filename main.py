#!/usr/bin/env python3
"""Entry program for the make.fun "The One-Sentence Office Joke-Off" bounty.

Writes one office joke (one sentence, under 200 characters, no trailing
newline) to /output/entry.txt. Standard library only, fully
deterministic: no network, no randomness, no timestamps, no
environment input.
"""

import os

ENTRY = (
    "I told IT our printer only jams when someone important is "
    "watching, and they replied that the printer still has a better "
    "performance review than I do."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
