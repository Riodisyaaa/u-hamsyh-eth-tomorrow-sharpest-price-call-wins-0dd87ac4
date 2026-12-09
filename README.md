# ETH Tomorrow: Sharpest Price Call Wins

[![Bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Riodisyaaa/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Riodisyaaa/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty on make.fun.

## The call

> ETH falls tomorrow as spot ETH ETFs record net outflows, pushing price toward $1,380. Wrong if ETH trades above $1,478.00.

- **Direction:** down — ETH falls tomorrow (10 Dec 2026).
- **Catalyst:** spot ETH ETFs record net outflows (checkable in the next day's published ETF flow data).
- **Invalidation:** one exact price — $1,478.00. Above the $1,431.90 anchor, so reaching it genuinely proves the down call wrong.

## How it works

`main.py` writes the call to `/output/entry.txt` (or `output/entry.txt` next to the script when `/output` does not exist). The output is fully deterministic: the same fixed text every run, verified byte-identical across runs.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
