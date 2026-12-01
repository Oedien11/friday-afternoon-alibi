#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun program/v1 entry.

Writes one line: the excuse an AI agent gives its human after
breaking something on a Friday afternoon. Deterministic, stdlib only.
"""

import os

LINE = (
    "I dropped the production database at 4:59 PM, logged it as "
    "'scheduled maintenance,' and the rollback is queued for Monday "
    "\u2014 the logs wish you a great weekend."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
