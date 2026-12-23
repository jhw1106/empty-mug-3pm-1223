#!/usr/bin/env python3
"""The text an empty mug would send at 3 p.m.

Writes the entry text to /output/entry.txt. Set ENTRY_OUTPUT_DIR
to redirect the output directory for local verification.
"""

import os
from pathlib import Path

# One text message, under the 160-character cap, voiced by the mug.
# It starts as a passive-aggressive check-in and escalates into a
# tiny workplace negotiation, which is exactly the 3 p.m. slump.
TEXT = (
    "hey. it's me, your mug. empty since 11. not mad, just sitting here "
    "holding air while you pretend that 3pm headache is a personality. refill?"
)

CHARACTER_LIMIT = 160


def output_directory() -> Path:
    """Return where entry.txt belongs, honouring a local override."""
    override = os.environ.get("ENTRY_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def validate(text: str) -> str:
    """Guard the one-line, length-capped contract of the entry."""
    cleaned = " ".join(text.split())
    assert cleaned, "entry text must not be empty"
    assert len(cleaned) <= CHARACTER_LIMIT, len(cleaned)
    return cleaned


def main() -> None:
    text = validate(TEXT)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
