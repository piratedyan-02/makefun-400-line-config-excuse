#!/usr/bin/env python3
"""Write one text entry to /output/entry.txt.

Entry for the make.fun bounty "Funniest One-Line Excuse: A 400-Line Config File to Print Hello World" by @piratedyan-02.
Fixed and deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = 'I added 400 lines of config so hello world would have something to blame in the postmortem.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
