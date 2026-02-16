# tests/test_recovery.py

import pytest
from core.engine import DisciplineEngine


def test_recovery_allowed_next_day():
    engine = DisciplineEngine()

    engine.auto_lock_day("2026-02-01")

    engine.recover_day(
        missed_date="2026-02-01",
        current_date="2026-02-02",
        focused_minutes=120,
        scrolling_minutes=20
    )

    record = engine.months["2026-02"]["2026-02-01"]
    assert record.efficiency_score == 100
    assert record.recovery_used is True


def test_recovery_not_allowed_twice():
    engine = DisciplineEngine()

    engine.auto_lock_day("2026-02-01")

    engine.recover_day(
        "2026-02-01", "2026-02-02", 60, 40
    )

    with pytest.raises(ValueError):
        engine.recover_day(
            "2026-02-01", "2026-02-02", 120, 20
        )


def test_recovery_window_expires():
    engine = DisciplineEngine()

    engine.auto_lock_day("2026-02-01")

    with pytest.raises(ValueError):
        engine.recover_day(
            "2026-02-01", "2026-02-03", 120, 20
        )
