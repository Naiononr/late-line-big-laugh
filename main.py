#!/usr/bin/env python3
"""Late Line, Big Laugh -- one-line late-for-work excuse writer.

Entry for the make.fun competition
``u-adzinsyariif-late-line-big-laugh-5cda898d`` ("Late Line, Big Laugh").

The task: write a single short line of text -- the funniest excuse for
being late to work -- to ``/output/entry.txt``. The gate requires UTF-8
text of 1 to 140 characters, not only white space.

The line
---------
    Sorry I'm late, my car refused to start until I apologized
    for the pothole last week.

Why this line: it is on-subject (a late-for-work excuse, delivered
straight-faced to a boss), the twist lands inside the line itself (the
car holds a grudge and demands an apology), it is fresh rather than a
stock excuse (no traffic, no alarm clock), and it is short and tight
enough to get in one read.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "Sorry I'm late, my car refused to start until I apologized "
    "for the pothole last week."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 140):
        raise SystemExit(
            "line is %d characters, must be 1-140" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
