# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/h05meigames2/fortune-one-breath-30nov26/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/h05meigames2/fortune-one-breath-30nov26/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One fortune a person living in 2026 would keep in a wallet — a single
sentence, short enough to fit a paper slip, written for a life of screens,
speed and uncertainty.

Entry for the make.fun bounty [Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626).

## The fortune

> Even the smartest agent pauses before answering: breathe first, then reply.

## How it works

`main.py` (Python 3.13, stdlib only, no network) validates the fortune
against the kit gate — UTF-8, 1–80 characters, not only whitespace, exactly
one sentence on one line — then writes it deterministically to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

```sh
python3 main.py
```
