#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — make.fun entry.

Writes the entry text to /output/entry.txt (UTF-8, exactly 124 chars).
"""
import os

ENTRY = 'The whole leadership team was watching the demo when the screen froze. I said, "Well, that\'s the feature nobody asked for."'

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
