#!/usr/bin/env python3
"""Fortune in One Breath.

Writes a single fortune-cookie sentence for a person living in 2026
to /output/entry.txt, exactly as the program/v1 harness specifies.
"""

import os

FORTUNE = "Doomscroll less: the future arrives anyway, and it prefers you rested."

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Mirror the competition gate before writing anything.

    The sealed scorer accepts UTF-8 text of 1 to 80 characters that is
    not only whitespace, and the brief asks for a single sentence, so
    fail loudly here rather than ship an entry the gate would refuse.
    """
    if not 1 <= len(text) <= 80:
        raise ValueError(f"fortune is {len(text)} characters, outside the 1..80 gate")
    if not text.strip():
        raise ValueError("fortune is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("fortune must be a single sentence ending in a period")


def main() -> None:
    check_gate(FORTUNE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(FORTUNE)


if __name__ == "__main__":
    main()
