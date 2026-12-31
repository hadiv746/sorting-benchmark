from PySide6.QtWidgets import QWidget, QHBoxLayout, QComboBox, QLabel, QVBoxLayout, QSpinBox, QPushButton
from PySide6.QtWidgets import QHeaderView, QTableWidgetItem, QTableWidget, QAbstractItemView
from PySide6.QtCore import Qt
from core import benchmark_by_size
from PySide6.QtCharts import QChart, QChartView, QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
from PySide6.QtGui import QPainter, QFont

class BenchmarkTab(QWidget):
    def __init__(self):
        super().__init__()
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 15)
        self.main_layout.setSpacing(15)
        self.controls_layout = QHBoxLayout()
        self.controls_layout.setSpacing(15)

        # گرفتن ورودی
        combo_title = QLabel("اندازه داده‌ها: ")
        combo_title.setStyleSheet("font-size: 14px; font-weight: bold; margin: 4px;")
        self.controls_layout.addWidget(combo_title)

        self.size_combo = QComboBox()
        self.size_combo.addItems(["20", "100"])
        self.controls_layout.addWidget(self.size_combo)

        spin_title = QLabel("تعداد دسته‌ها: ")
        spin_title.setStyleSheet("font-size: 14px; font-weight: bold; margin: 4px;")
        self.controls_layout.addWidget(spin_title)

        self.batch_spin = QSpinBox()
        self.batch_spin.setRange(1, 100)
        self.batch_spin.setValue(10)
        self.controls_layout.addWidget(self.batch_spin)

        self.run_button = QPushButton("اجرای تست")
        self.controls_layout.addWidget(self.run_button)
        self.controls_layout.addStretch()

        self.main_layout.addLayout(self.controls_layout)

        #ساختن جدول و گزارش نهایی
        headers = [
            "الگوریتم", "زمان (ms)", "حافظه (بایت)", "جابجایی‌ها", "مقایسه‌ها",
            "حافظه تئوری", "بدترین", "میانگین", "بهترین", "پایدار"
        ]

        self.table = QTableWidget()
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(0, 185)
        self.table.horizontalHeader().setSectionResizeMode(9, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(9, 60)
        self.table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.main_layout.addWidget(self.table, 5)

        self.run_button.clicked.connect(self.run_benchmark)

        self.charts_layout = QHBoxLayout()
        self.charts_layout.setSpacing(15)

        self.time_chart_view = QChartView()
        self.time_chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)

        self.memory_chart_view = QChartView()
        self.memory_chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)

        self.charts_layout.addWidget(self.time_chart_view)
        self.charts_layout.addWidget(self.memory_chart_view)

        self.main_layout.addLayout(self.charts_layout, 4)

    def run_benchmark(self):
        size = int(self.size_combo.currentText())
        batch_count = self.batch_spin.value()

        results = benchmark_by_size(size, batch_count)
        self.table.setRowCount(len(results))

        algo_font = QFont()
        algo_font.setPixelSize(16)
        algo_font.setBold(True)

        for row_index, (name, data) in enumerate(results.items()):
            theory = data["theory"]
            row_values = [
                name,
                data["avg_time_ms"], data["avg_memory_bytes"], data["avg_changes"], data["avg_comparison"],
                theory["memory"], theory["worst_time"], 
                theory["average_time"], theory["best_time"],
                "بله" if theory["stable"] else "خیر"
            ]

            for col_index, value in enumerate(row_values):
                item = QTableWidgetItem(str(value))

                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if col_index == 0:
                    item.setFont(algo_font)

                self.table.setItem(row_index, col_index, item)

        algorithm_names = [name.replace(" Sort", "") for name in results.keys()]
        time_data = [value["avg_time_ms"] for value in results.values()]
        memory_data = [value["avg_memory_bytes"] for value in results.values()]

        time_chart = self.create_bar_chart(
            title="میانگین زمان اجرا",
            algorithm_names=algorithm_names,
            values=time_data
        )
        self.time_chart_view.setChart(time_chart)

        memory_chart = self.create_bar_chart(
            title= "میانگین حافظه مصرفی",
            algorithm_names= algorithm_names,
            values=memory_data
        )
        self.memory_chart_view.setChart(memory_chart)

    def create_bar_chart(self, title, algorithm_names, values):
        bar_set = QBarSet("")
        bar_set.append(values)

        series = QBarSeries()
        series.append(bar_set)

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle(title)
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.legend().setVisible(False)

        #اتصال داده ها به چارت
        ofoghi = QBarCategoryAxis()
        ofoghi.append(algorithm_names)
        chart.addAxis(ofoghi, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(ofoghi)

        amodi = QValueAxis()
        max_value = max(values) if values else 1
        amodi.setRange(0, max_value * 1.15 if max_value > 0 else 1)
        chart.addAxis(amodi, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(amodi)

        return chart