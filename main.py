#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

Deterministic, stdlib only, no network, no randomness. Writes the
winning one-liner (selected from 24 original candidates by pairwise
scoring against the judge's five criteria — see candidates.md) to
/output/entry.txt.
"""

import os

JOKE = "My robot vacuum drew a chalk outline around the crumbs and called it a crime scene."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
