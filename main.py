#!/usr/bin/env python3
"""Entry for the make.fun AI Coworker One-Liner Sprint bounty.

Writes one funny line about working with an AI coworker to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).
"""

import os
import sys
from pathlib import Path

# Tightened from the first draft: two short beats land the punchline harder
# than one long sentence, and "though" gives it a dry, shrugging finish.
LINE = (
    "My AI coworker takes such good notes, our meetings finally "
    "have a plot. Still no ending, though."
)


def main() -> int:
    if not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 120:
        print(f"error: entry line is {len(LINE)} chars, must be 1-120", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")

    print(LINE)
    print(f"({len(LINE)} characters, written to {entry_path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
