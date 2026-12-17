"""One Line: The Worst Advice You Ever Actually Followed.

Chosen from 12 scored candidates: the quoted advice is concrete, the
damage escalates in layers (three weekends, a flood, a plumber's bill
big enough to fund a boat), and the punchline lands on the final word.
129 characters, one line.
"""

import os

ENTRY_LINE = (
    'Dad said, "Never pay a man for what YouTube can teach you." '
    "Three weekends and a flood later, my plumber named his boat after me."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS, len(ENTRY_LINE)
    assert "\n" not in ENTRY_LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
