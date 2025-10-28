import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication

from interface.page.principal.principal import Principal

app = QApplication(sys.argv)
main_window = Principal()
main_window.show()
sys.exit(app.exec())
