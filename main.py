"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry program for the make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

Writes exactly one sentence to /output/entry.txt. Deterministic:
same input, same bytes, every run.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SENTENCE = (
    "Humans ship better apps by the end of 2027 because they have "
    "fumbled a phone one-handed on a crowded bus, and build the button "
    "where a thumb already is."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
