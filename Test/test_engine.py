# tests/test_engine.py

import pytest
from core.engine import DisciplineEngine


def test_day_locks_after_logging():
    engine = DisciplineEngine()
    engine.log_day("2026-02-01", 60, 40)

    record = engine.months["2026-02"]["2026-02-01"]
    assert record.locked is True


def test_locked_day_cannot_be_modified():
    engine = DisciplineEngine()
    engine.log_day("2026-02-01", 120, 20)

    with pytest.raises(ValueError):
        engine.log_day("2026-02-01", 60, 180)


def test_auto_lock_creates_zero_day():
    engine = DisciplineEngine()
    engine.auto_lock_day("2026-02-02")

    record = engine.months["2026-02"]["2026-02-02"]
    assert record.efficiency_score == 0
    assert record.locked is True
