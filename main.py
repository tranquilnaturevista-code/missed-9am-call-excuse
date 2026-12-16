"""Missed the 9 AM Call? Best One-Line Excuse Wins entry.

Writes one single-line excuse for missing a 9 AM call to
/output/entry.txt, as required by the make.fun bounty.
The output is fixed and deterministic (87 characters, UTF-8,
inside the 1-120 character gate).
"""

from pathlib import Path

ENTRY = (
    "Sorry, my toddler hid my phone in the laundry basket "
    "and sat on the lid like a bouncer."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
