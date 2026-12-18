#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (program/v1).

Writes the single entry line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "'Never pay for a hotel, just sleep in the car' saved me $80 and "
    "cost me a 3 a.m. raccoon in my lap and a $300 chiropractor bill."
)

assert "\n" not in LINE and len(LINE) <= 140, "entry must be one line, <=140 chars"


def _write(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    try:
        _write("/output")
    except OSError:
        _write(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    print(LINE)


if __name__ == "__main__":
    main()
