"""One Line: The Worst Advice You Ever Actually Followed.

Chosen from 12 scored candidates: the quoted advice is concrete, the
damage escalates in layers (three weekends, a flood, a plumber's bill
big enough to fund a boat), and the punchline lands on the final word.
129 characters, one line.

Why this line won:
- The advice is quoted verbatim, so the reader hears Dad's voice and
  the setup needs no extra explanation.
- "YouTube can teach you" is a modern, instantly recognisable trap:
  confidence from tutorials, competence not included.
- The cost escalates in three beats (time, disaster, money) instead
  of one flat consequence, which is what makes it funny rather than
  merely unfortunate.
- Naming the boat after me implies the bill without stating a price,
  and the joke resolves on the last two words, so nothing trails off.
"""

import os

ENTRY_LINE = (
    'Dad said, "Never pay a man for what YouTube can teach you." '
    "Three weekends and a flood later, my plumber named his boat after me."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate_entry(line: str) -> None:
    """Fail loudly if the entry ever drifts from the one-line rules."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry as exactly one newline-terminated line."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
