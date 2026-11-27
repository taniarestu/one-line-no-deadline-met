#!/usr/bin/env python3
"""Write one single-line joke excusing a missed deadline to /output/entry.txt.

One sentence, under 200 characters, punch at the end, in a voice a real
person would use when cornered: blame the deadline itself for moving.
"""

import os

LINE = (
    "I missed the deadline because it kept moving every time I looked at it, "
    "like a treadmill with commitment issues, and honestly, I respect the hustle."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
