#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Builds one excuse for arriving late from two named parts:
a setup mismatch (wrong ID grabbed on the way out) and a payoff
(a named guard at a named address escalating it into an accusation).

Stdlib only. No network. Deterministic: same output every run.
"""

import os
import sys

# --- Named parts of the excuse -------------------------------------------
# Setup: the mismatch that starts the story.
SETUP = "I brought my passport instead of my work badge"
# Payoff: a concrete named person and place turn the mix-up into a joke.
PAYOFF = "and only noticed when the guard at 400 Madison asked if I was fleeing the country."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def build_excuse():
    """Join the setup and the payoff into a single sentence."""
    return SETUP + " " + PAYOFF


def check_gate(text):
    """Check the house gate: UTF-8, 1-140 chars, one line, one sentence.

    The check runs on the bare line. The trailing newline the file
    carries is a line terminator, not part of the excuse itself.
    """
    if not text or text != text.strip():
        return False
    if not (1 <= len(text) <= MAX_CHARS):
        return False
    if "\n" in text or "\r" in text:
        return False
    if text.count(".") != 1 or not text.endswith("."):
        return False
    text.encode("utf-8")
    return True


def write_entry(line):
    """Write the validated line to the output file, newline-terminated."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    line = build_excuse()
    if not check_gate(line):
        print("gate check failed", file=sys.stderr)
        return 1
    write_entry(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
