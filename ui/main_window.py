from PySide6.QtWidgets import QVBoxLayout, QWidget, QLabel, QTabWidget
from ui.benchmark_tab import BenchmarkTab
from ui.playground_tab import PlaygroundTab


class MainView(QWidget):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout(self)
        title = QLabel("Sorting Project")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 8px;")
        self.main_layout.addWidget(title)

        self.tabs = QTabWidget()
        benchmark_page = BenchmarkTab()
        playground_page = PlaygroundTab()

        self.tabs.addTab(benchmark_page, "بنچمارک و مقایسه")
        self.tabs.addTab(playground_page, "آزمایشگاه لیست دلخواه")

        self.main_layout.addWidget(self.tabs)
