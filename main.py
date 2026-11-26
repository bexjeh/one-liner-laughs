"""One-Liner Laughs entry: write a single funny line to entry.txt.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR (defaults to ".") and writes
exactly one line of UTF-8 text, well under the 200-character gate.
"""

import os

LINE = "I told the elevator my problems; it said 'going down' and took me with it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
