from PySide6 import QtCore
from PySide6.QtCharts import QChart, QChartView, QDateTimeAxis, QLineSeries, QValueAxis
from PySide6.QtCore import QDateTime, QSize
from PySide6.QtGui import QIcon, QPainter, Qt
from PySide6.QtWidgets import QPushButton


class ZoomableChart(QChartView):
    def __init__(self, name: str, x_axis_seconds: int, y_axis: tuple[int, int], line_name: list[str] = None,
                 line_count: int = 1, y_axis_name: str = "Value"):
        super().__init__()
        self.chart = QChart()
        self.chart.setTitle(name)
        self.chart.legend().setVisible(True)
        self.setChart(self.chart)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.follow_mode = True

        # Create a sample line series
        self.series_list = []
        line_name = line_name if line_name else [""] * line_count
        for i in range(line_count):
            series = QLineSeries()
            series.setName(line_name[i])
            self.series_list.append(series)
            self.chart.addSeries(series)


        self.seconds = x_axis_seconds
        # Cap stored history independently of the visible X window (half an hour).
        self.max_history_secs = 30 * 60

        # Set up axes
        self.axis_x = QDateTimeAxis()
        self.axis_x.setFormat("HH:mm:ss")
        self.axis_x.setTitleText("Time (s)")
        # Show the live window immediately, before the first sample arrives.
        now = QDateTime.currentDateTime()
        self.axis_x.setRange(now.addSecs(-self.seconds), now)
        self.chart.addAxis(self.axis_x, Qt.AlignmentFlag.AlignBottom)

        self.axis_y = QValueAxis()
        self.axis_y.setRange(y_axis[0], y_axis[1])
        self.axis_y.setTitleText(y_axis_name)
        self.chart.addAxis(self.axis_y, Qt.AlignmentFlag.AlignLeft)

        for series in self.series_list:
            series.attachAxis(self.axis_x)
            series.attachAxis(self.axis_y)

        self.setRubberBand(QChartView.RubberBand.RectangleRubberBand)  # Enable selection-based zooming

        self.reset_btn = QPushButton(self)
        self.reset_btn.setIcon(QIcon("./App_data/reset.png"))
        self.reset_btn.setIconSize(QSize(30, 30))
        self.reset_btn.setFixedSize(30, 30)
        self.reset_btn.setFlat(True)
        self.reset_btn.setStyleSheet("border: none; background: transparent;")
        self.reset_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.reset_btn.setToolTip("Reset view")
        self.reset_btn.clicked.connect(self.reset_view)
        self._position_reset_btn()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._position_reset_btn()

    def _position_reset_btn(self):
        margin = 20
        self.reset_btn.move(self.width() - self.reset_btn.width() - margin, margin)

    def wheelEvent(self, event):
        self.follow_mode = False
        factor = 1.1 if event.angleDelta().y() > 0 else 0.9  # Zoom in/out based on scroll direction
        self.chart.zoom(factor)

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.MouseButton.LeftButton:
            self.follow_mode = False
            self.last_mouse_pos = event.pos()

    def mouseMoveEvent(self, event):
        if event.buttons() & QtCore.Qt.MouseButton.LeftButton:
            delta = event.pos() - self.last_mouse_pos
            self.chart.scroll(-delta.x(), delta.y())
            self.last_mouse_pos = event.pos()

    def _trim_old_points(self, series: QLineSeries, cutoff_msecs: int):
        """Drop points older than cutoff in one batch (avoid O(n²) remove(0) loops)."""
        count = series.count()
        if count == 0:
            return

        remove_count = 0
        while remove_count < count and series.at(remove_count).x() < cutoff_msecs:
            remove_count += 1

        if remove_count > 0:
            series.removePoints(0, remove_count)

    def update_chart(self, values: list):
        current_time = QDateTime.currentDateTime()
        cutoff_msecs = current_time.addSecs(-self.max_history_secs).toMSecsSinceEpoch()

        for series, value in zip(self.series_list, values):
            series.append(current_time.toMSecsSinceEpoch(), value)
            self._trim_old_points(series, cutoff_msecs)

        if self.follow_mode:  # only move X axis in follow mode
            min_time = current_time.addSecs(-self.seconds)
            self.axis_x.setRange(min_time, current_time)

    def reset_view(self):
        self.chart.zoomReset()
        self.follow_mode = True