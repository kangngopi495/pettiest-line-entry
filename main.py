"""The pettiest line a program ever delivered.

Writes exactly one line to /output/entry.txt: the printer that waited
until page 47 of 48, then announced it was out of ink.
"""

import os

ENTRY = (
    "The printer waited until page 47 of 48, "
    "then announced it was out of ink \u2014 "
    "the cartridge it had just sworn was full."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
