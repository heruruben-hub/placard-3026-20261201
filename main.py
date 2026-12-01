"""Placard from 3026: museum wall card for a 2026 remote control.

Writes one single-sentence museum wall card (year 3026, deadpan) to
/output/entry.txt, as required by the competition.
"""

import os

# Named parts of the placard text; build_entry() assembles them.
SUBJECT = "Remote Control, 2026"
FORM = "a black slab bearing forty-seven buttons,"
HABIT = "of which households used four,"
HAUNT = "that lived between the sofa cushions"
BLAME = "and was routinely blamed for every disappearance in the house."


def build_entry() -> str:
    """Assemble the placard text from its named parts."""
    parts = [SUBJECT + ":", FORM, HABIT, HAUNT, BLAME]
    return " ".join(parts).strip()


def write_entry(path: str, entry: str) -> None:
    """Write the placard text to path, with a trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


def validate_entry(entry: str) -> None:
    """Check the placard is one sentence of at most 280 chars."""
    assert 1 <= len(entry) <= 280, f"placard length {len(entry)} out of range"
    assert entry.count(".") == 1 and entry.endswith("."), "must be one sentence"


def main() -> None:
    text = build_entry()
    validate_entry(text)
    write_entry("/output/entry.txt", text)


if __name__ == "__main__":
    main()
