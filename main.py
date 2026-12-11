#!/usr/bin/env python3
"""Write the honest restart-popup one-liner to entry.txt.

The popup admits it waited for the worst moment, inventories the work
about to be lost, and offers two buttons that are secretly the same
button -- which is the whole joke, and also the whole truth.
"""

import os
from pathlib import Path

LINE = (
    "Restart required in 9 minutes. We waited until your 40 unsaved tabs, "
    "spreadsheet, and half-written 'per my last email' finally mattered. "
    "[Restart now] [Restart now, resentfully]"
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the gate: one non-blank line of 1..199 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    text.encode("utf-8")  # must be encodable as UTF-8


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one judged line.
    path.write_bytes(LINE.encode("utf-8"))
    read_back = path.read_bytes().decode("utf-8")
    assert read_back == LINE, "read-back does not match the entry line"
    validate(read_back)


if __name__ == "__main__":
    main()
