# desktop/renderer/colors.py

BACKGROUND = (14, 14, 17)

RED = (140, 60, 60)
DARK_GRAY = (90, 90, 95)
MID_GRAY = (150, 150, 155)
LIGHT_GRAY = (210, 210, 215)

TEXT_PRIMARY = (180, 180, 185)
TEXT_SECONDARY = (130, 130, 135)


def efficiency_to_color(score: int):
    if score <= 20:
        return RED
    if score <= 50:
        return DARK_GRAY
    if score <= 75:
        return MID_GRAY
    return LIGHT_GRAY
