# tests/test_aggregation.py

from core.engine import DisciplineEngine


def setup_engine_with_data():
    engine = DisciplineEngine()
    data = [
        ("2026-01-30", 120, 20),
        ("2026-01-31", 60, 60),
        ("2026-02-01", 60, 180),
        ("2026-02-02", 120, 20),
        ("2026-02-03", 30, 40),
    ]

    for d, f, s in data:
        engine.log_day(d, f, s)

    return engine


def test_monthly_efficiency_computed():
    engine = setup_engine_with_data()
    summary = engine.get_month_summary("2026-02")

    assert summary["monthly_efficiency"] > 0


def test_last_7_days_efficiency_exists():
    engine = setup_engine_with_data()
    summary = engine.get_month_summary("2026-02")

    assert summary["last_7_days_efficiency"] >= 0


def test_trend_calculation():
    engine = setup_engine_with_data()
    summary = engine.get_month_summary("2026-02")

    # Previous month exists → trend should be int
    assert isinstance(summary["trend_vs_last_month"], int)
