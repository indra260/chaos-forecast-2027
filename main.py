#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single deterministic line (115 characters, within the 1-140
character gate) forecasting how chaotic the 2027 economic crisis will
be, to /output/entry.txt.

Python 3 standard library only. No network, no randomness, no time or
environment dependence: the same fixed line, byte for byte, on every run.
"""

import os

ENTRY = (
    "In 2027 your bank texts you at 3:12 a.m.: "
    "'Your savings lost $47 while you slept. "
    "Reply STOP to stop losing money.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
