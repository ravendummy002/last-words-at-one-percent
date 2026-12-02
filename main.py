"""Last words of a phone battery at 1%.

Writes a single line — the battery's dying words — to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "You scrolled past the low-battery warning twice to watch a man fix a sink. "
    "I die as I lived: ignored."
)


def main():
    # Exactly one line, no trailing newline: the file holds the line and
    # nothing else, well inside the 1-200 character gate.
    assert 1 <= len(LINE) <= 200, "entry line out of gate range"
    assert "\n" not in LINE, "entry line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
