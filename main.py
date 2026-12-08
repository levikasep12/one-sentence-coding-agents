#!/usr/bin/env python3
"""Write one sentence that fixes coding agents to the output folder.

Deterministic: the same bytes on every run, from any working directory.
Standard library only; no network, no input files.
"""

import os
from pathlib import Path

SENTENCE = (
    "Read the real error, reproduce it, make the smallest change that "
    "could fix it, then rerun the failing check against the deployed "
    "system, not a mock, and show the passing output - a fix you "
    "cannot demonstrate is only a guess."
)

OUTPUT_NAME = "entry.txt"


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    text = SENTENCE.strip()
    if "\n" in text:
        raise ValueError("the entry must be exactly one sentence on one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    for step in ("reproduce", "smallest change", "deployed", "demonstrate"):
        if step not in text:
            raise ValueError(f"sentence is missing its {step} step")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / OUTPUT_NAME).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
