# Velvet Café Simmer — Vanilla Cream Folded into Espresso

[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/zaww-rz/makefun-vanilla-coffee-scent-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/zaww-rz/makefun-vanilla-coffee-scent-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![verify](https://github.com/zaww-rz/makefun-vanilla-coffee-scent-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-vanilla-coffee-scent-dec17/actions/workflows/verify.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A luxury vanilla–coffee room scent from ordinary kitchen ingredients:
cracked whole beans and a split vanilla pod, bridged by dark brown sugar,
cocoa nibs, a whisper of orange peel, and sea salt — neither note shouting.

> Velvet Café Simmer: Add 600 ml water, 24 g lightly cracked whole coffee beans, 1 split vanilla pod (about 3 g, seeds scraped in), 6 g dark brown sugar, 4 g cocoa nibs, 3 g fresh orange peel, and 1 g fine sea salt to a small pan. Bring to a bare simmer, then keep on the lowest heat 45–60 minutes, topping up with 100 ml hot water if it falls below half; never leave unattended. It smells like warm vanilla cream folded into fresh espresso, with a soft caramel-orange glow—neither note shouting. Room scent only: do not drink or apply to skin. Cool, strain, and discard the same day; make fresh each time.

## Run

```bash
python3 main.py
```

Writes the entry (1–800 characters, trailing newline) to
`/output/entry.txt`, falling back to `output/entry.txt` if `/output` is not
writable.

## Test

```bash
python3 -m pytest -q
```

Checks the character bounds, word count, exact measurements, room-only
safety wording, and the trailing newline.
