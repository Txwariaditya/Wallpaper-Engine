# core/simulate.py

from core.engine import DisciplineEngine

engine = DisciplineEngine()

data = [
    ("2026-01-28", 120, 20),
    ("2026-01-29", 90, 60),
    ("2026-01-30", 60, 40),
    ("2026-01-31", 0, 0),
    ("2026-02-01", 60, 180),
    ("2026-02-02", 120, 20),
    ("2026-02-03", 30, 40),
    ("2026-02-04", 0, 0),
    ("2026-02-05", 90, 60),
]

for d, f, s in data:
    engine.log_day(d, f, s)

summary = engine.get_month_summary("2026-02")

print("Month:", summary["month"])
print("Monthly Efficiency:", summary["monthly_efficiency"])
print("Last 7 Days Efficiency:", summary["last_7_days_efficiency"])
print("Trend vs Last Month:", summary["trend_vs_last_month"])
