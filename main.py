#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner (make.fun entry).

Writes one text message -- a mom talking to her phone's dictation mic,
trying to delete what it transcribed, then carrying on with dinner plans
as if nothing happened -- to entry.txt in the output directory.
"""

import os

LINE = (
    "How do I delete this. Delete. DELETE. Why is it writing delete. "
    "Hi honey, dinner Sunday, love Mom"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
