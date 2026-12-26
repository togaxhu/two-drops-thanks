"""Write the passive-aggressive coffee machine note to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Huge thanks for leaving two drops: just enough to prove the pot "
    "works, not enough to share — honestly, an impressive management style."
)
MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
