#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes one line, the office printer's comeback, to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import hashlib
import os
import sys

LINE = (
    "PC LOAD LETTER? I have printed 41,208 pages for you and not once "
    "have you asked how I am. The jam is in tray 2. So am I."
)


def _check_line(line: str) -> None:
    """Gate self-check: the brief allows one line of 1-240 characters."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty with no edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-240")


def main() -> int:
    _check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    staging = target + ".staging"

    data = (LINE + "\n").encode("utf-8")
    with open(staging, "wb") as fh:
        fh.write(data)
    os.replace(staging, target)

    with open(target, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("written bytes differ from staged bytes")
    digest = hashlib.sha256(written).hexdigest()
    print(f"entry.txt: {len(written)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
