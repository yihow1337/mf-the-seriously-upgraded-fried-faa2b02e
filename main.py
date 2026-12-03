#!/usr/bin/env python3
"""Write the fried-rice recipe entry deterministically to the output dir.

Reads the recipe from entry.txt (next to this file) and writes identical
bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt) on every run.
Python 3, standard library only.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_text() -> str:
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read()


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_gate(text: str) -> None:
    """Fail loudly if the recipe would not pass the competition gate:
    UTF-8 text, 1 to 1000 characters, not only whitespace."""
    n = len(text)
    if not (1 <= n <= 1000):
        raise SystemExit("gate: entry must be 1-1000 chars, got %d" % n)
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")


def main() -> int:
    text = load_text()
    check_gate(text)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    sys.stderr.write("wrote %d chars to %s\n" % (len(text), dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
