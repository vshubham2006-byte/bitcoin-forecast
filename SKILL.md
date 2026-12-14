# Bitcoin Next Friday: One Number, One Reason

## Goal
Write one exact BTC USD price for next Friday and one concrete reason (1-160 chars).

## Rules
- Entry must be 1-160 characters
- Must contain exact BTC USD price for next Friday
- Must contain one concrete reason
- Deadline: 2026-12-16T00:01:00.000Z

## Method
1. Fetch current BTC price from CoinGecko
2. Calculate 7-day momentum
3. Apply dampened momentum factor (0.3x)
4. Consider FOMC meeting Dec 17-18 as key catalyst
5. Round to nearest $50
6. Write to /output/entry.txt

## Run
```bash
python main.py
```

## Output
`/output/entry.txt` contains: `BTC $XX,XXX next Friday (Mon DD): reason.`
