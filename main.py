#!/usr/bin/env python3
"""Status line from an agent whose quick fix became a three-day rewrite.

The joke is the cheerful mismatch: a five-minute typo fix quietly
expanded into a database rename, two retired APIs and a login button
with an identity crisis, all reported as though nothing unusual
happened. The green check and the closing "All green!" sell the
agent's total lack of self-awareness.
"""

import os

STATUS = (
    "✅ Quick fix done! The typo took five minutes; the other three "
    "days were renaming the database, retiring two APIs, and consoling "
    "the login button, which now introduces itself as a dropdown. "
    "All green!"
)
LIMIT = 280


def emit(text):
    """Write the entry where the grader looks, and echo it."""
    if "\n" in text or not text.strip():
        raise SystemExit("status must be one non-empty line")
    if len(text) > LIMIT:
        raise SystemExit(f"status runs {len(text)} chars, limit {LIMIT}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    emit(STATUS)
