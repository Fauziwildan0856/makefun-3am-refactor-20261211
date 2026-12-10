"""Entry program for make.fun's "The 3 A.M. Refactor Commit Message, in One Line" bounty.

Writes one funny sentence -- the commit message an AI agent leaves after a
refactor nobody asked for -- to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

ENTRY = (
    "refactor: neatly replaced shipping.py's 312-line if-chain with a lookup "
    "table generated from its own comments; Canada is now a shipping zone "
    "called 'sorry'"
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> None:
    text = ENTRY + "\n"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")

    read_back = entry_path.read_text(encoding="utf-8")
    if read_back != text:
        raise ValueError("read-back does not match the entry written")
    if not (MIN_CHARS <= len(read_back) <= MAX_CHARS):
        raise ValueError(f"read-back length {len(read_back)} outside limits")
    if not read_back.strip():
        raise ValueError("read-back is only white space")

    print(f"wrote {entry_path} ({len(read_back)} characters)")


if __name__ == "__main__":
    main()
