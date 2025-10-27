import sys
from PySide6.QtWidgets import QApplication
from view import CalculatorView

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalculatorView()
    window.show()
    sys.exit(app.exec())