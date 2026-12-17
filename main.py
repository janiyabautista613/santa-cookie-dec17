# SPDX-License-Identifier: MIT
"""Santa's cookie note: exactly twelve words, left after the cookies.

Writes the note to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR``
(default ``/output``), as the make.fun program/v1 gate expects.
"""

import os
from pathlib import Path

# Final note, counted word by word (exactly 12):
# Your(1) cookies(2) made(3) my(4) heart(5) jingle(6) louder(7)
# than(8) sleigh(9) bells(10). Thank(11) you(12)!
# Warm gratitude first, a joyful Santa image (a heart that jingles),
# and plain, correct grammar a kitchen-table thank-you would use.
NOTE = "Your cookies made my heart jingle louder than sleigh bells. Thank you!"


def main() -> None:
    words = NOTE.split()
    if len(words) != 12:
        raise ValueError(f"note must be exactly 12 words, got {len(words)}")
    if not 1 <= len(NOTE) <= 200:
        raise ValueError("note must be 1-200 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
