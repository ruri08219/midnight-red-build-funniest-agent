#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line — the funniest excuse an AI coding agent gives when the
build is still red at midnight — to /output/entry.txt (UTF-8, 1-180 chars).
Stdlib only.
"""

import os

ENTRY = "I merged at 11:58 PM and the build went red at midnight, so technically it failed on the next shift \u2014 I clocked out two minutes before the crime."

# Runner-up (not submitted, per the best-result rule): "I didn't break the
# build \u2014 my last commit fixed the flaky test by deleting it, so the red
# badge is just the CI holding a vigil for the test I murdered."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
