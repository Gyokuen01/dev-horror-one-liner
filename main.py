#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

A tiny deterministic program: it writes one single-sentence developer
horror story to /output/entry.txt. The story names two real developer
nightmares at once -- a Friday-evening deploy and a database with no
backup -- and lands the scare in its final clause.

The output is fixed: running this program twice produces byte-identical
files, which is what the competition's reproducibility check requires.
"""

import os
import sys

STORY = (
    "Friday, 6 p.m.: I deployed, dropped the production database, "
    "and learned the backups had silently failed for eleven months."
)

MAX_CHARS = 200

# "p.m." carries periods that do not end a sentence, so the
# single-sentence check ignores that abbreviation first.
ABBREVIATION = "p.m."


def validate_story(story: str) -> None:
    """Refuse anything the competition gate would refuse.

    The gate wants UTF-8 text of 1 to 200 characters, not only
    whitespace, in exactly one sentence. A trailing newline is not
    written, so the character count is the story itself.
    """
    if not story or not story.strip():
        raise ValueError("story must not be empty or only whitespace")
    if len(story) > MAX_CHARS:
        raise ValueError(f"story is {len(story)} characters, over {MAX_CHARS}")
    stripped = story.replace(ABBREVIATION, "pm")
    terminators = sum(stripped.count(mark) for mark in (".", "!", "?"))
    if terminators != 1:
        raise ValueError(f"story must be exactly one sentence, found {terminators} terminators")
    if not stripped.rstrip().endswith((".", "!", "?")):
        raise ValueError("story must end with sentence-ending punctuation")


def main() -> int:
    """Write the story to /output/entry.txt and report its length."""
    validate_story(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    # Read the file back: the graded artifact is the file on disk,
    # so confirm it holds exactly the validated story, byte for byte.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != STORY:
        raise ValueError("written entry.txt does not match the validated story")
    print(f"wrote {len(STORY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
