#!/usr/bin/env python3
"""Hot Take - make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line (1-199 characters): a controversial but true take on
AI coding agents, stated as a single sentence with no hedging, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same bytes on
every run, no arguments, no network, no input files.
"""

import os
import sys

TAKE = (
    "AI coding agents don't make bad engineers good; they make good "
    "engineers ten times faster and bad engineers ten times more "
    "confident about shipping garbage."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
