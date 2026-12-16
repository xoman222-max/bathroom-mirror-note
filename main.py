"""Write one bathroom-mirror note to /output/entry.txt.

The note is for a partner who splatters toothpaste on the mirror every
morning: a small grumble, an affectionate insult, and coffee already made.
"""

import os
from pathlib import Path

NOTE = (
    "I wiped your 7:03 toothpaste off this mirror so you could read this: "
    "love you, menace, coffee's ready."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
