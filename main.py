"""One-star review, written by the cat.

The program writes a single short review to /output/entry.txt.
"""

import os
from pathlib import Path

OPENING = "One star. "
GRIEVANCE = "He moved me off the keyboard to type 'urgent emails.' "
VERDICT = "I have filed a formal complaint. You are reading it."
REVIEW = OPENING + GRIEVANCE + VERDICT

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def write_entry(directory, text):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(text, encoding="utf-8")


def main():
    if not 1 <= len(REVIEW) <= 130:
        raise ValueError("review must be 1 to 130 characters")
    write_entry(OUTPUT_DIR, REVIEW)


if __name__ == "__main__":
    main()
