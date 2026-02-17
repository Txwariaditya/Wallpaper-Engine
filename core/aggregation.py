# core/aggregation.py

from datetime import datetime, timedelta
from typing import Dict, List
from core.models import DayRecord


def _sorted_days(days: Dict[str, DayRecord]) -> List[DayRecord]:
    """
    Returns DayRecords sorted by date ascending
    """
    return sorted(days.values(), key=lambda d: d.date)


def compute_monthly_efficiency(days: Dict[str, DayRecord]) -> int:
    """
    Average efficiency of all locked days in a month
    """
    locked_days = [d for d in days.values() if d.locked]

    if not locked_days:
        return 0

    total = sum(d.efficiency_score for d in locked_days)
    return int(total / len(locked_days))


def compute_last_n_days_efficiency(
    days: Dict[str, DayRecord],
    n: int = 7
) -> int:
    """
    Average efficiency of last N locked days
    """
    locked_sorted = [
        d for d in _sorted_days(days) if d.locked
    ]

    if not locked_sorted:
        return 0

    recent = locked_sorted[-n:]
    total = sum(d.efficiency_score for d in recent)
    return int(total / len(recent))


def compute_trend(
    current_month_avg: int,
    previous_month_avg: int
) -> int:
    """
    Positive = improvement, Negative = decline
    """
    return current_month_avg - previous_month_avg
from datetime import datetime, timedelta


def compute_streak(months, threshold=50):
    all_days = []

    for month in sorted(months.keys()):
        for date_str in sorted(months[month].keys()):
            all_days.append(
                (date_str, months[month][date_str].efficiency_score)
            )

    if not all_days:
        return 0

    all_days.sort(reverse=True)

    streak = 0
    today = datetime.today().date()

    for date_str, score in all_days:
        day_date = datetime.fromisoformat(date_str).date()

        if day_date > today:
            continue

        if score >= threshold:
            streak += 1
        else:
            break

    return streak
