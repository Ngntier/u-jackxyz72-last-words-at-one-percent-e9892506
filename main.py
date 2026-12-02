"""Last Words at One Percent: a phone battery's final line at 1%.

Writes exactly one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: the same line every run, no
randomness, no network, no clock. Standard library only.
"""

import os

LINE = "I survived forty minutes on 1% out of pure spite, and now I'm dying mid-sen—"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
