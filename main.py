#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun
u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.

Writes one line, at most 199 characters: the funniest possible excuse for
arriving late to a meeting, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The excuse: the front door — a device that is supposed to let you out —
# holds you hostage behind a firmware update and a terms-of-service screen
# at 8:59 in the morning. The joke lands on the last clause: you were not
# locked out, you were locked in by paperwork.
LINE = (
    "Sorry I'm late \u2014 my front door updated its firmware at 8:59 "
    "and made me accept new terms before letting me out."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"error: line is {len(LINE)} characters, must be 1-199",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
