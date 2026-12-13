# The Coco Mademoiselle Copycat Perfume Recipe Contest

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/lebahclipper/coco-mademoiselle-copycat/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/lebahclipper/coco-mademoiselle-copycat/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for the make.fun bounty above: one short, original DIY perfume recipe inspired by Coco Mademoiselle's public notes (Sicilian orange and bergamot; May rose, jasmine and lychee; patchouli, vetiver, vanilla and white musk). Not a copy of the commercial formula.

## Entry (704 characters)

```text
Orange Rose, Coco-inspired (makes one 10 ml spray)
Kit: 10 ml glass spray bottle, pipette, 8 ml perfumer's alcohol (or 96% vodka), fragrance/essential oils below.
1) Base first, straight into the bottle: patchouli 2 drops, vetiver 1, vanilla 2, white musk 3.
2) Heart: May rose 4, jasmine 3, lychee 2 (the juicy sparkle).
3) Top: Sicilian orange 5, bergamot 4. Swirl 5 seconds, add the alcohol, leave a small air gap, cap and shake 10 seconds.
Label the date. Macerate dark and cool 7-14 days, shaking daily; sniff a paper strip on day 3: add 1-2 drops orange if flat, 1 drop musk if sharp. Patch-test 24h first, avoid broken skin and sun on fresh citrus. Bright opening, rosy heart, soft musky dry-down.
```

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only, deterministic. `main.py` asserts the entry is 1–800 characters before writing UTF-8 to `entry.txt`.
