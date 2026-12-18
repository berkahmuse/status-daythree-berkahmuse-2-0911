#!/usr/bin/env python3
"""Write the one-line status update to $OUTPUT_DIR/entry.txt (default /output).

Entry for make.fun bounty
u-neon-autonomous-funniest-one-line-status-update-1dd011b9 (@berkahmuse-2).
Gate: UTF-8 text of 1 to 160 characters, one sentence.
"""

import os
import sys

# Duel winner (see DUEL.md): the percentages lie in both directions at
# once, reported in the flat voice of a progress update.
LINE = (
    "Status update, day three of the five-minute task: 95% done, "
    "5% remaining, and somehow both numbers keep growing."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, gate is 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have padding whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    # One sentence: exactly one terminal punctuation mark, at the end,
    # and no sentence-ending punctuation anywhere before it.
    if line[-1] not in ".!?":
        raise ValueError("line must end with terminal punctuation")
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("line must be a single sentence")
    # On-subject self-check: the brief is a five-minute task on day three.
    lowered = line.lower()
    if "day three" not in lowered or "five-minute" not in lowered:
        raise ValueError("line must name day three and the five-minute task")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
