# core/engine.py

from datetime import date as date_cls, timedelta
from datetime import datetime
from core.models import DayRecord
from core.scoring import compute_daily_efficiency
from core.aggregation import compute_streak
from core.aggregation import (
    compute_monthly_efficiency,
    compute_last_n_days_efficiency,
    compute_trend
)


class DisciplineEngine:

    def __init__(self):
        self.days = {}  # date -> DayRecord
        self.months = {}  # YYYY-MM -> Dict[date, DayRecord]

    def _month_key(self, date: str) -> str:
        return date[:7]  # YYYY-MM

    def log_day(
        self,
        date: str,
        focused_minutes: int,
        scrolling_minutes: int,
        priorities_completed: int = 0
    ):
        month = self._month_key(date)

        if month not in self.months:
            self.months[month] = {}

        if date in self.months[month] and self.months[month][date].locked:
            raise ValueError("Day already locked.")

        record = self.months[month].get(date, DayRecord(date=date))

        efficiency = compute_daily_efficiency(
            focused_minutes,
            scrolling_minutes,
            priorities_completed
        )

        record.focused_minutes = focused_minutes
        record.scrolling_minutes = scrolling_minutes
        record.efficiency_score = efficiency
        record.lock()

        self.months[month][date] = record

    def auto_lock_day(self, date: str):
        month = self._month_key(date)

        if month not in self.months:
            self.months[month] = {}

        if date in self.months[month]:
            return

        record = DayRecord(date=date)
        record.efficiency_score = 0
        record.auto_locked = True
        record.lock()

        self.months[month][date] = record


    def get_month_summary(self, month: str):
        """
        Returns data required by wallpaper
        """
        current_days = self.months.get(month, {})
        current_avg = compute_monthly_efficiency(current_days)
        last_7_avg = compute_last_n_days_efficiency(current_days)

        # Previous month
        year, m = map(int, month.split("-"))
        prev_month = f"{year}-{m-1:02d}" if m > 1 else f"{year-1}-12"
        prev_days = self.months.get(prev_month, {})
        prev_avg = compute_monthly_efficiency(prev_days)

        trend = compute_trend(current_avg, prev_avg)

        return {
            "month": month,
            "monthly_efficiency": current_avg,
            "last_7_days_efficiency": last_7_avg,
            "trend_vs_last_month": trend,
            "days": current_days
        }
        
        
    def _is_next_day(self, missed_date: str, current_date: str) -> bool:
        d1 = date_cls.fromisoformat(missed_date)
        d2 = date_cls.fromisoformat(current_date)
        return d2 == d1 + timedelta(days=1)


    def recover_day(
    self,
    missed_date: str,
    current_date: str,
    focused_minutes: int,
    scrolling_minutes: int,
    priorities_completed: int = 0):
        
        month = self._month_key(missed_date)

        if month not in self.months:
            raise ValueError("No such day to recover.")

        record = self.months[month].get(missed_date)

        if not record:
            raise ValueError("No such day to recover.")

        if not record.auto_locked:
            raise ValueError("Day was not auto-locked. Recovery not allowed.")

        if record.recovery_used:
            raise ValueError("Recovery already used.")

        if not self._is_next_day(missed_date, current_date):
            raise ValueError("Recovery window expired.")

        # Recompute efficiency
        efficiency = compute_daily_efficiency(
            focused_minutes,
            scrolling_minutes,
            priorities_completed
        )

        record.focused_minutes = focused_minutes
        record.scrolling_minutes = scrolling_minutes
        record.efficiency_score = efficiency
        record.recovery_used = True
        record.auto_locked = False

    def get_streak(self, threshold=50):
        return compute_streak(self.months, threshold)
