# One-sentence entry: the umbrella's funniest excuse.
import os

ENTRY = "I didn't break in the rain; I heroically folded after bravely catching every drop meant for you, then discovered I was never waterproof—just optimistic."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
