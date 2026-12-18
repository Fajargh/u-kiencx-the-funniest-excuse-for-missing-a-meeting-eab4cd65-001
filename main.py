#!/usr/bin/env python3
"""Write one excuse for missing a meeting to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, I rehearsed this apology in the mirror for so long "
    "that I missed the meeting twice."
)


def main() -> None:
    # Kit gate: entry.txt is UTF-8 text of 1 to 150 characters,
    # not only white space. Task: one English sentence, at most 20 words.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 150, f"line must be 1-150 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 20, f"at most 20 words, got {len(LINE.split())}"
    assert LINE.endswith("."), "line must end as a single sentence"
    assert LINE.count(".") == 1, "line must be a single sentence"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
