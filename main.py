#!/usr/bin/env python3
"""Write the one-line entry: the song longest on repeat in my headphones."""

import os

# Why this song, why this moment: the entry is not really about
# Radiohead in general, but about one worn-out pair of headphones and
# one cracked vocal line. The taped left earcup and the last-bus-home
# setting pin the replay habit to a specific stretch of life, and
# 'it wears me out' is the exact second that earns the repeat — so
# the line names the song, the place, the broken gear, and the lyric.
LINE = (
    "'Fake Plastic Trees' by Radiohead — three months of last buses home, "
    "left earcup held on with tape, replaying for his voice cracking on "
    "'it wears me out.'"
)


def validate(line: str) -> str:
    """Guard the contest shape: exactly one line, 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
