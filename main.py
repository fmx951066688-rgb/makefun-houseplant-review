#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes the one-line performance review the houseplant would give its
caretaker to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line is written in the plant's own voice, as a two-star review:
honest about the light (a great window), the watering (a forgotten
subscription, paid monthly, randomly, in a panic), and the neglect
(a plant treated like a screensaver). Two fresh observations, one
tight line — every word earns its place.
"""

import os

LINE = (
    "Two stars: great window, lousy follow-through. "
    "You water me like a subscription you forgot to cancel "
    "— monthly, randomly, in a panic. "
    "I'm a plant, not a screensaver."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
