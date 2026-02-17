# core/cli.py

import sys
from datetime import date
from core.storage import load_engine, save_engine
from desktop.generate_wallpaper import main as generate_wallpaper


def print_usage():
    print("Usage:")
    print("  python -m core.cli <focused_minutes> <scrolling_minutes> [YYYY-MM-DD]")
    print("")
    print("Example:")
    print("  python -m core.cli 90 45")
    print("  python -m core.cli 120 30 2026-02-20")


def main():
    if len(sys.argv) < 3:
        print_usage()
        return

    try:
        focused_minutes = int(sys.argv[1])
        scrolling_minutes = int(sys.argv[2])
    except ValueError:
        print("Error: Focused and scrolling minutes must be integers.")
        return

    if len(sys.argv) >= 4:
        log_date = sys.argv[3]
    else:
        log_date = date.today().isoformat()

    engine = load_engine()

    try:
        engine.log_day(log_date, focused_minutes, scrolling_minutes)
    except ValueError:
        print(f"{log_date} is already locked. No changes made.")
        return

    save_engine(engine)

    # Fetch updated summary for feedback
    month_key = log_date[:7]
    summary = engine.get_month_summary(month_key)
    day_score = engine.months[month_key][log_date].efficiency_score

    print("--------------------------------------------------")
    print(f"Logged: {log_date}")
    print(f"Focused: {focused_minutes} min")
    print(f"Scrolling: {scrolling_minutes} min")
    print(f"Efficiency Score: {day_score}%")
    print(f"Monthly Average: {summary['monthly_efficiency']}%")
    print("--------------------------------------------------")

    generate_wallpaper()
    print("Wallpaper updated.")


if __name__ == "__main__":
    main()
