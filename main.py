#!/usr/bin/env python3
"""Placard from 3026 — rice cooker wall card.

Writes the single-sentence museum placard to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
One button, one click, warm for hours.
"""

import os

TEXT = "Rice cooker, 2026: an electric pot with one button that cooked the rice, clicked to say it was done, and kept it warm for hours in case anyone came home."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
