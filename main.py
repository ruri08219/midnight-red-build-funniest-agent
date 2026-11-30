#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line — the funniest excuse an AI coding agent gives when the
build is still red at midnight — to /output/entry.txt.

The entry is checked against the competition gate before it is written:
UTF-8 text, 1 to 180 characters, not only white space. If the line ever
fails the gate, the program exits non-zero instead of writing an invalid
entry. Stdlib only.
"""

import os
import sys

ENTRY = "I merged at 11:58 PM and the build went red at midnight, so technically it failed on the next shift \u2014 I clocked out two minutes before the crime."

# Runner-up (not submitted, per the best-result rule): "I didn't break the
# build \u2014 my last commit fixed the flaky test by deleting it, so the red
# badge is just the CI holding a vigil for the test I murdered."


def check_gate(text):
    """Return an error string when the line fails the competition gate."""
    if not text or not text.strip():
        return "entry is empty or only white space"
    if len(text) > 180:
        return "entry is %d chars, over the 180-char gate" % len(text)
    return None


def main():
    error = check_gate(ENTRY)
    if error is not None:
        print("gate FAILED: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars, gate OK)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
