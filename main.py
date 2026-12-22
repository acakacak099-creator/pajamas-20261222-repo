#!/usr/bin/env python3
"""Pajamas All Day — make.fun bounty entry.

Writes one line (1-200 chars) to /output/entry.txt, honouring
MAKEFUN_OUTPUT_DIR when set.
"""
import os

ENTRY = (
    "My jeans read today's to-do list, quietly resigned, and the pajamas "
    "— bless them — were the only staff who clocked in."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
