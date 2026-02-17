# desktop/generate_wallpaper.py

from PIL import Image, ImageDraw, ImageFont
from datetime import date
from desktop.renderer.layout import get_screen_resolution
from desktop.renderer.colors import (
    BACKGROUND,
    TEXT_PRIMARY,
    TEXT_SECONDARY
)
from desktop.renderer.layout import (
    LEFT_MARGIN,
    TOP_MARGIN,
    TEXT_MARGIN_BOTTOM
)
from desktop.renderer.draw import draw_month_grid
from core.storage import load_engine


def main():
    engine = load_engine()

    summary = engine.get_month_summary(date.today().strftime("%Y-%m"))

    WIDTH, HEIGHT = get_screen_resolution()
    SCALE = 2

    img_large = Image.new("RGB", (WIDTH * SCALE, HEIGHT * SCALE), BACKGROUND)
    draw = ImageDraw.Draw(img_large)

    draw_month_grid(
        draw,
        days={int(k[-2:]): v for k, v in summary["days"].items()},
        today_day=date.today().day,
        start_x=LEFT_MARGIN * SCALE,
        start_y=TOP_MARGIN * SCALE,
        scale=SCALE
    )
    
    font_size = 36 * SCALE

    font = ImageFont.truetype("arial.ttf", font_size)


    # Draw text (scaled)
    draw.text(
    (LEFT_MARGIN * SCALE, (HEIGHT - TEXT_MARGIN_BOTTOM) * SCALE),
    f"Last 7 days: {summary['last_7_days_efficiency']}%",
    fill=TEXT_PRIMARY,
    font=font
)

    font_size = 36 * SCALE
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", font_size)

    draw.text(
    (LEFT_MARGIN * SCALE, (HEIGHT - TEXT_MARGIN_BOTTOM) * SCALE),
    f"Last 7 days: {summary['last_7_days_efficiency']}%",
    fill=TEXT_PRIMARY,
    font=font
)

    draw.text(
    ((WIDTH - 500) * SCALE, (HEIGHT - TEXT_MARGIN_BOTTOM) * SCALE),
    f"This month: {summary['monthly_efficiency']}% "
    f"{'↑' if summary['trend_vs_last_month'] >= 0 else '↓'} "
    f"{abs(summary['trend_vs_last_month'])}%",
    fill=TEXT_SECONDARY,
    font=font
)


    # Downscale for smooth finish
    img_final = img_large.resize((WIDTH, HEIGHT), Image.LANCZOS)
    img_final.save("wallpaper.png")

    print("Wallpaper generated: wallpaper.png")

    from desktop.renderer.wallpaper import set_wallpaper
    set_wallpaper("wallpaper.png")
    print("Wallpaper set successfully.")


if __name__ == "__main__":
    main()
