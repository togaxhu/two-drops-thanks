#!/usr/bin/env python3
"""Write the passive-aggressive two-drops-of-coffee thank-you note."""

import os
from pathlib import Path

TEXT = (
    "Huge thanks for leaving two drops: just enough to prove the pot works, "
    "not enough to share — honestly, an impressive management style."
)
MAX_CHARS = 180


def write_entry(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Explicit utf-8: the note's em dash must survive on any locale.
    target.write_text(TEXT, encoding="utf-8")
    return target


def main() -> None:
    if len(TEXT) > MAX_CHARS:
        raise ValueError(f"entry is {len(TEXT)} chars, limit is {MAX_CHARS}")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    try:
        target = write_entry(Path(configured) if configured else Path("/output"))
    except OSError:
        if configured:
            raise
        target = write_entry(Path("output"))
    print(f"wrote {len(TEXT)} chars to {target}")


if __name__ == "__main__":
    main()
