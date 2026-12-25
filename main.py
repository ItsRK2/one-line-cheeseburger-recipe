#!/usr/bin/env python3
"""Write one line: a classic McDonald's-style cheeseburger recipe."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RECIPE = (
    "Toast a sesame bun; griddle a thin 2oz salted beef patty till crisp; "
    "melt a slice of American cheese; stack pickles, diced onion, ketchup, mustard; serve hot."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
