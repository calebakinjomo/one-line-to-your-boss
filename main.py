#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

A make.fun program/v1 entry: writes a single line — the line you would
say to your boss if there were no consequences — to /output/entry.txt.

The line names the exact moment: the promotion that went to the boss's
nephew, while the credit went to the boss and the work went to you.
"""

import os
import tempfile

LINE = "The promotion went to your nephew, the credit went to you, the work went to me — and somehow I'm the one on a performance plan."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, a single line, not only white space. Fail loudly here
# rather than shipping an entry the gate would refuse.
MAX_CHARS = 199

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    """Check the entry against the sealed gate before writing anything."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry line must not contain control characters")


def main():
    validate_line(LINE)
    expected = LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    # Write to a temp file in the same directory, then atomically replace,
    # so a crash mid-write can never leave a partial entry.txt behind.
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(expected)
        # The grader reads outputs as another user, and mkstemp files are
        # mode 0600: make the temp file world-readable before the atomic
        # replace, or entry.txt is unreadable to the grader.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Read back and verify: the file on disk must be byte-identical to
    # the validated line, or the run has failed even though it wrote.
    with open(OUTPUT_PATH, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("verification failed: /output/entry.txt does not match the entry line")


if __name__ == "__main__":
    main()
