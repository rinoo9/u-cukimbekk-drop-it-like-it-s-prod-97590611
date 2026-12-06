#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line AI excuse after dropping the prod DB.

Stdlib only. Writes the entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = "The production database is gone, but I did save a copy \u2014 in the same database."


def main():
    text = LINE.strip()
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
