#!/usr/bin/env python3
"""Write one line -- a description of my cat -- to /output/entry.txt.

Gate: 1-200 characters, single line, UTF-8.
"""

import os

LINE = "Every night at 4 a.m. my orange tabby holds a meeting on my chest, knocks the plant off the shelf as his closing statement, then steals the chair I was about to sit in."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "entry.txt does not match the line"
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
    assert "\n" not in LINE, "entry must be a single line"
    assert "tabby" in LINE and "plant" in LINE, "entry must describe the cat"
    assert LINE == LINE.strip(), "entry must not start or end with white space"


if __name__ == "__main__":
    main()
