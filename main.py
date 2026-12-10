#!/usr/bin/env python3
"""The printer heard the deadline and unionized: it only prints on days ending in 'someday'.
"""
import os

LINE = "The printer jammed because it heard the deadline and decided to unionize — it only prints on days ending in 'someday'."

LIMIT = 160  # the competition caps the entry at 160 characters


def main() -> None:
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
