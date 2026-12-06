#!/usr/bin/env python3
"""Nightshift tagline entry.

Holds one tagline, validates it against the contest gate (single line,
under fifteen words, 1-100 characters, no line breaks, not only
whitespace), writes it to /output/entry.txt, and reports the counts.
"""

import os
import sys

TAGLINE = "Every real x402 agent payment, counted on-chain, not claimed. Corrections published, never buried."

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 15  # strictly under this
MAX_CHARS = 100
MIN_CHARS = 1


def word_count(text):
    return len(text.split())


def validate(text):
    """Return a list of gate violations; empty list means the entry passes."""
    problems = []
    if not isinstance(text, str) or not text:
        return ["tagline is empty"]
    if text != text.strip():
        problems.append("tagline has leading or trailing whitespace")
    if not text.strip():
        problems.append("tagline is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("tagline contains a line break")
    # A "one line" text must not contain any other Unicode line separators.
    for sep in ("\u2028", "\u2029", "\x0b", "\x0c", "\x85"):
        if sep in text:
            problems.append("tagline contains a line separator character")
            break
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(f"length {len(text)} is outside {MIN_CHARS}-{MAX_CHARS} characters")
    words = word_count(text)
    if words >= MAX_WORDS:
        problems.append(f"word count {words} is not under {MAX_WORDS}")
    return problems


def main():
    problems = validate(TAGLINE)
    if problems:
        print("GATE FAILED:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" keeps the write byte-exact: no translation, no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(TAGLINE)

    written = open(OUTPUT_PATH, "rb").read().decode("utf-8")
    assert written == TAGLINE, "round-trip mismatch"

    print(f"words: {word_count(TAGLINE)}")
    print(f"characters: {len(TAGLINE)}")
    print(f"text: {TAGLINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
