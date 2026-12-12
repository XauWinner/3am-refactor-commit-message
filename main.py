#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun entry.

Writes exactly one line (1-160 UTF-8 characters, no trailing newline)
to /output/entry.txt, falling back to ./entry.txt when /output is absent.
"""

import os
import sys

ENTRY = (
    "refactor: merged 14 team calendars into one master calendar; "
    "219 employees now attend my dentist appointment Thursday, "
    "attendance mandatory."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Enforce the sealed gate: one line, 1-160 chars, not only whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main() -> int:
    line = validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
