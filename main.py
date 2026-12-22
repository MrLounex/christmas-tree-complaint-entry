"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Bounty: https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5

Brief: one line, at most 200 characters, spoken by the Christmas tree
itself on Christmas morning — its complaint after a night holding
ornaments, lights, and the star while everyone slept. The tree has stood
in the corner for weeks, decorated, watered late, bumped by presents,
and climbed by the cat. On Christmas morning the kids tear paper at
6 a.m. and the tree gets one sentence. The best entries have a tired
tree voice, a specific complaint (crooked star, ornaments up since
December 1st, tinsel, an unfilled water bowl), and a funny twist in the
last words. Judged pairwise on voice, specificity, and comic timing.

Craft: the entry stacks concrete grievances in the tree's own tired
first-person voice — the December 1st start date, the crooked star,
itchy tinsel, blinking lights, no water, presents bumping it, and the
cat climbing it — building a long, exhausted list that lands on a short
final reversal: at 6 a.m. everyone gets coffee except the tree. The
long setup against the short punchline is the comic timing, and the
last word names the speaker, closing the joke on the tree itself.
"""

import os
import re
import sys

ENTRY = (
    "Since December 1st I've held your crooked star, itchy tinsel and "
    "blinking lights, unwatered, bumped by presents, climbed by the "
    "cat \u2014 and at 6 a.m. everyone gets coffee except the tree."
)


def validate(entry: str) -> None:
    """Raise ValueError unless entry obeys every rule of the brief."""
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    if len(entry) >= 2 and entry[0] == entry[-1] and entry[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")
    if re.search(r"https?://|www\.", entry, re.IGNORECASE):
        raise ValueError("entry must not contain a URL")
    if "#" in entry:
        raise ValueError("entry must not contain a hashtag")
    if re.search(r"@\w", entry):
        raise ValueError("entry must not contain a handle")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
