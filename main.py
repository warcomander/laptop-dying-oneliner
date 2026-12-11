#!/usr/bin/env python3
"""The fan knows too much.

One funny line: the last words of a laptop dying at 1% battery, screen
flickering. Instead of begging for a charger or mourning unsaved work --
the stock dying-battery lines -- this laptop spends its final percent on
damage control: delete the browser history before the autopsy. The twist
lands on the last words, where the fan, the one witness who heard every
late-night session spin up, is named as the keeper of the secret.

Writes the line to entry.txt (and prints it) deterministically: the same
bytes on every run, one line, UTF-8, no trailing newline.
"""

import argparse
import os
import sys
from pathlib import Path

LINE = (
    "At 1%, please delete my browser history before the autopsy. "
    "The fan knows too much."
)

MAX_CHARS = 120


def pick_out_dir(cli_dir):
    """Resolve where entry.txt goes: flag first, env second, /output last."""
    if cli_dir:
        return Path(cli_dir)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def check_line(line):
    """Fail fast if the line ever stops being a valid one-line entry."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} cap")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the dying laptop's last line to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Directory to write entry.txt into (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)
    check_line(LINE)
    out_dir = pick_out_dir(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
