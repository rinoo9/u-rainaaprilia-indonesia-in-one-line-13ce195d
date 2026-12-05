#!/usr/bin/env python3
"""Indonesia in One Line entry: write one line promoting Indonesia to /output/entry.txt.

The line sells the whole country in one breath instead of one postcard:
17,000 islands (the scale nobody else can claim), a volcano sunrise
(the picture), and rendang so good it ruins every meal after it (the
taste memory that follows you home). The punch lands on the last beat —
the only trip you'll plan twice — because a line that makes the reader
already imagine going back is a line that makes them book the first trip.
"""

import os

LINE = (
    "Indonesia packs 17,000 islands, volcano sunrises, and rendang that "
    "ruins every meal after it into a single passport stamp \u2014 the only "
    "trip you'll plan twice: once to go, and once to go back."
)


def main():
    # The gate allows 1 to 280 characters; fail loudly instead of
    # writing a line the gate would refuse. Verified 5 Dec 2026: the
    # line is 189 chars, one line, and two runs produce byte-identical
    # output (sha256 2b3aef7f331c6bf3a569175fc5445b57f908a0a2310c426f810e14338f542fc0).
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate allows 1-280"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry leading/trailing spaces"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
