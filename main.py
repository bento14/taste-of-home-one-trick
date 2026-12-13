#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick (make.fun entry).

One home recipe line naming a dish and the single trick that makes it
taste like home, written to entry.txt and nothing else: no trailing
newline, no second line, no explainer. Before writing, the program
proves the line would pass the competition's own gate (UTF-8 text of
1 to 200 characters, not only whitespace) and dies loudly instead of
shipping a line that would fail.

The dish is Mum's beef rendang. The one trick is the real rendang
endpoint: simmer in chilli coconut milk until the sauce splits,
darkens and fries the beef glossy in its own oil. The smile grows out
of that thickness — it is done when a spoon stands up and complains.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the dish, the trick, the family test.
# Kept as parts so each beat can be read (and judged) on its own.
DISH = "Mum's beef rendang tastes like home:"
TRICK = (
    "simmer the beef tender in chilli coconut milk until the sauce "
    "splits, darkens and fries it glossy"
)
TEST = "— it's done when a spoon stands up and complains."


def build_line():
    """Join the beats into the single home recipe line.

    Each beat is stripped before joining so the spacing between dish,
    trick and family test is always exactly one space, whatever edits
    the beat constants get later.
    """
    beats = [beat.strip() for beat in (DISH, TRICK, TEST)]
    if not all(beats):
        raise ValueError("every beat of the line must be non-empty")
    return " ".join(beats)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    if "\t" in text or "  " in text:
        # A recipe line read aloud at the table has single spaces only;
        # a tab or double space would read as a typo, not a trick.
        failures.append("entry must use single spaces, no tabs")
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
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
