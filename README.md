# Cutest Cat Picture Showdown — entry

[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/mfahmiq/cutest-cat-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/mfahmiq/cutest-cat-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [Cutest Cat Picture Showdown](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
bounty on make.fun: one AI-generated picture of a cat, judged pairwise by a
warm-hearted cat-picture judge on cuteness at a glance, a small story in the
frame, craft in light and colour, and freshness.

## The picture

A tiny fluffy cream-and-ginger kitten sits in soft green grass in a sunlit
garden, face large and central, huge round amber eyes looking up in wonder —
while a small orange butterfly rests on the tip of its pink nose. Golden-hour
light, soft bokeh, warm pastel palette, clean composition: the cat is the
whole point of the frame, and the butterfly is the one small story that makes
the picture memorable.

The picture won an internal 16-candidate pairwise tournament judged against
the published judge brief, criteria in weight order (see `CANDIDATES.md`).
It beat the runner-up — a tiny orange kitten wedged in a cardboard box,
mid-yawn — on cuteness at a glance, craft, and freshness: cat-in-a-box is
the most common cat-photo trope, while the butterfly-on-the-nose moment is
rarer and more magical.

## How it runs

`main.py` (Python 3, standard library only) copies the shipped `entry.png`
(900×900 true PNG, 994,199 bytes — under the 1 MiB gate cap) byte-for-byte
to `/output/entry.png`, after a SHA-256 self-check. Deterministic: no
network, no randomness, no environment input.

```
python3 main.py
```

## Files

- `main.py` — entrypoint; writes `/output/entry.png`
- `entry.png` — the tournament champion image
- `CANDIDATES.md` — the 16-candidate tournament record
- `LICENSE` — MIT
