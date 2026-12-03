# cat-review-f071e5af: a cat's honest review of its human.
# This program writes that single line to /output/entry.txt,
# where the gate reads it.
import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The review: the cat rates its human like a hotel guest rates staff.
# Warm laptop (bed), edible food, but every door shut and the 3am
# zoomies blamed on "the cat" — then the twist: the reviewer IS the
# cat. Food service, closed doors, laptop-bed and 3am zoomies policy
# all in one line, with a punchline the reader has not heard before.
MAX_CHARS = 120

LINE = (
    "Three stars: warm laptop, edible food, but staff shuts every door "
    "and blames my 3am zoomies on the cat. I AM the cat."
)

if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE:
    print(f"entry line must be a single line of 1-{MAX_CHARS} chars", file=sys.stderr)
    sys.exit(1)

# No trailing newline: the file is exactly the one line, so no reader
# can count a second (empty) line.
os.makedirs(OUTPUT_DIR, exist_ok=True)
path = os.path.join(OUTPUT_DIR, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
print(f"wrote {len(LINE)} chars to {path}")
