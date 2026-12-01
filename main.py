#!/usr/bin/env python3
"""Entry for make.fun's "The Dev Productivity One-Liner Contest".

Writes one line, 1-140 characters, to /output/entry.txt, where the
judge reads it. Pure stdlib, deterministic, no randomness, no network,
no clock, no input data. The same line is written on every run.
"""

import os
from pathlib import Path

# Setup: automating the job in an afternoon (the productivity dream).
# Payoff: three years maintaining the automation (the productivity reality).
# True and specific to dev work, twist earns a nod, short enough to quote.
LINE = "I automated my job in an afternoon. I've spent three years maintaining the automation."

# The sealed gate accepts 1 to 140 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
assert "\n" not in LINE and LINE.strip(), "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-140).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
