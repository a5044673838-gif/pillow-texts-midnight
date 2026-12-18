"""Your Pillow Texts You at Midnight entry.

Final entry: 85 characters including the trailing newline
(84 characters of text, ending with a period).

Writes the entry to /output/entry.txt (UTF-8, deterministic).
"""

import os

ENTRY = "babe u flipped me 4 times for the cool side. I'm a pillow, not a rotisserie chicken.\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
