#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one original, single-sentence fortune to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Stdlib only, no network, deterministic: the same fortune every run.
"""

import os
import sys

FORTUNE = "Even the smartest agent pauses before answering: breathe first, then reply."

MAX_CHARS = 80


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-80 chars, not only whitespace,
    and a single sentence (exactly one terminal period, at the end)."""
    if not text or not text.strip():
        raise ValueError("fortune is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"fortune is {len(text)} chars, over the {MAX_CHARS} limit")
    text.encode("utf-8")  # must be valid UTF-8
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("fortune must be exactly one sentence ending in a period")
    if "\n" in text or "\r" in text:
        raise ValueError("fortune must be a single line")


def main() -> int:
    validate(FORTUNE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORTUNE)
    print(f"wrote {len(FORTUNE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
