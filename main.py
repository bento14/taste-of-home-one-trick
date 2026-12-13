#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — v2 entry for make.fun.

Writes one home recipe line to entry.txt and nothing else: no trailing
newline, no second line, no explainer. Before writing, the program
checks the line against the competition gate (UTF-8 text of 1 to 200
characters, not only whitespace) and refuses to ship a line that would
fail it.

V2 replaces a long rendang line that landed mid-field. The dish is now
Mum's grilled cheese, the one trick is mayo on the outside instead of
butter, fried low, and the smile is the family fighting for the corner
piece. Candidates, second pass and the head-to-head gate against v1
are recorded in CANDIDATES.md.
"""

import os
import sys

MAX_CHARS = 200

# The line in three beats: the dish, the one trick, the family test.
DISH = "Mum's grilled cheese is home:"
# Second editing pass: "golden" added before crust — colour is appetite,
# and mouth-watering is the judge's first-weighted criterion. Nothing else
# earned its place; every other word is dish, trick, sensory payoff or smile.
TRICK = (
    "mayo outside, not butter, fried low till the golden crust "
    "shatters and cheddar pulls in strings"
)
TEST = "— we fight for the corner piece."


def build_line():
    """Join the beats into the single home recipe line."""
    return "%s %s %s" % (DISH, TRICK, TEST)


def output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition gate, as messages."""
    failures = []
    if not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append("entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
