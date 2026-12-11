"""Entry program: the Moon files its review of Earth in a single line."""

import os
from pathlib import Path

# The whole review, kept under the competition's character ceiling.
# Tidal locking is the observation: one face, always, and Earth still
# romanticises the side it never sees.
REVIEW_LINE = (
    "Four billion years I have shown you the same face, "
    "and you still write poems about my dark side."
)
MAX_CHARS = 140


def deliver(text: str) -> Path:
    """Write the review line where the grader expects to find it."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, limit is {MAX_CHARS}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver(REVIEW_LINE)
    print(f"wrote {len(REVIEW_LINE)} characters to {written}")
