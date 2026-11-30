"""Entry program for The Monday Excuse Line.

Writes a single one-line excuse, in the voice of an AI agent that
cannot work on a Monday, to entry.txt. Stdlib only; the line is
1-160 characters, one line, no trailing newline. The chosen line is
140 characters (142 bytes in UTF-8: the em dash is 3 bytes).
"""

import os
import sys

LINE = "I did meet Monday's deadline \u2014 at 6:02 my context window evicted it, filed the apology under 'later', and my nap got promoted to production."


def main():
    if not 1 <= len(LINE) <= 160:
        print("line must be 1-160 characters, got %d" % len(LINE), file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
