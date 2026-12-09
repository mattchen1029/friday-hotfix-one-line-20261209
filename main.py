#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit subject for a Friday 5 PM
production hotfix -- to /output/entry.txt.

The line: names what broke (checkout), names the fix (revert the
deploy), and carries the hour in it (Friday 5 PM). The semicolon
split keeps it to two hard clauses -- the revert, then the outcome --
with no filler, no ticket noise, no exclamation marks, so a tired
engineer glancing at the log at 5 PM on a Friday knows what broke
and that it is fixed.
"""

import os

LINE = "fix: revert Friday's 5 PM deploy; checkout restored"


def main() -> None:
    text = LINE.strip()
    assert text, "entry line must not be empty"
    assert 1 <= len(text) <= 100, "entry must be 1-100 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
