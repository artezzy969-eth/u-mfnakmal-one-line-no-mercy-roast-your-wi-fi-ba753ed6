#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one roast line about my own Wi-Fi to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

Python 3.13, standard library only. No network, no model call:
the line is fixed, so every run writes byte-identical output.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_CHARS = 180

# The roast itself: the router's blinking lights read as deep thought,
# so the punch is that after years of "thinking" it has never once
# produced a thought that loads a page — thinking without delivering.
LINE = (
    "My router blinks like it's thinking hard, "
    "yet three years in it hasn't had a single thought that loads a page."
)


def encode_entry(line: str) -> bytes:
    """Validate the line the way the gate will, then encode it."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    return line.encode("utf-8")


def write_entry(data: bytes, out_dir: Path) -> Path:
    """Atomic write: temp file, fsync, chmod 0644, rename into place."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".tmp")
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)
    return target


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> int:
    write_entry(encode_entry(LINE), output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
