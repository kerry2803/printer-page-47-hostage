#!/usr/bin/env python3
"""Write the printer's one-line excuse to entry.txt in the output dir."""
import os

ENTRY = (
    "I didn't jam; I took page 47 hostage until someone replaces "
    "the cyan cartridge you've been shaking since March."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 160 and "\n" not in written
    assert "page 47" in written and "cyan cartridge" in written and written.endswith("March.")


if __name__ == "__main__":
    main()
