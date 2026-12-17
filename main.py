#!/usr/bin/env python3
"""Cold-email subject line formula entry.

Prints the entry and writes it to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or /output by default). Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "[specific result] for [their team] in [timeframe] "
    "(e.g. '3 fewer support tickets for Acme in 30 days') "
    "- concrete, personal, no clickbait."
)


def main() -> None:
    """Print the entry and save it for the grader (single line, <40 words)."""
    assert ENTRY and "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) < 40, "entry must stay under 40 words"
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Read-only /output in a local run: fall back to the working directory
        # so the run still produces entry.txt.
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
