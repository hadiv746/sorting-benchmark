from pathlib import Path
from PySide6.QtWidgets import QVBoxLayout, QWidget, QLabel, QTabWidget
from ui.benchmark_tab import BenchmarkTab
from ui.playground_tab import PlaygroundTab


class MainView(QWidget):
    def __init__(self):
        super().__init__()

        style_path = Path(__file__).resolve().parent / "styles.qss"
        if style_path.exists():
            self.setStyleSheet(style_path.read_text(encoding="utf-8"))

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 15)
        self.main_layout.setSpacing(15)
        title = QLabel("Sorting Project")
        title.setObjectName("app_title")
        self.main_layout.addWidget(title)

        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.tabBar().setExpanding(True)
        benchmark_page = BenchmarkTab()
        playground_page = PlaygroundTab()

        self.tabs.addTab(benchmark_page, "مقایسه الگوریتم‌ها")
        self.tabs.addTab(playground_page, "امتیاز هر الگوریتم")

        self.main_layout.addWidget(self.tabs)
