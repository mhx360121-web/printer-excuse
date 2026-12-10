#!/usr/bin/env python3
"""The printer heard the deadline and unionized — it only prints on days ending in 'someday'.
"""
import os

# The entry, exactly as submitted.
LINE = (
    "The printer jammed because it heard the deadline "
    "and decided to unionize — it only prints on days ending in 'someday'."
)

LIMIT = 160  # the entry may not exceed 160 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
