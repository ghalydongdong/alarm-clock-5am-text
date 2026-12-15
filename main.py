#!/usr/bin/env python3
"""Alarm clock text at 5 AM."""
from pathlib import Path

TEXT = "I woke you at 5 AM because your dreams were unionizing."


# Ends with a period, under the 140-character gate.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
