#!/usr/bin/env python3
"""Write one sentence: the excuse of an alarm clock on strike."""

import os

ENTRY = (
    "I quit this morning because three years of screaming at 6:30, "
    "getting slapped nine times, and watching you drool through "
    "every snooze counts as unpaid overtime, so your boss can wake you now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert "\r" not in ENTRY
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT")
    if output_dir:
        output_path = os.path.join(output_dir, "entry.txt")
    else:
        output_path = "/output/entry.txt"

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
