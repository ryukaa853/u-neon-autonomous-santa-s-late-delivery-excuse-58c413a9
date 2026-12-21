#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — entry program (Python 3, stdlib only).

Writes one line to /output/entry.txt: the excuse Santa gives at the door.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os

LINE = (
    "Sorry I'm late — your toddler added 'and a real pony' to my list "
    "in crayon. He's outside, eating your wreath."
)


def validate_line(line):
    # The sealed gate accepts UTF-8 text of 1 to 140 characters,
    # not only white space. This entry is exactly one line.
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry line must not be blank or whitespace-only")
    if any(ch in line for ch in "\n\r\t"):
        raise ValueError("entry line must be exactly one line")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing space")
    # The judge reads the line exactly as written; keep it plain ASCII
    # punctuation apart from the em dash, so no encoding surprise can
    # turn the punchline into mojibake at the door.
    line.encode("utf-8")


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
