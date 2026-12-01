#!/usr/bin/env python3
"""Copy the one-line horoscope entry to the output directory.

Reads entry.txt beside this script (script-relative, so the grader's
working directory does not matter), validates it, and writes it with a
trailing newline to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1

    raw = source.read_text(encoding="utf-8")
    text = raw.strip()
    if not text:
        print("error: entry.txt is blank (only whitespace)", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry.txt must be a single line, found a line break inside it", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 159):
        print(f"error: entry must be 1-159 characters, got {len(text)}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
