#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single vivid sentence (<=180 chars) naming one real,
kitchen-plausible upgrade for instant noodles to /output/entry.txt.
"""

import os

SENTENCE = (
    "Brown the butter, bloom the seasoning in it with grated garlic, then "
    "finish with blistered scallion tops and toasted sesame for a smoky, nutty "
    "bowl straight off a chef's pass."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
