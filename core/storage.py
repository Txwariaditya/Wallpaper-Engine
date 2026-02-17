# core/storage.py

import json
from pathlib import Path
from datetime import datetime, UTC
from core.engine import DisciplineEngine
from core.models import DayRecord


DATA_DIR = Path("data")
DATA_FILE = DATA_DIR / "discipline_data.json"


def _serialize_day(record: DayRecord):
    return {
        "date": record.date,
        "focused_minutes": record.focused_minutes,
        "scrolling_minutes": record.scrolling_minutes,
        "efficiency_score": record.efficiency_score,
        "locked": record.locked,
        "auto_locked": record.auto_locked,
        "recovery_used": record.recovery_used,
        "created_at": record.created_at.isoformat(),
        "locked_at": record.locked_at.isoformat() if record.locked_at else None,
    }


def _deserialize_day(data: dict):
    record = DayRecord(date=data["date"])
    record.focused_minutes = data["focused_minutes"]
    record.scrolling_minutes = data["scrolling_minutes"]
    record.efficiency_score = data["efficiency_score"]
    record.locked = data["locked"]
    record.auto_locked = data["auto_locked"]
    record.recovery_used = data["recovery_used"]
    record.created_at = datetime.fromisoformat(data["created_at"])
    record.locked_at = (
        datetime.fromisoformat(data["locked_at"])
        if data["locked_at"]
        else None
    )
    return record


def save_engine(engine: DisciplineEngine):
    DATA_DIR.mkdir(exist_ok=True)

    data = {}
    for month, days in engine.months.items():
        data[month] = {
            date: _serialize_day(record)
            for date, record in days.items()
        }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_engine() -> DisciplineEngine:
    engine = DisciplineEngine()

    if not DATA_FILE.exists():
        return engine

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    for month, days in data.items():
        engine.months[month] = {
            date: _deserialize_day(record_data)
            for date, record_data in days.items()
        }

    return engine

