from PySide6.QtGui import QFont

FONT_FAMILY = "Arial"
BUTTON_RADIUS = 35
BUTTON_SIZE = 70

THEMES = {
    "dark": {
        "background": "black",
        "text_primary": "white",
        "text_secondary": "black",
        "gray": "#a5a5a5",
        "gray_pressed": "#bfbfbf",
        "dark_gray": "#333333",
        "dark_gray_pressed": "#4d4d4d",
        "orange": "#ff9f0a",
        "orange_pressed": "#ffcc80",
        "white": "white"
    }
}


def get_font(size: int, bold: bool = False):
    font = QFont(FONT_FAMILY, size)
    font.setBold(bold)
    return font
