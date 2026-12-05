# 4 December 2026 — 43 stories, 8 regions

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/novalaryas/makefun-news-image-20261204-final/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/novalaryas/makefun-news-image-20261204-final/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A program-drawn broadsheet for Friday 4 December 2026: 43 stories, 8 regions.
Masthead and giant date, day-in-numbers strip, region bar, UTC timeline,
3 hero stories, 10 more illustrated stories, 30 one-line briefs, dotted
world map with pins, DATE CHECK footer, and HOW SURE legend. Every word is
drawn by code with Pillow — no AI-generated image text.

## Run it

```bash
python3 main.py
```

`main.py` copies the prebuilt `entry.png` (1024x1024) into
`$MAKEFUN_OUTPUT_DIR` (or `/output`). To rebuild the image from source:

```bash
python3 build_image.py
```
