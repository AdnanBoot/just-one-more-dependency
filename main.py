#!/usr/bin/env python3
"""Just One More Dependency — writes one funny one-liner to /output/entry.txt.

Stdlib only. Deterministic: the same line on every run.
"""

import os

LINE = (
    "Just one more dependency: a 2KB helper that adds two numbers, "
    "abandoned since 2017, whose maintainer now denies ever writing it, "
    "and without which the whole build files for divorce."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
