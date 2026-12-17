"""Write the pillow's midnight text to /output/entry.txt."""

import os

ENTRY = (
    "Your phone, watch, and earbuds all recharge overnight. "
    "I get flipped, punched, and drooled on."
)


def main() -> None:
    # Gate: 1-140 characters, ending with a period.
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
