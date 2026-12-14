from datetime import datetime, timezone
from threading import Thread
from time import sleep

from PySide6.QtWidgets import QWidget

from Device_controllers.scale_plc_controller import ScalePLCController
from Gui.Charts.zoomable_chart import ZoomableChart
from Gui.Custom_functions.test_plan_tab import TestPlanTab
from Qt_files.Qt_python.ui_wind_tunnel_scale_view import Ui_Form
from Utils.static_methods import add_sec_to_current_time


class ScaleView(QWidget):
    def __init__(self, scale_controller: ScalePLCController):
        QWidget.__init__(self)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.scales = scale_controller
        self.stop_plan = False

        self.current_pitch = 0.0
        self.current_roll = 0.0
        self.current_yaw = 0.0

        self.scale_chart = ZoomableChart(
            "Balances",
            x_axis_seconds=600,
            y_axis=(-500, 500),
            line_name=["Fx", "Fy", "Fz", "Mx", "My", "Mz"],
            line_count=6,
        )
        self.ui.scale_chart.addWidget(self.scale_chart)

        self.test_plan_wg = TestPlanTab(["Pitch", "Roll", "Yaw"])
        self.ui.test_plan_lo.addWidget(self.test_plan_wg)

        self._initial_graphical_changes()
        self._bind_buttons()
        self._bind_emits()

    def _initial_graphical_changes(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.chart_pg)
        self.test_plan_wg.show_message(False)

    def _bind_buttons(self):
        self.ui.test_plan_pg_btn.clicked.connect(
            lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.test_plan_pg)
        )
        self.ui.chart_pg_btn.clicked.connect(
            lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.chart_pg)
        )

        self.ui.set_pitch_btn.clicked.connect(
            lambda: self._set_parameters(pitch=float(self.ui.set_pitch_le.text()))
        )
        self.ui.set_roll_btn.clicked.connect(
            lambda: self._set_parameters(roll=float(self.ui.set_roll_le.text()))
        )
        self.ui.set_yaw_btn.clicked.connect(
            lambda: self._set_parameters(yaw=float(self.ui.set_yaw_le.text()))
        )

        self.ui.stop_scale_btn.clicked.connect(self.scales.stop_driver)
        self.ui.tare_btn.clicked.connect(self.scales.tare)

        self.test_plan_wg.ui.start_test_plan_btn.clicked.connect(self._start_test_plan)
        self.test_plan_wg.ui.stop_test_plan_btn.clicked.connect(self._stop_plan)

    def _bind_emits(self):
        self.scales.POS_DATA.connect(self._handle_pos_data)
        self.scales.SCALE_DATA.connect(self._handle_scale_data)
        self.scales.PLC_CONNECTED.connect(self._on_plc_connected)

    def _on_plc_connected(self, connected: bool):
        self.ui.connected_message_wg.setVisible(not connected)

    def _handle_pos_data(self, data: dict):
        self.current_pitch = data.get("pitch", 0)
        self.current_roll = data.get("roll", 0)
        self.current_yaw = data.get("yaw", 0)
        self.ui.current_pitch_lbl.setText(f"{self.current_pitch:.2f}")
        self.ui.current_roll_lbl.setText(f"{self.current_roll:.2f}")
        self.ui.current_yaw_lbl.setText(f"{self.current_yaw:.2f}")

    def _handle_scale_data(self, data: dict):
        values = [data["x"], data["y"], data["z"], data["mx"], data["my"], data["mz"]]
        self.ui.fx_lbl.setText(f"{values[0]:.2f}")
        self.ui.fy_lbl.setText(f"{values[1]:.2f}")
        self.ui.fz_lbl.setText(f"{values[2]:.2f}")
        self.ui.mx_lbl.setText(f"{values[3]:.2f}")
        self.ui.my_lbl.setText(f"{values[4]:.2f}")
        self.ui.mz_lbl.setText(f"{values[5]:.2f}")
        self.scale_chart.update_chart(values)

    def _set_parameters(
        self,
        pitch: float | None = None,
        roll: float | None = None,
        yaw: float | None = None,
    ):
        self.scales.set_pitch_yaw_roll(
            pitch if pitch is not None else self.current_pitch,
            yaw if yaw is not None else self.current_yaw,
            roll if roll is not None else self.current_roll,
        )

    def _start_test_plan(self):
        Thread(target=self._run_test_plan, daemon=True).start()

    def _run_test_plan(self):
        test_plan = self.test_plan_wg.get_test_plan()
        self.test_plan_wg.reset_highlight()
        self.test_plan_wg.show_message(True)
        try:
            for row in test_plan:
                self.test_plan_wg.highlight_next_row()
                self._set_parameters(row[1], row[2], row[3])
                self._wait_until(add_sec_to_current_time(row[0]))

                if self.stop_plan:
                    self.stop_plan = False
                    break
        finally:
            self.test_plan_wg.show_message(False)

    def _wait_until(self, target_time: datetime):
        while datetime.now(timezone.utc) < target_time and not self.stop_plan:
            sleep(0.1)

    def _stop_plan(self):
        self.stop_plan = True
