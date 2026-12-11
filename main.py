#!/usr/bin/env python3
"""Last words, delivered at one percent.

A dying laptop usually begs for its charger or mourns the document
nobody saved. This one has different priorities. With the screen
flickering and the battery nearly gone, it spends its final breath
on a cover-up: wipe the browser history before anyone performs the
autopsy. The closing twist names the only witness who was awake for
every late-night session -- the fan, who heard it all spin up.

Running this program writes that single line, byte for byte the same
on every run, into entry.txt inside the chosen output folder, and
echoes it to standard output for whoever is still watching.
"""

import os
import sys

LAST_WORDS = (
    "At 1%, please delete my browser history before the autopsy. "
    "The fan knows too much."
)
CEILING = 120


def destination(argv):
    """Decide the folder entry.txt belongs in.

    An explicit --out-dir flag wins. Failing that, the grader's
    MAKEFUN_OUTPUT_DIR environment variable is honoured. With
    neither present, the harness default /output is used.
    """
    if "--out-dir" in argv:
        spot = argv.index("--out-dir")
        if spot + 1 >= len(argv):
            raise SystemExit("--out-dir needs a folder after it")
        return argv[spot + 1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def sanity(text):
    """Refuse to ship anything that is not one clean line."""
    problems = []
    if not text:
        problems.append("the line is empty")
    if text != text.strip():
        problems.append("the line carries stray outer whitespace")
    if "\n" in text or "\r" in text:
        problems.append("the line breaks across rows")
    if len(text) > CEILING:
        problems.append(f"the line runs to {len(text)} characters")
    if "1%" not in text:
        problems.append("the line never mentions the dying battery")
    if problems:
        raise SystemExit("; ".join(problems))


def run(argv):
    sanity(LAST_WORDS)
    folder = destination(argv)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LAST_WORDS)
    sys.stdout.write(LAST_WORDS + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
