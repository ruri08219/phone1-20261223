"""Phone at 1%: The Funniest Excuse.

Writes one funny line (at most 140 characters) to /output/entry.txt:
the phone's own excuse for dying at 1% battery, in the phone's voice,
with the punch landing in the last words.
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
