#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (max 180 characters) to
/output/entry.txt: the single best real-world upgrade that turns a
packet of cheap instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Melt a knob of golden miso butter into the steaming broth until "
    "it turns silky, nutty, and deeply savoury \u2014 a bowl worthy of "
    "a Sapporo ramen counter."
)


def validate(text: str) -> str:
    """Enforce the competition gate: 1-180 chars, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(stripped) > 180:
        raise ValueError("entry exceeds 180 characters")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
