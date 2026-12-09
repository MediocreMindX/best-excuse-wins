#!/usr/bin/env python3
"""Best Excuse Wins — write one killer excuse for missing a deadline.

The program writes a single sentence (1-140 chars) to /output/entry.txt.
Deterministic: the same line every run, no network, no dependencies.
"""

import os

EXCUSE = "I had it ready by nine, then spent six hours proving to IT that I am, in fact, me."

# Gate: /output/entry.txt must be UTF-8, 1-140 chars, one sentence.
MAX_CHARS = 140


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-140")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # One line, newline-terminated; the gate counts the file's chars.
        f.write(line + "\n")


if __name__ == "__main__":
    main()
