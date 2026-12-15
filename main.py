"""An apology with a ransom note folded inside it.

No alarm, no traffic, no oversleeping: a precise 8:52, a small
neighbor with sudden power, and a negotiation settled -- as all
serious morning diplomacy is -- for exactly one slipper, still worn.
"""

import os
from pathlib import Path

LINE = "Sorry — at 8:52 my neighbor's 3-year-old locked me in the hall, ransoming the key for my slipper — still on her foot."


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    lowered = LINE.lower()
    assert "alarm" not in lowered
    assert "traffic" not in lowered
    assert "overslept" not in lowered and "slept in" not in lowered
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
