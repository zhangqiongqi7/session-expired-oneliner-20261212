"""One-line entry: writes the session-expired text to entry.txt.

The grader runs this program in a sandbox and reads entry.txt from the
output directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys

LINE = "Your session has expired. Everything you typed is gone, but please log in again to find out what else we lost."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Output dir unwritable: fall back to the working directory so the
        # line is still produced somewhere readable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
