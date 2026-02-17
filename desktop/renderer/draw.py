# desktop/renderer/draw.py

from desktop.renderer.colors import efficiency_to_color
from desktop.renderer.layout import (
    DOT_RADIUS,
    DOT_GAP,
    GRID_COLUMNS,
    TODAY_OUTLINE_WIDTH
)


def draw_dot(draw, x, y, radius, fill, outline=None, outline_width=0):
    bbox = [
        int(x - radius),
        int(y - radius),
        int(x + radius),
        int(y + radius)
    ]
    draw.ellipse(bbox, fill=fill, outline=outline, width=outline_width)


def draw_month_grid(draw, days, today_day, start_x, start_y, scale=1):
    col = 0
    row = 0
    
    DOT_RADIUS * scale
    DOT_GAP * scale
    TODAY_OUTLINE_WIDTH * scale
    

    for day in range(1, 32):
        if day not in days:
            continue

        record = days[day]
        color = efficiency_to_color(record.efficiency_score)

        x = start_x + col * DOT_GAP
        y = start_y + row * DOT_GAP

        is_today = day == today_day

        draw_dot(
            draw,
            x,
            y,
            DOT_RADIUS,
            fill=color,
            outline=(220, 220, 225) if is_today else None,
            outline_width=TODAY_OUTLINE_WIDTH if is_today else 0
        )

        col += 1
        if col >= GRID_COLUMNS:
            col = 0
            row += 1
