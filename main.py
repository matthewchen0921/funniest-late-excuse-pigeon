"""Funniest one-line excuse for being late (make.fun entry).

Writes the excuse to /output/entry.txt, creating the directory if needed.
The gate requires UTF-8 text of 1 to 200 characters, one line.
"""

import os

ENTRY = (
    "Sorry I'm late — I got stuck behind a man explaining crypto "
    "to a pigeon and legally had to see how it ended."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
