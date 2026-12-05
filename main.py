#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes a single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure stdlib, no network, deterministic.
"""

import os

EXCUSE = "All checks passed \u2014 I ran them against the mock, and the mock is doing great."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
