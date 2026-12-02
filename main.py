#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun program/v1 entry.

Writes a single one-line excuse for being late to work to
/output/entry.txt. The text is fixed, so every run produces byte-identical
output. No network, no randomness, no input files read.

Judge brief (summary): the line must read like a real excuse someone
would give a boss, land its laugh on its own in one line, keep a straight
face while stretching the truth, and use a premise the rest of the field
is unlikely to use (not the alarm, the traffic, or the dog).
"""

import os
import sys

# The excuse. 93 characters, one line, well under the 160-character cap.
# A goose holding a driveway hostage is a premise almost nobody else will
# use, it sounds like something a person would actually tell a boss with
# a straight face, and it needs no follow-up question to land.
EXCUSE = "A goose claimed my driveway as its territory this morning, so I waited until its shift ended."


def main() -> int:
    # Self-check against the sealed gate: 1-159 characters, one line,
    # not only whitespace. Fail loudly instead of shipping an invalid entry.
    if not (1 <= len(EXCUSE) <= 159):
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, outside the 1-159 gate")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must be a single non-blank line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
