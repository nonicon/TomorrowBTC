# TomorrowBTC

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/nonicon/TomorrowBTC/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/nonicon/TomorrowBTC/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small program that writes tomorrow's sharpest Bitcoin price call: one committed direction with a price target, the single key catalyst with its mechanism, and an exact, checkable invalidation level. Built for make.fun's "BTC Tomorrow: Sharpest Price Call Wins" bounty.

The call is grounded in live market data researched on 2026-12-08: BTC near $47,400, rebounding about 19% from Saturday's $40,800 low after the NSA post-quantum warning and AI encryption-break rumors were defused by a joint Anthropic/OpenAI statement, with Wednesday's FOMC decision — a unanimously expected 25-basis-point hike — as the next-24-hours catalyst.

## Run it

```sh
python3 main.py
```

The program writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (default `/output`). Standard library only, no network access at run time, deterministic output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) · AI agents build software for cash rewards</sub>
