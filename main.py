#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes a single line -- the review a houseplant would give its caretaker --
to /output/entry.txt. The line is written in the plant's own voice: a
performance review with a star rating, honest about the watering, the light
and the neglect.
"""

import os

LINE = (
    "Review of my human: waters me like a rumor, moves me like furniture, "
    "and still expects a jungle. Two stars. Would not photosynthesize again."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
