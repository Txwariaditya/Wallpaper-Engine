# desktop/generate_wallpaper.py

from PIL import Image, ImageDraw
from datetime import date

from desktop.renderer.colors import (
    BACKGROUND,
    TEXT_PRIMARY,
    TEXT_SECONDARY
)
from desktop.renderer.layout import (
    WIDTH,
    HEIGHT,
    LEFT_MARGIN,
    TOP_MARGIN,
    TEXT_MARGIN_BOTTOM
)
from desktop.renderer.draw import draw_month_grid
from core.engine import DisciplineEngine


def main():
    engine = DisciplineEngine()

    # TEMP DATA (replace with storage later)
    engine.log_day("2026-02-01", 60, 180)
    engine.log_day("2026-02-02", 120, 20)
    engine.log_day("2026-02-03", 30, 40)
    engine.log_day("2026-02-04", 0, 0)
    engine.log_day("2026-02-05", 90, 60)

    summary = engine.get_month_summary("2026-02")

    img = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(img)

    draw_month_grid(
        draw,
        days={int(k[-2:]): v for k, v in summary["days"].items()},
        today_day=date.today().day,
        start_x=LEFT_MARGIN,
        start_y=TOP_MARGIN
    )

    draw.text(
        (LEFT_MARGIN, HEIGHT - TEXT_MARGIN_BOTTOM),
        f"Last 7 days: {summary['last_7_days_efficiency']}%",
        fill=TEXT_PRIMARY
    )

    draw.text(
        (WIDTH - 420, HEIGHT - TEXT_MARGIN_BOTTOM),
        f"This month: {summary['monthly_efficiency']}% "
        f"{'↑' if summary['trend_vs_last_month'] >= 0 else '↓'} "
        f"{abs(summary['trend_vs_last_month'])}%",
        fill=TEXT_SECONDARY
    )

    img.save("wallpaper.png")
    print("Wallpaper generated: wallpaper.png")


if __name__ == "__main__":
    main()
