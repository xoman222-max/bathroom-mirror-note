"""Write one bathroom-mirror note to /output/entry.txt.

The note is for a partner who splatters toothpaste on the mirror every
morning: a small grumble, an affectionate insult, and coffee already made.
"""

import os

NOTE = (
    "I wiped your 7:03 toothpaste off this mirror so you could read this: "
    "love you, menace, coffee's ready."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
