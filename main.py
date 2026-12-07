#!/usr/bin/env python3
"""Indonesia in One Line - make.fun entry."""
import os

ENTRY = "Indonesia has 17,000 islands, and the one with Wi-Fi is always the one you're leaving."

def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Deterministic: same line, same bytes, every run.

if __name__ == "__main__":
    main()
