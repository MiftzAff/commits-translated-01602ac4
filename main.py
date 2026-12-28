#!/usr/bin/env python3
"""Entry for make.fun bounty: do one small job and get hired.

Writes one short script (<=1000 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): company, job, work, lead score/ask,
work again, lead score/last word.
"""
import os
from pathlib import Path

ENTRY = """COMPANY: Crumb & Craft sells sourdough and rye, baked at dawn.
JOB: Write the card for yesterday's loaves. Honest, and name the half price.
WORK: "Yesterday's sourdough and rye, half price. Still perfectly edible."
LEAD, 5/10: "'Perfectly edible' is what people say about airport sandwiches. What is each loaf actually best for now?"
WORK AGAIN: "Baked yesterday, better today: sourdough for grilled cheese, rye for soup-dunking and crumbs. Half price until the basket's empty."
LEAD, 9/10: "Now it sells the second day instead of apologising for it. You're hired for the morning shift."
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
