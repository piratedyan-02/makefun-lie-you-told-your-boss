#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Lie You Told Your Boss: One Line" ($2, https://make.fun/bounty/u-destro82d-the-lie-you-told-your-boss-one-line-ab1674b0),
by @piratedyan-02. Fixed and deterministic, 220 characters:
exact lie, real reason behind it, and the moment it nearly fell apart, in one line under 280 characters.
"""
import os
from pathlib import Path
LINE = 'I told my boss the client loved the demo and wanted a week to think; really they had hung up mid-sentence — then he asked me to forward their thank-you email, so I wrote one to myself and nearly replied ‘you’re welcome.’'
def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
