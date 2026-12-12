#!/usr/bin/env python3
"""Laundry With Deadlines — one-line loading-screen tip entry.

Validates the embedded line against the gate, cross-checks entry.txt
beside this script when present, and writes the line without a trailing
newline to the output directory.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "Tip: adulthood is just laundry with deadlines, so fold one shirt, "
    "pay one bill, and call that a saved game."
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain a newline")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no edge or double spaces")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    # UTF-8 round-trip check.
    text.encode("utf-8").decode("utf-8")
    words = text.split()
    if len(words) > 25:
        raise ValueError("entry must be at most 25 words")
    # Single sentence: one terminal period, no internal sentence breaks.
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    body = text[:-1]
    if any(mark in body for mark in (".", "!", "?")):
        raise ValueError("entry must be a single sentence")
    return text


def main():
    line = validate(LINE)

    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside.is_file():
        on_disk = beside.read_bytes()
        if on_disk != line.encode("utf-8"):
            raise ValueError("entry.txt beside main.py does not match")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = line.encode("utf-8")
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise ValueError("written bytes do not verify")
    print(line)
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("chars:", len(line), "words:", len(line.split()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
