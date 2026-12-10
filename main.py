#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt. Pure standard library only.
"""

import os

LINE = (
    "I dragged your oceans for four billion years, and your thanks is a "
    "species that built telescopes just to stare back at me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
