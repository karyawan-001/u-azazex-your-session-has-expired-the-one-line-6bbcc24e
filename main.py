#!/usr/bin/env python3
"""Write one expired-session notice, funny and painful, to entry.txt.

The program holds a single line: the familiar "your session has expired,
please log in again" message, rewritten so the sting lands on the last
words. Running it writes the line to <output>/entry.txt, where <output>
is MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
import sys

LINE = (
    "Your session has expired: it held on until you'd finished "
    "everything except the last step, then died. "
    "Log in again and redo it all, but angrier."
)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    if not (1 <= len(LINE) <= 199):
        return fail(f"line is {len(LINE)} characters, must be 1-199")
    if not LINE.strip():
        return fail("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        return fail("line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
