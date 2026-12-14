"""Entry for the make.fun phone battery bounty.

One line, 25 words or fewer, in the voice of a phone battery
down to its last 3%, delivering a deadpan verdict on its owner.
"""

import os

ENTRY = (
    "I'm at 3%. You snoozed me five times, doomscrolled through "
    "breakfast, and now expect me to navigate you home. "
    "I respect the delusion."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before writing anything."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    words = entry.split()
    if len(words) > 25:
        raise ValueError(f"entry must be <=25 words, got {len(words)}")
    entry.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
