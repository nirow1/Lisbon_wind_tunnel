from PySide6.QtWidgets import QLabel, QWidget

from Device_controllers.tlaskan_controller import TlaskanController
from Gui.Charts.zoomable_chart import ZoomableChart
from Qt_files.Qt_python.ui_wind_tunnel_pressure_view import Ui_Form


class PressureView(QWidget):
    def __init__(self, tlaskans: tuple):
        QWidget.__init__(self)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.tlaskan_1: TlaskanController = tlaskans[0]
        self.tlaskan_2: TlaskanController = tlaskans[1]

        self.pressure_chart_1 = ZoomableChart("pressure 1",
                                              x_axis_seconds=600,
                                              y_axis=(-500, 500),
                                              line_name=[f"P{i}" for i in range(1,13)],
                                              line_count=12)
        self.ui.pressure_chart_lo.addWidget(self.pressure_chart_1)

        self.pressure_chart_2 = ZoomableChart("pressure 2",
                                              x_axis_seconds=600,
                                              y_axis=(-1000, 1000),
                                              line_name=[f"P{i}" for i in range(1,13)],
                                              line_count=12)
        self.ui.pressure_chart_lo_2.addWidget(self.pressure_chart_2)

        self._bind_buttons()
        self._bind_emits()
        self._initial_graphical_changes()

    def _initial_graphical_changes(self):
        pass

    def _bind_buttons(self):
        self.ui.page_1_btn.clicked.connect(lambda: self.ui.stackedWidget_3.setCurrentWidget(self.ui.page))
        self.ui.page_2_btn.clicked.connect(lambda: self.ui.stackedWidget_3.setCurrentWidget(self.ui.page_2))

        self.ui.reset_pressure_chart_btn.clicked.connect(self.pressure_chart_1.reset_axis)
        self.ui.reset_pressure_chart_btn_2.clicked.connect(self.pressure_chart_2.reset_axis)

        self.ui.tare_device_1_btn.clicked.connect(self.tlaskan_1.tare)
        self.ui.tare_device_2_btn.clicked.connect(self.tlaskan_2.tare)

    def _bind_emits(self):
        self.tlaskan_1.PRESSURE_DATA.connect(lambda data: self._handle_pressure_data(data,
         self.ui.widget, 1))
        self.tlaskan_2.PRESSURE_DATA.connect(lambda data: self._handle_pressure_data(data,
        self.ui.widget_5, 2))
        self.tlaskan_1.DEVICE_CONNECTED.connect(self._on_tlaskan_1_connected)
        self.tlaskan_2.DEVICE_CONNECTED.connect(self._on_tlaskan_2_connected)

    def _on_tlaskan_1_connected(self, connected: bool):
        self.ui.connected_message_wg_1.setVisible(not connected)

    def _on_tlaskan_2_connected(self, connected: bool):
        self.ui.connected_message_wg_2.setVisible(not connected)

    def _handle_pressure_data(self, pressure_data: list, widget: QWidget, id : int):
        for i, value in enumerate(pressure_data):
            label = widget.findChild(QLabel, f"lbl_{id}_p_{i + 1}")
            if label is not None:
                label.setText(f"{value:.2f}")

        if id == 1:
            self.pressure_chart_1.update_chart(pressure_data)
        else:
            self.pressure_chart_2.update_chart(pressure_data)