# SPDX-License-Identifier: MIT
"""Write the one-line excuse for being late to the entry file."""

import os

ENTRY = (
    "Sorry I'm late — I was on time until I held the elevator for "
    "everyone else running late; we arrived as a support group."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
