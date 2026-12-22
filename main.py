#!/usr/bin/env python3
"""Write the Left on Read one-sentence excuse to /output/entry.txt.

The entry is a single sentence within the 1-240 character gate.
Validation happens before any file is touched, so a bad entry can
never leave a partial output behind.
"""

import os

MIN_LEN = 1
MAX_LEN = 240
OUTPUT_PATH = "/output/entry.txt"

TEXT = (
    "I didn't ignore your \"quick favour\" text; I just waited to reply "
    "until it stopped being quick, which is why I'm texting you now."
)


def validate(text: str) -> None:
    """Raise if the entry falls outside the length gate."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_LEN}-{MAX_LEN} gate"
        )


def main() -> None:
    validate(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
