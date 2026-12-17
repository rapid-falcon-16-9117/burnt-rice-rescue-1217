#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes entry.txt (1-280 chars, exactly three numbered steps) to
$MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import re
from pathlib import Path

TEXT = (
    "1) Kill heat now; don't stir or scrape for 5 minutes—smoke sinks into soft grains. "
    "2) Lift only top 2/3 with flat spoon into clean bowl, leaving 1cm crust untouched. "
    "3) Lay 1 bread slice on top, lid ajar 3 minutes; remove bread, rest uncovered 2 minutes, no water added."
)


def self_check(text: str) -> None:
    """Gate guard: 1-280 chars and exactly three numbered steps (1) 2) 3))."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    steps = re.findall(r"(?:^|\s)([123])\)\s", text)
    if steps != ["1", "2", "3"]:
        raise ValueError(f"entry must have exactly steps 1) 2) 3), got {steps}")


def main() -> None:
    self_check(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
