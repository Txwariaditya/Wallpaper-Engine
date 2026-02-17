# desktop/renderer/wallpaper.py



import ctypes
from pathlib import Path


def set_wallpaper(image_path: str):
    absolute_path = str(Path(image_path).resolve())
    ctypes.windll.user32.SystemParametersInfoW(
        20, 0, absolute_path, 3
    )
