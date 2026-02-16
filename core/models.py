# core/models.py

from dataclasses import dataclass, field
from datetime import datetime, UTC
from typing import Optional


@dataclass
class DayRecord:
    date: str
    focused_minutes: int = 0
    scrolling_minutes: int = 0
    efficiency_score: int = 0
    locked: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    locked_at: Optional[datetime] = None

    auto_locked: bool = False
    recovery_used: bool = False

    def lock(self):
        if self.locked:
            raise ValueError("Day is already locked.")
        self.locked = True
        self.locked_at = datetime.now(UTC)
