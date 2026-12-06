#!/usr/bin/env python3
"""One Line, One Excuse -- make.fun bounty u-gendhis-one-line-one-excuse-cf344000.

Writes one funny sentence, at most 200 characters, excusing another delay
at a game studio for its biggest game, to /output/entry.txt.

Stdlib only, fully deterministic: the line is a constant, so every run
produces the same byte-identical output.
"""

import os

LINE = (
    "Sorry - our lead tester fell in love with a crash bug and refuses to "
    "fix it, so we've delayed launch until the wedding, or the patch, "
    "whichever comes first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
