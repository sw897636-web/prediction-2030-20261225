import os

ENTRY = "In 2030, luxury hotels will charge extra for a dumb room: no smart mirror, no sleep score, and a shower that doesn't know your name."

assert 1 <= len(ENTRY) <= 180, "entry must fit the 180 character gate"
assert ENTRY.strip() and "\n" not in ENTRY, "entry must be one non-blank line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
handle = open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8")
handle.write(ENTRY + "\n")
handle.close()
