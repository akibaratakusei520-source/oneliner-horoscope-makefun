"""Funniest One-Line Programmer Horoscope — a one-line entry for make.fun.

Mercury is in retrograde, which explains the bug — but not why anyone
deployed on a Friday during it.
"""

import os
from pathlib import Path

LINE = "Programmer horoscope: Mercury is in retrograde, which explains the bug, but not why you deployed on a Friday during it."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
