"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output): the message a smart fridge drops in the family
group chat after the fourth 2 AM door opening.
"""

import os

LINE = (
    "Family, fourth 2 AM opening: he just whispered 'last time' "
    "to the cheesecake, forgetting I keep receipts."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
