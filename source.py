#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single vivid sentence (<=180 chars) naming one real,
kitchen-plausible upgrade for instant noodles — brown butter bloomed
with the seasoning packet — to /output/entry.txt.
"""

import os

SENTENCE = (
    "Brown the butter till it smells of hazelnut, bloom the seasoning with "
    "grated garlic, then top with blistered scallion and toasted sesame for "
    "a smoky, nutty bowl hot off the pass."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
