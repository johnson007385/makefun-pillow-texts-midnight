"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one short funny line, the midnight text from the pillow, to
/output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "You rehearsed that comeback into me 12 times since midnight; "
    "he's asleep and still winning."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, ending with a period.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
