"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence, one-star-style product review of being an adult
to /output/entry.txt. Deterministic, Python 3.13 standard library only.
"""

import os

def get_entry() -> str:
    """Return the one-sentence review (no trailing newline: single line)."""
    return (
        "Would not recommend: adulthood is paying full price for groceries "
        "and then eating dinner standing over the sink at 11 p.m."
    )


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(get_entry())


if __name__ == "__main__":
    main()
