#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt.

Competition: u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b
Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only whitespace. This script writes exactly one line plus a newline.
"""

import os
from pathlib import Path

LINE = (
    "Site down since 9:02 a.m. — I unplugged the server to charge "
    "my phone, then plugged in the kettle instead"
)


def output_path() -> Path:
    """Return $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
