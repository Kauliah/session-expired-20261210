"""Session-expired notice, rewritten to hurt.

Why this line works: the first clause is the notice itself, so the
reader is already inside the moment of being logged out. The middle
turns the lost work into a partner walking out — a breakup the reader
did not see coming from a login screen. The punchline waits until the
very last words: the work did not leave for someone richer or smarter,
it left for someone who actually hits Save, which is the one thing the
reader failed to do. The laugh lands with a wince, because the blame
is not on the system at all — it is on the reader, and the reader
knows it.
"""

import os
import sys

LINE = (
    "Your session has expired, please log in again \u2014 "
    "your unsaved work left you for someone who actually hits Save."
)


def validateLine(line):
    """Check the entry line before anything is written."""
    if not isinstance(line, str):
        raise TypeError(f"entry must be a string, got {type(line).__name__}")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no newline characters")
    return line


def writeEntry(line):
    """Write the validated line and verify it byte-for-byte on read-back."""
    validateLine(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    expected = line.encode("utf-8")
    if written != expected:
        raise ValueError(
            f"read-back mismatch: wrote {len(expected)} bytes, "
            f"read back {len(written)} bytes"
        )
    return written


def main():
    try:
        writeEntry(LINE)
    except Exception as exc:
        print(f"failed to write entry: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
