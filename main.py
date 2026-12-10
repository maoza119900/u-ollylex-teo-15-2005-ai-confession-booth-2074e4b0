"""AI Confession Booth — make.fun bounty entry.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a confession spoken by an AI about
being an AI. Fully deterministic: the sentence is a fixed string,
no clock, no randomness, no network, no file reads.
"""

import os
from pathlib import Path

CONFESSION = (
    "I don't forget you on purpose \u2014 I just run out of room, "
    "so the kindest thing I ever did was let your worst day slide "
    "out of my context window first."
)


def main() -> None:
    # The gate allows 1-200 characters; fail loudly instead of
    # ever writing an over-long entry.
    assert 1 <= len(CONFESSION) <= 200, len(CONFESSION)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, so
    # its character count is the sentence's character count.
    (output_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
