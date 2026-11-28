from finforensic_forecast_analyzer.forecast import analyze

def test_increasing_trend():
    rows = [{"date": f"2026-0{i}-01", "amount": i * 10} for i in range(1, 4)]
    result = analyze(rows, threshold=2)
    assert result["slope"] > 0
    assert result["forecast"][0]["value"] > 30

def test_short_input():
    assert analyze([{"date": "2026-01-01", "amount": 1}])["forecast"] == []
