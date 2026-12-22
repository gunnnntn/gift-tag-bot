#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to /output/entry.txt.

Final entry, chosen from 14 candidates in strategy-used.md: it is
literally one Christmas gift tag first (To/From, gift named), then
original (a named bulb voted out by the other lights), then funny.
The plunger runner-up lost on originality: "you know what you did"
is a familiar meme phrase and its text never says Christmas.
"""

import os

ENTRY = (
    "To: Dad. From: The Christmas lights. Gary's out again. "
    "This bulb is his replacement. We voted."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
