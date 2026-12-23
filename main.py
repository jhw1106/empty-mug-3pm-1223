#!/usr/bin/env python3
"""The Plant Got Watered Twice.

Writes one plain-text line (160 characters or fewer) to
/output/entry.txt.
"""

import os

LINE = "hi, empty mug here, 3pm. the desk plant got watered twice today. twice. i'm right next to it."


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
