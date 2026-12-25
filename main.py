"""Phone at 1% bargaining for its life, one excuse at a time.

Setup first, punch last: a helpful deletion, a smug you're-welcome,
then the charger ultimatum.

The joke treats the dying phone like a cheeky negotiator bargaining
for a charger: it claims credit for deleting an ex's number to save
power, then demands to be plugged in before it forgets something
that actually matters. The punch lands at the very end, with mum's
birthday as the final, personal threat.
"""

import os

ENTRY = (
    "At 1%, I deleted your ex's number to save power. "
    "You're welcome \u2014 now plug me in before I forget your mum's birthday too."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
