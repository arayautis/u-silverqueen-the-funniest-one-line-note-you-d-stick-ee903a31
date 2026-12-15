"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one short bathroom-mirror note to /output/entry.txt.
The note: a partner filled in the crossword clue left blank the
night before, and the answer turned out to be the reader's name.
"""

import os

ENTRY = (
    "I filled in the crossword clue you left blank: "
    "'worth waking up next to.' The answer was your name. It always is."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
