"""What the Elevator Would Say.

Writes the single funniest line a talking elevator could say to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic:
same line, byte for byte, on every run. Python 3.13 stdlib only.
"""

import os

LINE = (
    "You rode me one floor. One. A motor, a cable, and a degree in "
    "vertical transport, and you used me for eight feet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and the line is
    # already 113 of the allowed 120.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
