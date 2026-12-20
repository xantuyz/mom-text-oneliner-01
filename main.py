#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner — write the entry line."""

import os
import sys
from pathlib import Path

LINE = "Don't tell your brother, but you're my favorite. WAIT why is everyone in this chat"
MIN_CHARS = 1
MAX_CHARS = 120


def resolve_output_dir(argv):
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def check_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} chars")


def main(argv=None):
    argv = sys.argv if argv is None else argv
    check_line(LINE)
    out_dir = resolve_output_dir(argv)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read-back self-check: the file on disk must be exactly the one
    # intended line plus a trailing newline, within the length limit.
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError(f"read-back mismatch: {written!r}")
    body = written.rstrip("\n")
    check_line(body)
    if len(body) != len(LINE):
        raise ValueError(f"read-back length {len(body)} != {len(LINE)}")

    print(f"wrote {target} ({len(LINE)} chars, read-back ok)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
