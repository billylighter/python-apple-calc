from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QGridLayout, QPushButton, QLabel,
    QHBoxLayout, QApplication
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor, QIcon
from theme import THEMES, get_font, BUTTON_RADIUS, BUTTON_SIZE
import os


class CalculatorView(QWidget):
    def __init__(self):
        super().__init__()
        self.current_theme = "dark"
        self.setWindowTitle("iPhone Calculator Clone")
        self.setWindowIcon(QIcon("assets/icons/icon.png"))
        self.setFixedSize(360, 580)
        self.apply_theme()

        self.init_ui()

    def apply_theme(self):

        theme = THEMES[self.current_theme]
        self.setStyleSheet(f"background-color: {theme['background']};")


    def init_ui(self):
        theme = THEMES[self.current_theme]

        layout = QVBoxLayout()
        layout.setSpacing(0)
        layout.setContentsMargins(10, 10, 10, 10)

        top_bar = QHBoxLayout()
        top_bar.setSpacing(10)

        btn_history = QPushButton("☰")
        btn_history.setFixedSize(40, 40)
        btn_history.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                color: {theme['orange']};
            }}

            QPushButton:pressed {{
                color: rgba(128, 128, 128, .7);
            }}
        """)
        btn_history.setCursor(Qt.CursorShape.PointingHandCursor)

        top_bar.addWidget(btn_history, alignment=Qt.AlignmentFlag.AlignLeft)

        layout.addLayout(top_bar)

        self.display = QLabel("0")
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.display.setStyleSheet(f"color: {THEMES[self.current_theme]['text_primary']};")
        self.display.setFont(get_font(48))
        self.display.setFixedHeight(120)
        layout.addWidget(self.display)

        grid = QGridLayout()
        grid.setSpacing(10)

        buttons = [
            ["AC", "±", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["img", "0", ".", "="],
        ]

        for row, row_values in enumerate(buttons):
            col_index = 0
            for text in row_values:
                theme = THEMES[self.current_theme]

                if text == "img":
                    icon_button = QPushButton()
                    icon_button.setFixedSize(BUTTON_SIZE, BUTTON_SIZE)
                    icon_button.setIcon(QIcon(os.path.join("assets", "icons", "switcher_2.png")))
                    icon_button.setIconSize(icon_button.size() * 0.5)
                    icon_button.setStyleSheet(self.button_style(theme["dark_gray"], theme["text_secondary"]))
                    icon_button.setCursor(Qt.CursorShape.PointingHandCursor)

                    grid.addWidget(icon_button, row, col_index, 1, 1)
                    col_index += 1
                    continue

                if text in ["AC", "±", "%"]:
                    bg_color = theme["gray"]
                    bg_color_pressed = theme["gray_pressed"];
                    button = self.create_button(text, bg_color, bg_color_pressed)
                elif text in ["÷", "×", "−", "+", "="]:
                    bg_color = theme["orange"]
                    bg_color_pressed = theme["orange_pressed"];
                    button = self.create_button(text, bg_color, bg_color_pressed)
                else:
                    bg_color = theme["dark_gray"]
                    bg_color_pressed = theme["dark_gray_pressed"];
                    button = self.create_button(text, bg_color, bg_color_pressed)

                grid.addWidget(button, row, col_index, 1, 1)
                col_index += 1

        layout.addLayout(grid)
        self.setLayout(layout)

    def create_button(self, text, bg_color, bg_color_pressed):
        theme = THEMES[self.current_theme]
        color = theme["text_primary"]

        button = QPushButton(text)
        button.setFixedSize(BUTTON_SIZE, BUTTON_SIZE)
        button.setFont(get_font(24))
        button.setStyleSheet(self.button_style(bg_color, bg_color_pressed, color))
        button.setCursor(Qt.CursorShape.PointingHandCursor)

        return button

    def button_style(self, bg_color, bg_color_pressed, text_color="white"):
        return f"""
            QPushButton {{
                background-color: {bg_color};
                border: none;
                border-radius: {BUTTON_RADIUS}px;
                color: {text_color};
                cursor: pointer;
            }}
             QPushButton:pressed {{
                background-color: {bg_color_pressed}; 
            }}
        """

    def toggle_theme(self):

        self.current_theme = "light" if self.current_theme == "dark" else "dark"
        self.apply_theme()
        self.update_colors()

    def update_colors(self):

        theme = THEMES[self.current_theme]

        self.setStyleSheet(f"background-color: {theme['background']};")
        self.display.setStyleSheet(f"color: {theme['text_primary']};")

        for button in self.findChildren(QPushButton):
            text = button.text()
            if text in ["AC", "±", "%"]:
                color = theme["gray"]
            elif text in ["÷", "×", "−", "+", "="]:
                color = theme["orange"]
            else:
                color = theme["dark_gray"]

            text_color = theme["text_primary"]
            button.setStyleSheet(self.button_style(color, text_color))