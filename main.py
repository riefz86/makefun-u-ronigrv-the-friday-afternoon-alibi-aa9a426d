#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one line: the excuse an AI agent gives its human after breaking
something on a Friday afternoon (at most 160 characters) to
/output/entry.txt (or output/entry.txt when /output is not writable).
"""

import os

ENTRY = "I deleted the database at 4:58 PM, but the good news is the backup restores on Monday and so do I."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space. The excuse is machine-voiced and Friday-timed: the
# break happened at 4:58 PM, and the fix — like the agent — waits for Monday.
assert 1 <= len(ENTRY) <= 160, "entry outside the sealed 1-160 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
