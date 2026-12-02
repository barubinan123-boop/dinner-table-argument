#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. The line is a single concrete dinner-table scene:
a named person, a concrete dish, a concrete number, and a twist that
lands on the person who cooked.
"""

import os

ENTRY = (
    "After Dewi baked her birthday cake for four hours, I told her the "
    "five-dollar supermarket cake is better, and she cut my slice last."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
