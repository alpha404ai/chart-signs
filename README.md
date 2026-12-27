# Do chart signs work?

![12 chart signs](cover.png)

Books say "buy" when you see a hammer or a golden cross. This file counts what Bitcoin really did after each sign, next to **any normal day**.

## Run it

You need Python. Nothing else to install, no account, no key.

```
$ python signs.py

2018-04-24 to 2026-12-22. Any day: Bitcoin was higher 30 days later 54% of the time.

sign                seen  higher later  against any day  average move
golden cross           9           67%          +13 pts         +7.7%   seen too rarely
RSI over 70           76           64%          +11 pts         +8.6%
3 green days         343           59%           +6 pts         +7.1%
doji                 360           57%           +4 pts         +3.5%
new 20-day high      215           57%           +4 pts         +6.2%
MACD cross           112           57%           +4 pts         +5.6%
engulfing            295           56%           +2 pts         +5.1%
3 red days           323           49%           -5 pts         +0.6%
hammer                90           48%           -6 pts         +1.4%
RSI under 30          34           47%           -7 pts         +1.0%
new 20-day low       169           47%           -7 pts         -1.4%
death cross            8           38%          -16 pts         -1.6%   seen too rarely
squeeze              115           32%          -21 pts         -1.8%
```

## How to read it

- **any day** is the line to beat: 54%. A sign with 56% tells you almost nothing.
- **seen too rarely** means fewer than 30 times. Nobody can learn much from 9 examples.
- Look 7 days ahead: `python signs.py --days 7`

## Add your own sign

One line in `SIGNS`. Ask Claude Code: *"Add this sign: [describe it]. Run the test. Is it better than any normal day?"*

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
