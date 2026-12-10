"""One Line: The Moon's Review of Earth — make.fun bounty entry.

Writes one line of text to /output/entry.txt (140 characters max, UTF-8).
"""

import os

ENTRY = (
    "Four billion years of tides, and the species that finally looked back still argues about whether I'm following them home."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
