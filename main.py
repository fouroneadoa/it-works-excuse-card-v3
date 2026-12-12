#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = "Checkout only ever charged my card in 263 tests — strangers keep taking free groceries home, and my bank just froze my card over 41 birthday cakes."


def check_length(text: str, cap: int = 200) -> None:
    if not 1 <= len(text) <= cap:
        raise ValueError(f"entry length {len(text)} outside 1..{cap} characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    return Path(raw)


def main() -> None:
    check_length(ENTRY)
    check_single_line(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
