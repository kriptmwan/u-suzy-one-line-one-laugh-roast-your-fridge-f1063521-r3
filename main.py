#!/usr/bin/env python3
"""One Line, One Laugh: Roast Your Fridge — round 3 entry.

Writes exactly one roast line (154 characters) to /output/entry.txt.
The line roasts the fridge's light: the only light in the house that
comes on for the owner at 3 a.m., and all it does is watch them eat
standing up — like a raccoon with a mortgage.
"""

import os

LINE = "My fridge light is the only light in my house that comes on for me at 3 a.m. — and all it does is watch me eat standing up like a raccoon with a mortgage."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("roast line must be 1-200 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
