"""One Line: The Moon's Review of Earth — make.fun bounty entry.

Writes a single line in the Moon's voice to /output/entry.txt (UTF-8, max 140 chars).
"""

import os

REVIEW = "Four billion years pulling tides, and the species that finally looked back up still argues over whether I follow them home."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(REVIEW)


if __name__ == "__main__":
    main()
