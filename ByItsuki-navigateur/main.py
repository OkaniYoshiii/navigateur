import os
import sys
import json
from pathlib import Path

from PySide6.QtWidgets import QApplication

from interface.page.principal.principal import Principal

project_root = Path(__file__).resolve().parent.parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = Principal()
    main_window.show()
    sys.exit(app.exec())
