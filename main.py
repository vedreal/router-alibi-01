#!/usr/bin/env python3
"""The Router's Alibi - make.fun entry.

Writes the chosen one-liner to /output/entry.txt.
Deterministic: fixed text, no network, no randomness, no clock.
"""
import os

LINE = "I didn't crash mid-vows. I objected. Your Wi-Fi password is 'password123' and honestly, I have standards."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
# The line is 105 characters; assert it here so a bad edit fails loudly
# instead of submitting an invalid entry.
assert 1 <= len(LINE) <= 140, "line is outside the 1-140 character gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, byte for byte,
    # so the judge reads the line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
