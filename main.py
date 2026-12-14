#!/usr/bin/env python3
"""Entry for make.fun bounty "The Honest Excuse".

Writes the one-line honest excuse to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

LINE = (
    "It was ready at noon \u2014 it's late because I spent three hours "
    "choosing between two fonts nobody will notice, and chose wrong."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
