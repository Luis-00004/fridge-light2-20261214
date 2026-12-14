#!/usr/bin/env python3
"""Fridge Light re-entry.

Mechanism: the fridge light rations its light per visit — by the third
visit it only glows at half-light over the last cold dumpling, Sis gets
blamed at breakfast, and on the fourth visit there is no light at all:
guess by touch. Writes exactly one 154-character line, with no trailing
newline, to /output/entry.txt (or argv[1] if given).

Robustness: the line is validated (exact length, no embedded/trailing
newline, required mechanism beats present) before anything is written,
and the write is verified by reading the file back byte-for-byte, so a
truncated or re-encoded entry can never pass silently.
"""

import hashlib
import os
import sys

LINE = "Visit three, so I'm rationing: half-light on the last cold dumpling, 'just checking it's still good' — blame Sis at breakfast; visit four, guess by touch."

EXPECTED_CHARS = 154
EXPECTED_SHA256 = "6cb9552f9565c6ae8e92a0a464ba78737917909bd7d6562e2142703d63748efb"
REQUIRED_BEATS = ("Visit three", "rationing", "half-light", "dumpling",
                  "blame Sis", "visit four", "guess by touch")
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> bytes:
    """Return the UTF-8 bytes to write, or raise if the line drifted."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no newline")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"entry is {len(line)} chars, expected {EXPECTED_CHARS}")
    missing = [beat for beat in REQUIRED_BEATS if beat not in line]
    if missing:
        raise ValueError(f"entry is missing mechanism beats: {missing}")
    data = line.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry sha256 {digest} != expected {EXPECTED_SHA256}")
    return data


def resolve_output(argv: list[str]) -> str:
    """argv[1] overrides the default output path; extra args are an error."""
    if len(argv) > 2:
        raise ValueError(f"usage: {argv[0]} [output_path]")
    return argv[1] if len(argv) == 2 else DEFAULT_OUTPUT


def write_entry(out: str, data: bytes) -> None:
    """Write data exactly (binary, no newline translation) and verify it."""
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        written = f.read()
    if written != data:
        raise IOError(f"read-back mismatch for {out}: {len(written)} bytes written")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv if argv is None else argv
    try:
        data = validate(LINE)
        write_entry(resolve_output(argv), data)
    except (ValueError, IOError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
