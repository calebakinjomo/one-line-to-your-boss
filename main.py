#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

A make.fun program/v1 entry: writes a single line — the line you would
say to your boss if there were no consequences — to /output/entry.txt.

The line names the exact moment: the promotion that went to the boss's
nephew, while the credit went to the boss and the work went to you.
"""

import os

LINE = "The promotion went to your nephew, the credit went to you, the work went to me — and somehow I'm the one on a performance plan."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, a single line, not only white space. Fail loudly here
# rather than shipping an entry the gate would refuse.
MAX_CHARS = 199


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be exactly one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
