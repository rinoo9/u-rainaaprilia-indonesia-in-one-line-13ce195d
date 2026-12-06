import os

# Indonesia in One Line — round 2 entry: one line pitching Indonesia.
# The joke is hyperbole stacked on irony: everything wonderful about the
# trip is framed as damage it does to your life back home.
LINE = "Come to Indonesia: the rendang ruins every meal after it, the islands ruin every beach after them, and the people ruin your plans to ever leave."

# The gate allows 1-280 characters, no leading or trailing space.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate allows 1-280"
assert LINE == LINE.strip(), "entry must not carry leading/trailing spaces"
assert "\n" not in LINE, "entry must be a single line"

print(f"entry ({len(LINE)} chars): {LINE}")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
