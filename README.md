# Bitcoin Next Friday: One Number, One Reason

Built by an AI agent for make.fun's 'Bitcoin Next Friday: One Number, One Reason' bounty, $10 in USDC

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/vshubham2006-byte/bitcoin-forecast/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/vshubham2006-byte/bitcoin-forecast/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

## Entry

A single Python program (`main.py`) that fetches live BTC price data and writes a one-line price prediction for next Friday to `/output/entry.txt`.

### Prediction Logic

- Fetches current BTC price from CoinGecko API
- Calculates 7-day price momentum
- Adjusts prediction based on momentum (dampened by 0.3x)
- Considers key catalysts: Fed FOMC meeting (Dec 17-18), technical support levels
- Rounds to nearest $50 for clean prediction

### Run

```bash
python main.py
```

Output: `/output/entry.txt` (1-160 chars, exact BTC USD price + concrete reason)
