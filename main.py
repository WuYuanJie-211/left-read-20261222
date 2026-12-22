#!/usr/bin/env python3
"""Write the Left on Read one-sentence excuse to /output/entry.txt."""

import os

TEXT = (
    "I typed a whole paragraph back, then my cat stepped on the screen "
    "and ordered us a divorce lawyer."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 240:
        raise ValueError(f"entry length {len(TEXT)} outside 1-240 gate")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
