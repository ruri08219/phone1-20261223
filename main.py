"""Phone at 1%: The Funniest Excuse.

Writes one funny line (at most 140 characters) to /output/entry.txt.
The phone bargains in its own voice: it claims it spent its last
power deleting the ex's number, then threatens to forget mum's
birthday too unless it is plugged in, so the punch lands last.
"""

import os

ENTRY = (
    "At 1%, I deleted your ex's number to save power. You're welcome "
    "\u2014 now plug me in before I forget your mum's birthday too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
