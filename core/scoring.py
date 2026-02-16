# core/scoring.py

def compute_productivity_score(
    focused_minutes: int,
    priorities_completed: int = 0
) -> int:
    """
    Returns productivity score P (0–100)
    """
    if priorities_completed >= 1:
        return 100

    if focused_minutes >= 120:
        return 100

    return int((focused_minutes / 120) * 100)


def compute_scrolling_penalty(scrolling_minutes: int) -> int:
    """
    Returns scrolling penalty S
    """
    if scrolling_minutes <= 30:
        return 0
    if scrolling_minutes <= 45:
        return 10
    if scrolling_minutes <= 75:
        return 25
    return 50


def compute_daily_efficiency(
    focused_minutes: int,
    scrolling_minutes: int,
    priorities_completed: int = 0
) -> int:
    """
    Final efficiency calculation (0–100)
    """
    P = compute_productivity_score(
        focused_minutes,
        priorities_completed
    )
    S = compute_scrolling_penalty(scrolling_minutes)

    if P == 0:
        return 0

    raw = P - S
    return max(5, min(100, raw))
