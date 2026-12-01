"""Placard from 3026: a single museum wall card explaining a 2026
household object -- a TV remote control -- to future archaeologists.
The chosen object is the television remote: universal in 2026 homes,
handled daily, and instantly legible from its wear alone.

Writes the one-sentence entry to /output/entry.txt (falling back to a
local output/entry.txt when /output is not writable) and prints it.
Python standard library only.
"""

import os
import sys

ENTRY = (
    "This 2026 remote control, its most-used buttons worn smooth and "
    "its battery cover long lost, let one household change channels, "
    "volume, and arguments without ever standing up."
)


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1 to 280 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            break
        except OSError:
            continue
    else:
        raise SystemExit("could not write entry.txt")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
