#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — original make.fun entry (55 chars, gate <= 140)."""
import os

ENTRY = 'I woke you at 5 AM because your dreams were unionizing.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
