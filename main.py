#!/usr/bin/env python3
"""Friday Ship Lie-Off entry.

Writes a single line (<=140 chars) to <OUTPUT_DIR>/entry.txt:
the most convincing lie a developer tells themselves right
before shipping on a Friday.
"""

import os

ENTRY = (
    "This hotfix is safe, I told myself at 4:59 PM, "
    "then watched the monitor turn into a disco ball of red alerts."
)

MAX_CHARS = 140


def build_entry():
    """Return the entry line, enforcing the competition gate."""
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    return line


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
