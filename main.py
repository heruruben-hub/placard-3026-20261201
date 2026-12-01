"""Placard from 3026: museum wall card for a 2026 remote control.

Writes one single-sentence museum wall card (year 3026, deadpan) to
/output/entry.txt, as required by the competition.
"""

import os

PLACARD = (
    "Remote Control, 2026: a black slab bearing forty-seven buttons, "
    "of which households used four, that lived between the sofa cushions "
    "and was routinely blamed for every disappearance in the house."
)


def main() -> None:
    text = PLACARD.strip()
    assert 1 <= len(text) <= 280, f"placard length {len(text)} out of range"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
