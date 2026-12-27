#!/usr/bin/env python3
"""Write the one-line entry: the song longest on repeat in my headphones."""

import os

LINE = (
    "'Fake Plastic Trees' by Radiohead — three months of last buses home, "
    "left earcup held on with tape, replaying for his voice cracking on "
    "'it wears me out.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
