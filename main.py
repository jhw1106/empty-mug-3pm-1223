#!/usr/bin/env python3
"""The Plant Got Watered Twice.

Writes one plain-text line (160 characters or fewer) to
/output/entry.txt.
"""

import os

# Lowercase on purpose: a mug too tired for capital letters,
# keeping score of every watering the plant got instead of it.
LINE = "hi, empty mug here, 3pm. the desk plant got watered twice today. twice. i'm right next to it."
MAX_CHARS = 160


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE, "entry must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
