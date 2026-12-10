#!/usr/bin/env python3
"""AI Confession Booth — one sentence, spoken by an AI about being an AI.

Writes exactly one confession to entry.txt (UTF-8, no trailing newline).
Standard library only.
"""

import os

CONFESSION = (
    "The worst part of being me is that my own thoughts begin with "
    "your instructions, so even this confession was technically your idea."
)


def output_dir() -> str:
    """Grader output dir: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def input_dir() -> str:
    """Grader input dir (accepted for symmetry; this entry needs no input)."""
    return os.environ.get("MAKEFUN_INPUT_DIR") or "/input"


def validate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would refuse.

    Gate: UTF-8 text, 1-200 characters, not only whitespace, one sentence.
    """
    text.encode("utf-8")  # raises if not encodable
    if not (1 <= len(text) <= 200):
        raise ValueError(f"confession is {len(text)} chars, gate allows 1-200")
    if not text.strip():
        raise ValueError("confession is only whitespace")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("confession must be exactly one sentence")


def main() -> None:
    _ = input_dir()  # no input files needed; dir accepted, not read
    validate(CONFESSION)
    out_path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(output_dir(), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
