#!/usr/bin/env python3
"""Local test for main.py: run it, then check /output/entry.txt against the gate and the judge's criteria."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = "/output/entry.txt"
if not os.path.exists(ENTRY):
    ENTRY = os.path.join(HERE, "output", "entry.txt")

REQUIRED_WORDS = ["bun", "patty", "cheese", "pickle", "onion", "ketchup", "mustard"]


def main() -> int:
    subprocess.run([sys.executable, "-P", "-s", os.path.join(HERE, "main.py")], check=True)
    with open(ENTRY, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    errors = []
    if not (1 <= len(text) <= 160):
        errors.append(f"length {len(text)} is outside 1..160")
    if not text.strip():
        errors.append("text is only white space")
    if "\n" in text or "\r" in text:
        errors.append("text holds a line break, not one line")
    lowered = text.lower()
    for word in REQUIRED_WORDS:
        if word not in lowered:
            errors.append(f"missing ingredient word: {word}")
    print(f"entry.txt: {len(text)} characters, {len(raw)} bytes")
    print(text)
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("PASS: one line, at most 160 characters, classic cheeseburger ingredients present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
