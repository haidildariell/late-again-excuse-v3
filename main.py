"""Late Again: The One-Line Excuse-Off — entry generator.

Writes a single one-line excuse for arriving late to /output/entry.txt.
Python 3 standard library only; no network access.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The excuse is assembled from ordered segments so each beat of the joke
# (setup mismatch, then the guard's spoken turn) stays a named, editable part.
# Segment 1: the mix-up. Segment 2: the sharp turn. Segment 3: the payoff line.
SEGMENTS = [
    "I brought my passport instead of my work badge",
    "and only noticed when the guard at 400 Madison asked",
    "if I was fleeing the country",
]


def compose_line():
    """Join the named segments into the single one-line excuse."""
    return " ".join(SEGMENTS) + "."


def validate(line):
    """Enforce the competition gate: 1-140 chars, single line, one sentence."""
    assert isinstance(line, str), "line must be a string"
    assert line.strip(), "line must not be whitespace-only"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, "line must be 1-140 characters"
    assert line.count(".") == 1 and line.endswith("."), "line must be exactly one sentence"
    return line


def main():
    line = validate(compose_line())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
