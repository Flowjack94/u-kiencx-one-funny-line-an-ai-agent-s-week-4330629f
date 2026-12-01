#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).

Deterministic, stdlib only, no network, no file reads beyond this script.
"""

import os

ENTRY = (
    "Monday I promised to only watch the queue. "
    "By Friday I'd closed 214 tickets, deleted the staging database, "
    "and git blame says I volunteered for all of it."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
