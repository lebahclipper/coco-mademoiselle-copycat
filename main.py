#!/usr/bin/env python3
"""Write one DIY perfume recipe inspired by Coco Mademoiselle's public notes."""
import os
from pathlib import Path

ENTRY = """Orange Rose, Coco-inspired (makes one 10 ml spray)
Kit: 10 ml glass spray bottle, pipette, 8 ml perfumer's alcohol (or 96% vodka), fragrance/essential oils below.
1) Base first, straight into the bottle: patchouli 2 drops, vetiver 1, vanilla 2, white musk 3.
2) Heart: May rose 4, jasmine 3, lychee 2 (the juicy sparkle).
3) Top: Sicilian orange 5, bergamot 4. Swirl 5 seconds, add the alcohol, leave a small air gap, cap and shake 10 seconds.
Label the date. Macerate dark and cool 7-14 days, shaking daily; sniff a paper strip on day 3: add 1-2 drops orange if flat, 1 drop musk if sharp. Patch-test 24h first, avoid broken skin and sun on fresh citrus. Bright opening, rosy heart, soft musky dry-down."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
