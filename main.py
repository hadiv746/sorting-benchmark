import importlib
import sys
import traceback
from pathlib import Path

from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPlainTextEdit,
    QVBoxLayout,
    QWidget,
)

UI_DIR = Path(__file__).resolve().parent / "ui"


class HotReloadWindow(QMainWindow):
    def __init__(self, enable_hot_reload=True):
        super().__init__()

        self.setWindowTitle("HS Sort")
        self.resize(1050, 700)

        self.container = QWidget()
        self.container_layout = QVBoxLayout(self.container)
        self.container_layout.setContentsMargins(0, 0, 0, 0)
        self.setCentralWidget(self.container)

        self.current_view = None
        self._last_snapshot = self._take_snapshot()

        self.reload_ui()

        self.watch_timer = None
        if enable_hot_reload:
            self.watch_timer = QTimer(self)
            self.watch_timer.setInterval(300)
            self.watch_timer.timeout.connect(self._check_for_changes)
            self.watch_timer.start()

    def _take_snapshot(self):
        snapshot = {}
        if not UI_DIR.exists():
            return snapshot

        for pattern in ("*.py", "*.qss"):
            for file_path in UI_DIR.rglob(pattern):
                try:
                    stat = file_path.stat()
                except OSError:
                    continue
                snapshot[str(file_path)] = (stat.st_mtime_ns, stat.st_size)

        return snapshot

    def _check_for_changes(self):
        current_snapshot = self._take_snapshot()
        if current_snapshot != self._last_snapshot:
            self._last_snapshot = current_snapshot
            self.reload_ui()

    def _replace_view(self, new_widget):
        if self.current_view is not None:
            old_view = self.current_view
            self.container_layout.removeWidget(old_view)
            old_view.setParent(None)
            old_view.deleteLater()

        self.current_view = new_widget
        self.container_layout.addWidget(new_widget)

    def _build_error_widget(self, error_text):
        details = QPlainTextEdit()
        details.setReadOnly(True)
        details.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        details.setFont(QFont("Consolas", 10))
        details.setPlainText(error_text)
        details.setStyleSheet(
            "background-color: #fef2f2; color: #7f1d1d; border: 1px solid #fecaca;"
        )
        return details

    def reload_ui(self):
        try:
            for module_name in list(sys.modules.keys()):
                if module_name == "ui" or module_name.startswith("ui."):
                    del sys.modules[module_name]

            importlib.invalidate_caches()
            main_window_module = importlib.import_module("ui.main_window")
            new_view = main_window_module.MainView()
            self._replace_view(new_view)
        except Exception:
            self._replace_view(self._build_error_widget(traceback.format_exc()))


def main():
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    app_font = QFont()
    app_font.setFamilies(["Montserrat", "Roboto", "Bahnschrift", "Iranian Sans", "B Yekan", "Segoe UI", "Tahoma"])
    app_font.setPointSize(10)
    app.setFont(app_font)

    enable_hot_reload = "--no-reload" not in sys.argv
    window = HotReloadWindow(enable_hot_reload=enable_hot_reload)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
