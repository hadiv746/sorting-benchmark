import time
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView
from PySide6.QtCore import Qt
from algorithms import ALGORITHMS
from core import generate_random_list

class PlaygroundTab(QWidget):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 15)
        self.main_layout.setSpacing(15)

        self.input_layout = QHBoxLayout()
        self.input_layout.setSpacing(15)
        input_title = QLabel("لیست اعداد: ")
        input_title.setStyleSheet("font-size: 14px; font-weight: bold; margin: 4px;")
        self.input_layout.addWidget(input_title)

        self.numbers_input = QLineEdit()
        self.numbers_input.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.input_layout.addWidget(self.numbers_input)

        self.random_button = QPushButton("تولید تصادفی")
        self.input_layout.addWidget(self.random_button)
        self.main_layout.addLayout(self.input_layout)

        self.controls_layout = QHBoxLayout()
        self.controls_layout.setSpacing(15)
        algo_title = QLabel("انتخاب الگوریتم: ")
        algo_title.setStyleSheet("font-size: 14px; font-weight: bold; margin: 4px;")
        self.controls_layout.addWidget(algo_title)

        self.algo_combo = QComboBox()
        self.algo_combo.addItem("همه الگوریتم‌ها")
        self.algo_combo.addItems(list(ALGORITHMS.keys()))
        self.controls_layout.addWidget(self.algo_combo)

        self.sort_button = QPushButton("مرتب‌سازی")
        self.controls_layout.addWidget(self.sort_button)
        self.controls_layout.addStretch()
        self.main_layout.addLayout(self.controls_layout)

        self.output_layout = QHBoxLayout()
        self.output_layout.setSpacing(15)
        output_title = QLabel("خروجی مرتب‌شده: ")
        output_title.setStyleSheet("font-size: 14px; font-weight: bold; margin: 4px;")
        self.output_layout.addWidget(output_title)

        self.sorted_output = QLineEdit()
        self.sorted_output.setReadOnly(True)
        self.sorted_output.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.output_layout.addWidget(self.sorted_output)
        self.main_layout.addLayout(self.output_layout)

        headers = ["الگوریتم", "زمان (ms)", "جابجایی‌ها", "مقایسه‌ها"]

        self.table = QTableWidget()
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.main_layout.addWidget(self.table)

        self.random_button.clicked.connect(self.fill_random_list)
        self.sort_button.clicked.connect(self.run_sort)

    def fill_random_list(self):
        random_list = generate_random_list(20, 0, 100)
        text = ", ".join(str(num) for num in random_list)
        self.numbers_input.setText(text)

    def run_sort(self):
        raw_text = self.numbers_input.text().replace(",", " ").replace("،", " ")
        parts = raw_text.split()

        if not parts:
            self.sorted_output.clear()
            self.table.setRowCount(0)
            return

        try:
            numbers = [int(part) for part in parts]
        except ValueError:
            self.sorted_output.setText("ورودی نامعتبر")
            self.table.setRowCount(0)
            return

        if any(num < 0 for num in numbers):
            self.sorted_output.setText("فقط اعداد صحیح نامنفی مجاز است")
            self.table.setRowCount(0)
            return

        selected_name = self.algo_combo.currentText()
        if selected_name == "همه الگوریتم‌ها":
            target_algorithms = ALGORITHMS
        else:
            target_algorithms = {selected_name: ALGORITHMS[selected_name]}

        self.table.setRowCount(len(target_algorithms))
        sorted_result = []

        for row_index, (name, sort_func) in enumerate(target_algorithms.items()):
            start = time.perf_counter()
            output = sort_func(numbers)
            end = time.perf_counter()

            elapsed_ms = round((end - start) * 1000, 4)
            sorted_result = output["sorted_data"]

            row_values = [
                name,
                elapsed_ms,
                output["changed_numbers"],
                output["comparison_numbers"]
            ]

            for col_index, value in enumerate(row_values):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row_index, col_index, item)

        self.sorted_output.setText(", ".join(str(num) for num in sorted_result))
