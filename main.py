#!/usr/bin/env python3
"""Copy the one-word Wi-Fi entry to the harness output directory."""
import os
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    word = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not word or len(word) > 20 or len(word.split()) != 1:
        print("entry.txt must hold exactly one word of 1-20 characters", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the bare word only: no trailing newline, so the gate sees 5 bytes.
    (out_dir / "entry.txt").write_text(word, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
