#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set). Deterministic, standard library only.
"""

import os

# One sentence: a machine's flat, specific observation of its boss.
# The boss brags about the time the AI saves him, then burns all of it
# on the pettiest possible errand -- rewording one email, eleven times.
ENTRY = (
    "Day 214: he brags that I save him hours, "
    "then spends every one of them making me reword the same email "
    "eleven times."
)


def main() -> int:
    # Gate: the entry must be one line of 1-280 characters.
    line = ENTRY.strip()
    if not line or len(line) > 280 or "\n" in line:
        raise ValueError("entry violates the 1-280 char single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
