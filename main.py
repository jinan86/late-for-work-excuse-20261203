"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single-line excuse for being late to work to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

OPENING = "Sorry I'm late \u2014 the lift broke down"
MIDDLE = "with a man inside rehearsing his wedding vows,"
CLOSING = "and leaving mid-speech felt rude."

ENTRY = " ".join([OPENING, MIDDLE, CLOSING])


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
