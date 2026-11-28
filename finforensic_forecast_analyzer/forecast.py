"""Simple, explainable linear trend forecasting."""

from __future__ import annotations

from collections import defaultdict

def analyze(rows, threshold=3):
    totals = defaultdict(float)
    for row in rows:
        period = str(row.get("date", row.get("period", "")))[:7]
        totals[period] += float(row.get("amount", 0))
    points = sorted(totals.items())
    if len(points) < 2:
        return {"summary": "need two periods", "forecast": []}
    n = len(points)
    xs = list(range(n))
    ys = [v for _, v in points]
    mx, my = sum(xs) / n, sum(ys) / n
    denom = sum((x - mx) ** 2 for x in xs) or 1e-9
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / denom
    intercept = my - slope * mx
    forecast = [{"step": k, "value": round(intercept + slope * (n + k - 1), 2)}
                for k in range(1, min(threshold, 12) + 1)]
    return {"summary": f"{len(forecast)} forecast periods", "slope": round(slope, 2),
            "forecast": forecast}
