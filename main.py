"""Funniest one-line excuse for being late to work.

Revision: 'parade of one' plus deadpan traffic law gives a fresh twist
that still sounds sayable to a manager.
"""

import os

LINE = (
    "Sorry I'm late; I got stuck behind a parade of one very confident "
    "duck and honestly, traffic law is traffic law."
)

assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
