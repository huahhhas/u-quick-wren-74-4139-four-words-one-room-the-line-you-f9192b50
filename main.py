#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — make.fun entry.

Writes the entry text to /output/entry.txt (UTF-8, exactly 123 chars,
no trailing newline).
"""
import os

# The entry: one sentence from a demo gone wrong, then the line said out loud.
ENTRY_TEXT = (
    'The whole leadership team was watching the demo when the screen froze. '
    'I said, "Well, that\'s the feature nobody asked for."'
)


def write_entry(path: str, text: str = ENTRY_TEXT) -> None:
    """Write *text* to *path* as UTF-8, exactly as given, no added newline."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
