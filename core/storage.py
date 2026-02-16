# core/storage.py

import json
from datetime import datetime
from core.models import DayRecord


def serialize_day(record: DayRecord) -> dict:
    return {
        "date": record.date,
        "focused_minutes": record.focused_minutes,
        "scrolling_minutes": record.scrolling_minutes,
        "efficiency_score": record.efficiency_score,
        "locked": record.locked,
        "created_at": record.created_at.isoformat(),
        "locked_at": record.locked_at.isoformat() if record.locked_at else None,
    }


def deserialize_day(data: dict) -> DayRecord:
    record = DayRecord(
        date=data["date"],
        focused_minutes=data["focused_minutes"],
        scrolling_minutes=data["scrolling_minutes"],
        efficiency_score=data["efficiency_score"],
        locked=data["locked"],
        created_at=datetime.fromisoformat(data["created_at"]),
        locked_at=datetime.fromisoformat(data["locked_at"])
        if data["locked_at"] else None,
    )
    return record
