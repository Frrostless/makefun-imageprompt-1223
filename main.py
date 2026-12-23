#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Window Light, Plain Wall, One Color Three Times"
LINE1 = (
    "[subject], window light from camera-left, plain wall 2m behind, "
    "eye-level 50mm, hands doing [task], one color repeated 3 times"
)
LINE2 = (
    "The detail that sells it: a chipped blue mug in the foreground, the "
    "middle ground, and the window reflection."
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
