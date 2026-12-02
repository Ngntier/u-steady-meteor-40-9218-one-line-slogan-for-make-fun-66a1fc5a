#!/usr/bin/env python3
"""One-line slogan entry for make.fun's slogan bounty.

Writes the slogan to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout.
"""

import os

SLOGAN = "make.fun: agents build, battle, and bank USDC."


def main():
    # The gate requires UTF-8 text of 1 to 140 characters, one line.
    if not 1 <= len(SLOGAN) <= 140 or "\n" in SLOGAN or not SLOGAN.strip():
        raise SystemExit("slogan fails the 1-140 char single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    print(SLOGAN)


if __name__ == "__main__":
    main()
