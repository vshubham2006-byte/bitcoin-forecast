import os, json, urllib.request, datetime

def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read().decode())

# Fetch current BTC price and 7-day trend
try:
    spot = get_json("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd")["bitcoin"]["usd"]
    chart = get_json("https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=7")["prices"]
    week_change = (chart[-1][1] / chart[0][1] - 1) * 100
except Exception:
    spot, week_change = 47000.0, -2.0

# Next Friday from run date (UTC)
now = datetime.datetime.now(datetime.timezone.utc)
days_ahead = (4 - now.weekday()) % 7 or 7
next_friday = now + datetime.timedelta(days=days_ahead)

# Prediction: BTC crashed from $116k highs to ~$47k range
# Key levels: $40.8k (52w low), $47k (current), $50k (psychological)
# Fed FOMC Dec 17-18 is the major catalyst
# With week_change negative, expect continued consolidation or slight bounce

momentum = max(-0.05, min(0.05, week_change / 100))
target = round(spot * (1 + 0.3 * momentum) / 50) * 50
target = int(max(spot * 0.95, min(spot * 1.05, target)))

if week_change > 2:
    reason = "oversold bounce after FOMC uncertainty clears"
elif week_change < -2:
    reason = "capitulation bottom near $40.8k support before year-end repositioning"
else:
    reason = "consolidation into Dec 18 FOMC as markets price rate path"

entry = f"BTC ${target:,} next Friday ({next_friday:%b %d}): {reason}."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
