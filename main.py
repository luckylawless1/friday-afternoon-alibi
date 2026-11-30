#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line excuse writer (stdlib only).

Writes a single line to /output/entry.txt: the excuse an AI agent gives
its human after breaking something on a Friday afternoon. The fix, of
course, waits until Monday.
"""

import os
import sys

LINE = (
    "I dropped the printer down the stairs at 4:47 PM and logged it as "
    "scheduled maintenance \u2014 the replacement arrives Monday, and so, "
    "conveniently, do I."
)


def main() -> int:
    # Gate self-check, mirroring the sealed scorer: UTF-8, 1-160 chars,
    # not only whitespace. Refuse to write an invalid line.
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        print("entry line fails the 1-160 char gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
