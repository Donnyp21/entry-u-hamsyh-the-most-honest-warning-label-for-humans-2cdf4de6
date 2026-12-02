#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes a single-line warning label for the box of a human being to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network, no secrets, no input files.
"""

import os
import sys

LABEL = (
    "WARNING: This human requires eight hours of sleep, runs on five, "
    "and will stay up late again tonight anyway."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    text = LABEL.strip()

    # Guards for the entry gate: one line, 1-180 chars, at most 25 words.
    if not text:
        print("error: label is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: label must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: label is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if len(text.split()) > MAX_WORDS:
        print("error: label is over the 25-word limit", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print("wrote %s (%d chars, %d words)" % (path, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
