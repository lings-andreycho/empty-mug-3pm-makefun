"""An empty desk mug sends one text at 3 PM.

The program writes a single original text message, at most 160
characters, to /output/entry.txt when that folder exists and to
./entry.txt otherwise. The mug treats the brown ring inside it as
a timestamp, demands its coffee refill, and threatens to elope
with the water cooler, who at least never leaves it dry.
"""

import os

MUG_TEXT = (
    "Hi, it's your mug. That brown ring is a timestamp: 3pm, "
    "still empty. Refill the coffee or I'm eloping with the "
    "water cooler — he never leaves me dry."
)


def output_path():
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    if not 1 <= len(MUG_TEXT) <= 160:
        raise ValueError("mug text must fit in 160 characters")
    if "\n" in MUG_TEXT:
        raise ValueError("mug text must be one message on one line")
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(MUG_TEXT + "\n")
    print(MUG_TEXT)


if __name__ == "__main__":
    main()
