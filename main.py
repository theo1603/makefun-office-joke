#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes exactly one original office-life joke to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

JOKE = (
    "The new hire asked where the fire exit is, "
    "and HR said the fastest way out is a two-week notice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
