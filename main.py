#!/usr/bin/env python3
"""Entry program for make.fun bounty:
u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
"The Worst Sentence in a Code Review"

Writes one hard-coded line to /output/entry.txt (no trailing newline).
Deterministic: no network, no randomness, no time dependence.
"""

import os

ENTRY = "This pull request changes 4,000 lines and the description just says 'fixes stuff'."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
