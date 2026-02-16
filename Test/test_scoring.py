# tests/test_scoring.py

from core.scoring import compute_daily_efficiency


def test_zero_effort_is_zero():
    assert compute_daily_efficiency(0, 0) == 0


def test_minimum_effort_floor_applies():
    # 1h work (50) - heavy scrolling (50) → floor 5
    assert compute_daily_efficiency(60, 180) == 5


def test_good_day_scores_high():
    assert compute_daily_efficiency(120, 20) == 100


def test_partial_day_penalized_correctly():
    # 30 min work (~25) - mild scroll (10) → ~15
    assert compute_daily_efficiency(30, 40) == 15


def test_scrolling_never_gives_bonus():
    # No scrolling should not inflate score
    assert compute_daily_efficiency(60, 0) == 50
