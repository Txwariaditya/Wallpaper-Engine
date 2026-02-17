# desktop/renderer/layout.py

import ctypes


def get_screen_resolution():
    user32 = ctypes.windll.user32
    user32.SetProcessDPIAware()
    width = user32.GetSystemMetrics(0)
    height = user32.GetSystemMetrics(1)
    return width, height


GRID_COLUMNS = 7

DOT_RADIUS = 30
DOT_GAP = 84

TODAY_SCALE = 1.0
TODAY_OUTLINE_WIDTH = 3

LEFT_MARGIN = 420
TOP_MARGIN = 220

TEXT_MARGIN_BOTTOM = 80
