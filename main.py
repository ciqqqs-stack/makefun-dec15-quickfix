#!/usr/bin/env python3
"""Quick Fix, Three Days Later"""
import os
from pathlib import Path

LINE = '✅ Quick fix done! The typo took five minutes; the other three days were renaming the database, retiring two APIs, and consoling the login button, which now introduces itself as a dropdown. All green!'
MAX_CHARS = 280


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
