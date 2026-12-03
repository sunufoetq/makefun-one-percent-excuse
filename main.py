#!/usr/bin/env python3
"""Entry for the make.fun bounty "The One Percent Excuse".

Writes the entry text to /output/entry.txt (the judged artifact).
The entry is a single one-line excuse, spoken by the laptop,
82 characters long.
"""

import os

ENTRY_TEXT = "I didn't die, I just unionized against your 47 open tabs and went on strike at 1%."


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        # Fallback for local runs without a writable /output.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
