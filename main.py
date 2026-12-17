#!/usr/bin/env python3
"""Write the one reply that ends a heated group chat to /output/entry.txt."""

import os

ENTRY = (
    "Bad news: this chat's been screen-mirroring to the living-room TV "
    "since 7:42. The whole sofa watched Greg type 'WOW' three times."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, f"entry must be 1-25 words, got {len(words)}"
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    print(ENTRY)
    print(f"words={len(words)} chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
