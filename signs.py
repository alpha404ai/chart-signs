"""Do chart signs work? After each sign: how often was Bitcoin higher later, against any normal day.

python signs.py               look 30 days ahead
python signs.py --days 7      look 7 days ahead
python signs.py --file my.csv your own prices: date,open,high,low,close
"""
import argparse, csv
from statistics import mean, pstdev

ap = argparse.ArgumentParser()
ap.add_argument("--file", default="btc.csv")
ap.add_argument("--days", type=int, default=30)
A = ap.parse_args()
R = list(csv.DictReader(open(A.file, encoding="utf-8")))
O, H, L, C = ([float(r[k]) for r in R] for k in ("open", "high", "low", "close"))
avg = lambda n, i: mean(C[i - n + 1:i + 1])
up = lambda i: C[i] > O[i]
body = lambda i: abs(C[i] - O[i])
def ema(x, n):
    k, out = 2 / (n + 1), [x[0]]
    for v in x[1:]: out.append(v * k + out[-1] * (1 - k))
    return out
def rsi14():
    out, g, l = [50.0], 0.0, 0.0
    for i in range(1, len(C)):
        d = C[i] - C[i - 1]; u, w = max(d, 0), max(-d, 0)
        if i <= 14: g += u / 14; l += w / 14
        else:       g = (g * 13 + u) / 14; l = (l * 13 + w) / 14
        out.append(100 - 100 / (1 + g / (l or 1e-9)))
    return out
RSI = rsi14()
MACD = [a - b for a, b in zip(ema(C, 12), ema(C, 26))]
SIG = ema([0.0] + MACD[1:], 9)
WIDTH = [0.0] * 20 + [pstdev(C[i-19:i+1]) / avg(20, i) for i in range(20, len(C))]

SIGNS = {
    "RSI over 70":    lambda i: RSI[i] > 70 >= RSI[i - 1],
    "3 green days":   lambda i: up(i) and up(i-1) and up(i-2) and C[i] > C[i-1] > C[i-2],
    "new 20-day high": lambda i: C[i] > max(C[i-20:i]) and C[i-1] <= max(C[i-21:i-1]),
    "doji":           lambda i: body(i) < .1 * (H[i] - L[i] or 1),
    "MACD cross":     lambda i: MACD[i] > SIG[i] and MACD[i-1] <= SIG[i-1],
    "engulfing":      lambda i: up(i) and not up(i-1) and C[i] > O[i-1] and O[i] <= C[i-1],
    "3 red days":     lambda i: not up(i) and not up(i-1) and not up(i-2) and C[i] < C[i-1] < C[i-2],
    "hammer":         lambda i: min(O[i], C[i]) - L[i] > 2 * body(i) and H[i] - max(O[i], C[i]) < body(i) and C[i] < avg(10, i),
    "RSI under 30":   lambda i: RSI[i] < 30 <= RSI[i - 1],
    "new 20-day low": lambda i: C[i] < min(C[i-20:i]) and C[i-1] >= min(C[i-21:i-1]),
    "golden cross":   lambda i: avg(50, i) > avg(200, i) and avg(50, i-1) <= avg(200, i-1),
    "death cross":    lambda i: avg(50, i) < avg(200, i) and avg(50, i-1) >= avg(200, i-1),
    "squeeze":        lambda i: WIDTH[i] < min(WIDTH[i-120:i]),
}

def test(sign, ahead):
    hits = [C[i + ahead] / C[i] - 1 for i in range(250, len(C) - ahead) if sign(i)]
    return len(hits), sum(h > 0 for h in hits) / len(hits), mean(hits)

if __name__ == "__main__":
    n, base, m = test(lambda i: True, A.days)
    print(f"{R[250]['date']} to {R[-1]['date']}. Any day: Bitcoin was higher {A.days} days later {base:.0%} of the time.\n")
    print(f"{'sign':<18}{'seen':>6}{'higher later':>14}{'against any day':>17}{'average move':>14}")
    for name, s in sorted(SIGNS.items(), key=lambda q: -test(q[1], A.days)[1]):
        k, p, a = test(s, A.days)
        print(f"{name:<18}{k:>6}{p:>14.0%}{(p - base) * 100:>+13.0f} pts{a:>+14.1%}{'   seen too rarely' if k < 30 else ''}")
