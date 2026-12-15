#!/usr/bin/env python3
"""Write this entry's fridge text to the competition output directory.

The artifact is one short line: the text message a fridge would send its
owner at 3am. The line is kept in entry.txt beside this script, with the
same bytes mirrored in TEXT as a fallback, so a run writes identical bytes
every time: no clock, no randomness, no input.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# The entry, mirrored from entry.txt. One line of UTF-8, 105 characters.
TEXT = "You've read me cover to cover four times since midnight. It's cheese, the yogurt you don't trust, and me."


def read_text():
    """The line from entry.txt, falling back to the mirrored constant."""
    try:
        with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
            line = fh.read().strip()
    except OSError:
        line = ""
    return line or TEXT.strip()


def output_dir():
    """The directory the competition wants the artifact in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = read_text()
    if not line or len(line) > 160:
        print("entry text fails the gate", file=sys.stderr)
        return 1

    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print("wrote {} ({} characters)".format(path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
