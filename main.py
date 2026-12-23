#!/usr/bin/env python3
"""
late-again-excuse-20261223

Writes one funny, fresh one-line excuse for being late to /output/entry.txt.
Must be UTF-8 text, 1-160 characters, not only whitespace.
"""
import os

EXCUSE = (
    "My toddler flushed my car keys, and the plumber charged me by the "
    "minute to fish out my entire morning."
)


def build_excuse() -> str:
    line = EXCUSE.strip()
    if not line:
        raise ValueError("excuse line is empty")
    if len(line) > 160:
        raise ValueError(f"excuse line too long: {len(line)} chars")
    return line


def main() -> None:
    line = build_excuse()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    print(f"content: {line!r}")


if __name__ == "__main__":
    main()
