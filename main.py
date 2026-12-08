#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
Deterministic and offline: the entry text is a fixed constant.
"""

ENTRY = (
    "Fry a spoonful of tomato paste in oil for sixty seconds before the "
    "water goes in, and the broth turns brick-red, sweet, and thick enough "
    "to coat every strand."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Round-trip check: what was written is exactly the entry, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
