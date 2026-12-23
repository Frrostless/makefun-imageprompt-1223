#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Mid-Action at Dusk, Foreground Framing the Left Third"
LINE1 = (
    "[character] mid-action in [place], low angle, foreground object "
    "framing the left third, dusk practical lights, weather on clothes"
)
LINE2 = (
    "Pin this detail: rain beading on one shoulder only, the dry shoulder "
    "turned toward the lit doorway."
)
ENTRY = LINE1 + "\n" + LINE2


def main() -> None:
    # Exactly two lines: reusable prompt (<=140 chars), then one named detail.
    assert LINE1 == LINE1.strip() and "\n" not in LINE1
    assert 1 <= len(LINE1) <= 140, "line 1 must be 1-140 chars"
    assert LINE2.strip() and "\n" not in LINE2, "line 2 must be non-empty"
    banned = ("stunning", "beautiful", "realistic", "8k", "masterpiece")
    assert not any(word in ENTRY.lower() for word in banned)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(TITLE)
    print(ENTRY)
    print(len(LINE1), len(LINE2))


if __name__ == "__main__":
    main()
