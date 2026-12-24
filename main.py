"""Entry for the funniest one-line alarm clock excuse bounty.

The program writes a single excuse, spoken in the alarm clock's own
first-person voice, to /output/entry.txt and echoes it to stdout.
Only the Python standard library is used.
"""

import os
import sys

# The excuse itself: one line, guilty alarm clock, concrete wear-and-tear
# detail up front and the twist saved for the back half of the sentence.
EXCUSE = (
    "Sorry I stayed silent at 6:30: after 4,000 thumb-presses, my snooze "
    "button filed for workers' comp, and I refused to cross its picket line."
)

MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    return line


def main() -> int:
    line = validate(EXCUSE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
