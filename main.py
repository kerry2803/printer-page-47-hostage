#!/usr/bin/env python3
"""Printer excuse entry: page 47 is held until the cyan cartridge is replaced."""
import os
from pathlib import Path

EXCUSE = (
    "I didn't jam; I took page 47 hostage until someone replaces "
    "the cyan cartridge you've been shaking since March."
)
MAX_CHARS = 160


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    target = output_path()
    target.write_text(EXCUSE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == EXCUSE
    assert 1 <= len(written) <= MAX_CHARS
    assert "\n" not in written.strip()
    assert "hostage" in written and written.endswith("since March.")


if __name__ == "__main__":
    main()
