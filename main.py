"""The Honest Excuse entry (make.fun).

Writes one honest excuse for missing a deadline (164 of the allowed
280 characters) to /output/entry.txt.
Deterministic: no network, no model calls, no randomness, no clock.
"""

import os

LINE = (
    "Sorry \u2014 I budgeted two hours for the work and none for the five "
    "meetings, fourteen 'quick questions,' and the one 'tiny change' "
    "that turned out to be the whole job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
