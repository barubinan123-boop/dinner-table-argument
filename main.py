#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. The line is a single concrete dinner-table scene:
a named person, a concrete dish, a concrete number, and a twist that
lands on the person who cooked.
"""

import os
import sys

# The entry line. Chosen over four other candidates because it is the
# only one that is a complete scene rather than a bare opinion: Dewi is
# named, the birthday cake is a concrete dish, "four hours" and
# "five-dollar" are concrete numbers, and the twist lands on the cook
# herself — she cuts the speaker's slice last. That last image is what
# makes the line memorable instead of forgettable.
ENTRY_LINE = (
    "After Dewi baked her birthday cake for four hours, I told her the "
    "five-dollar supermarket cake is better, and she cut my slice last."
)

# Bounty limits for a one-line entry: a single sentence, short enough to
# read in one breath, with no hidden line breaks.
MAX_LENGTH = 180
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Reject anything that is not exactly one short sentence.

    Raises ValueError with a plain message so a bad entry fails loudly
    instead of silently submitting the wrong text.
    """
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def write_entry(text: str, output_path: str = OUTPUT_PATH) -> None:
    """Validate the line, then write it verbatim to the output file."""
    validate_entry(text)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    try:
        write_entry(ENTRY_LINE)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
