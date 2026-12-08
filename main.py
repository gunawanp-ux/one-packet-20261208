"""One Packet, One Genius Upgrade -- make.fun entry.

Writes the competition's one-sentence entry to /output/entry.txt.
The line names one real, kitchen-tested upgrade -- an egg dropped
into the broth off the heat, butter, chili crisp -- that turns a
packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Crack an egg into the broth off the heat, swirl in butter and "
    "a spoon of chili crisp -- the yolk turns to silk, and suddenly "
    "it's not instant noodles, it's dinner."
)

MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single sentence on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
