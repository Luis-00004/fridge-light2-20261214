#!/usr/bin/env python3
"""Fridge Light re-entry.

Mechanism: the fridge light rations its light per visit — by the third
visit it only glows at half-light over the last cold dumpling, Sis gets
blamed at breakfast, and on the fourth visit there is no light at all:
guess by touch. Writes exactly one 154-character line, with no trailing
newline, to /output/entry.txt (or argv[1] if given).
"""

import os
import sys

LINE = "Visit three, so I'm rationing: half-light on the last cold dumpling, 'just checking it's still good' — blame Sis at breakfast; visit four, guess by touch."


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
