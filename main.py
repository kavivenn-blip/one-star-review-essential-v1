#!/usr/bin/env python3
"""One-star review of something essential.

Writes a single deadpan one-star review of sleep to /output/entry.txt.
Standard library only. No network, no randomness, no clock reads:
the output is identical on every run. The review text is a fixed
constant; nothing is read from the clock, the network, or the
environment, so two runs always produce byte-identical output.
"""

import os

REVIEW = (
    "Sleep: I gave it eight hours and it gave me back a sore neck "
    "and a 3 a.m. meeting with my own thoughts. One star."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
        handle.flush()
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
