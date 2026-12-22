import os
from pathlib import Path

TEXT = "I typed a whole paragraph back, then my cat stepped on the screen and ordered us a divorce lawyer."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
