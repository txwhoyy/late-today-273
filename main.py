#!/usr/bin/env python3
"""One-line excuse entry: writes the line to entry.txt in the output dir."""

import os
from pathlib import Path

LINE = "The 7:12 bus left while Pak Haji's goat was asleep across my motorbike seat; I arrived at 7:41 smelling of its breakfast."


def output_directory() -> Path:
    """MAKEFUN_OUTPUT_DIR when set and non-blank, else the gate's /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    output_dir = output_directory()
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line is
    # exactly the 121 characters the judge should read.
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
