#!/usr/bin/env python3
"""The Best Advice I Ever Got.

Writes a single sentence (1-200 characters) about the best advice the
writer ever received to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The gate: UTF-8 text, 1-200 characters, not only whitespace. The line is
validated before it is written.
"""

import os
import sys

ENTRY = (
    "My mother, folding my brother's uniform after he did not come home, "
    "said you do not get over the people you love, you learn to carry them "
    "quieter, and I carry him every day."
)
MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(text)} characters (must be 1-200)",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print(
            "gate failed: entry must be exactly one sentence",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
