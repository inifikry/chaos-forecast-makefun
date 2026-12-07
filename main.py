#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - entry.

Writes a single-line forecast of how chaotic the 2027 economic crisis
will be to /output/entry.txt. Python standard library only, deterministic.
"""

import os

ENTRY = (
    "In June 2027, eggs hit $14 a dozen in Ohio, the auto plant goes "
    "dark, and the food-bank sign reads: LINE STARTS HERE."
)
# 117 characters. One precise scene: a price ($14/dozen eggs), a job loss
# (the auto plant goes dark), and a quotable sign (LINE STARTS HERE) -
# specificity beats volume, per the judge's brief.


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, f"entry length {len(line)} out of range"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
