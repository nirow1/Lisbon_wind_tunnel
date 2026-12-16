from datetime import datetime, timezone
from threading import Thread
from time import sleep

from PySide6.QtCore import Signal
from PySide6.QtGui import QIntValidator
from PySide6.QtWidgets import QWidget

from Device_controllers.driver_2d_plc_controller import Driver2DPLCController
from Device_controllers.driver_3d_plc_controller import Driver3DPLCController
from Gui.Custom_functions.test_plan_tab import TestPlanTab
from Gui.Custom_widgets.pos_field_view import PositionFieldWidget
from Qt_files.Qt_python.ui_wind_tunnel_traverser_view import Ui_Form
from Utils.static_methods import add_sec_to_current_time

# 2D ready/moving stay 0 after the axis has arrived, so the plan follows position.
_2D_ARRIVAL_TOLERANCE = 0.05


class TraverserView(QWidget):
    TEST_RUNNING = Signal(bool)
    SHOW_2D_PLAN_MESSAGE = Signal(bool)
    RESET_2D_PLAN = Signal()
    HIGHLIGHT_2D_PLAN = Signal()
    SHOW_3D_PLAN_MESSAGE = Signal(bool)
    RESET_3D_PLAN = Signal()
    HIGHLIGHT_3D_PLAN = Signal()

    def __init__(self, plc_3d: Driver3DPLCController, plc_2d: Driver2DPLCController):
        QWidget.__init__(self)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.stop_plan = False
        self.plc_3d = plc_3d
        self.plc_2d = plc_2d

        self.ready_2d = 1
        self.moving_2d = 0
        self.ready_3d = 1
        self.moving_3d = 0

        self.current_x_2d = 0.0
        self.current_y_2d = 0.0
        self.current_x_3d = 0.0
        self.current_y_3d = 0.0
        self.current_z_3d = 0.0

        self.field_2d = PositionFieldWidget(1000,
                                            1000,
                                            400,
                                            400,
                                            invert_y=True)
        self.ui.field_2d_lo.addWidget(self.field_2d)

        self.field_3d_xy = PositionFieldWidget(1470,1470, 350, 350)
        self.ui.field_3d_xy_lo.addWidget(self.field_3d_xy)
        self.field_3d_xz = PositionFieldWidget(1470,850, 350, 350)
        self.ui.field_3d_xz_lo.addWidget(self.field_3d_xz)

        self.test_plan_2d = TestPlanTab(["Pos X","Pos Y"])
        self.ui.test_plan_2d_lo.addWidget(self.test_plan_2d)

        self.test_plan_3d = TestPlanTab(["Pos X","Pos Y","Pos Z"])
        self.ui.test_plan_3d_lo.addWidget(self.test_plan_3d)

        self.ui.set_pos_x_2d_le.setValidator(QIntValidator(0, 1000))
        self.ui.set_pos_y_2d_le.setValidator(QIntValidator(0, 1000))
        self.ui.set_pos_x_3d_le.setValidator(QIntValidator(0, 1050))
        self.ui.set_pos_y_3d_le.setValidator(QIntValidator(0, 1040))
        self.ui.set_pos_z_3d_le.setValidator(QIntValidator(0, 605))

        self._init_graphical_changes()
        self._bind_buttons()
        self._bind_emits()

    def _init_graphical_changes(self):
        self.test_plan_2d.show_message(False)
        self.test_plan_3d.show_message(False)

    def _bind_buttons(self):
        self.ui.pg_2d_btn.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.drivers_2d_pg))
        self.ui.pg_3d_btn.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.drivers_3d_pg))

        self.ui.set_pos_x_2d_btn.clicked.connect(lambda: self.set_all_positions_2d(x_pos=float(self.ui.set_pos_x_2d_le.text())))
        self.ui.set_pos_y_2d_btn.clicked.connect(lambda: self.set_all_positions_2d(y_pos=float(self.ui.set_pos_y_2d_le.text())))

        self.ui.set_pos_x_3d_btn.clicked.connect(lambda: self.set_all_positions_3d(x_pos=float(self.ui.set_pos_x_3d_le.text())))
        self.ui.set_pos_y_3d_btn.clicked.connect(lambda: self.set_all_positions_3d(y_pos=float(self.ui.set_pos_y_3d_le.text())))
        self.ui.set_pos_z_3d_btn.clicked.connect(lambda: self.set_all_positions_3d(z_pos=float(self.ui.set_pos_z_3d_le.text())))

        self.test_plan_2d.ui.start_test_plan_btn.clicked.connect(self._start_test_plan)
        self.test_plan_2d.ui.stop_test_plan_btn.clicked.connect(self._stop_plan)

        self.ui.continue_btn.clicked.connect(self._accept_alert_message)

        self.ui.stop_driver_3d_btn.clicked.connect(self.plc_3d.stop_driver)
        self.ui.stop_driver_2d_btn.clicked.connect(self.plc_2d.stop_driver)

        self.test_plan_3d.ui.start_test_plan_btn.clicked.connect(self._start_3d_test_plan)
        self.test_plan_3d.ui.stop_test_plan_btn.clicked.connect(self._stop_plan)

    def _bind_emits(self):
        self.plc_3d.DRIVERS_POS.connect(self._show_3d_drivers_pos)
        self.plc_3d.STATUS_DATA.connect(self._set_3d_status)
        self.plc_3d.PLC_CONNECTED.connect(self._on_plc_3d_connected)
        self.plc_2d.DRIVERS_POS.connect(self._show_2d_drivers_pos)
        self.plc_2d.STATUS_DATA.connect(self._set_2d_status)
        self.plc_2d.PLC_CONNECTED.connect(self._on_plc_2d_connected)
        self.TEST_RUNNING.connect(self._set_buttons_state)
        self.SHOW_2D_PLAN_MESSAGE.connect(self.test_plan_2d.show_message)
        self.RESET_2D_PLAN.connect(self.test_plan_2d.reset_highlight)
        self.HIGHLIGHT_2D_PLAN.connect(self.test_plan_2d.highlight_next_row)
        self.SHOW_3D_PLAN_MESSAGE.connect(self.test_plan_3d.show_message)
        self.RESET_3D_PLAN.connect(self.test_plan_3d.reset_highlight)
        self.HIGHLIGHT_3D_PLAN.connect(self.test_plan_3d.highlight_next_row)

    def _on_plc_3d_connected(self, connected: bool):
        self.ui.connected_message_wg_2.setVisible(not connected)

    def _on_plc_2d_connected(self, connected: bool):
        self.ui.connected_message_wg.setVisible(not connected)

    def _set_2d_status(self, status_data: dict):
        self.ready_2d = status_data.get("ready", 0)
        self.moving_2d = status_data.get("moving", 0)

    def _set_3d_status(self, status_data: dict):
        self.ready_3d = status_data.get("ready", 0)
        self.moving_3d = status_data.get("moving", 0)

    def _driver_3d_settled(self) -> bool:
        return bool(self.ready_3d) and not self.moving_3d

    def show_alert_message(self,):
        self.ui.pg_2d_btn.hide()
        self.ui.pg_3d_btn.hide()
        self.ui.stackedWidget.setCurrentWidget(self.ui.page)

    def _accept_alert_message(self):
        self.ui.pg_2d_btn.show()
        self.ui.pg_3d_btn.show()
        self.ui.stackedWidget.setCurrentWidget(self.ui.drivers_2d_pg)

    def _set_buttons_state(self, running: bool):
        enabled = not running
        self.ui.set_pos_x_2d_btn.setEnabled(enabled)
        self.ui.set_pos_y_2d_btn.setEnabled(enabled)
        self.ui.set_pos_x_3d_btn.setEnabled(enabled)
        self.ui.set_pos_y_3d_btn.setEnabled(enabled)
        self.ui.set_pos_z_3d_btn.setEnabled(enabled)

    def _show_2d_drivers_pos(self, pos: dict):
        self.current_x_2d = pos.get("x", 0)
        self.current_y_2d = pos.get("y", 0)
        self.field_2d.update_position(self.current_x_2d, self.current_y_2d)
        self.ui.pos_x_2d_lbl.setText(str(round(self.current_x_2d, 2)))
        self.ui.pos_y_2d_lbl.setText(str(round(self.current_y_2d, 2)))

    def _show_3d_drivers_pos(self, pos: dict):
        self.current_x_3d = pos.get("x", 0)
        self.current_y_3d = pos.get("y", 0)
        self.current_z_3d = pos.get("z", 0)

        self.field_3d_xy.update_position(self.current_x_3d, self.current_y_3d)
        self.field_3d_xz.update_position(self.current_x_3d, self.current_z_3d)

        self.ui.set_pos_x_3d_lbl.setText(str(round(self.current_x_3d, 2)))
        self.ui.set_pos_y_3d_lbl.setText(str(round(self.current_y_3d, 2)))
        self.ui.set_pos_z_3d_lbl.setText(str(round(self.current_z_3d, 2)))

    def set_all_positions_2d(self, x_pos: float | None = None, y_pos: float | None = None):
        self.plc_2d.set_2d_pos(x_pos if x_pos is not None else self.current_x_2d, y_pos if y_pos is not None else self.current_y_2d)

    def set_all_positions_3d(self, x_pos: float | None = None, y_pos: float | None = None, z_pos: float | None = None):
        self.plc_3d.set_3d_pos(x_pos if x_pos is not None else self.current_x_3d, y_pos if y_pos is not None else self.current_y_3d, z_pos if z_pos is not None else self.current_z_3d)

    def test_ver_pos(self, ver_pos):
        self.ui.set_pos_x_2d_le.setText(str(ver_pos))

    def test_hor_pos(self, hor_pos):
        self.ui.set_pos_y_2d_le.setText(str(hor_pos))

    def _start_test_plan(self):
        test_plan = self.test_plan_2d.get_test_plan()
        Thread(target=self._run_2d_test_plan, args=(test_plan,), daemon=True).start()

    def _start_3d_test_plan(self):
        test_plan = self.test_plan_3d.get_test_plan()
        Thread(target=self._run_3d_test_plan, args=(test_plan,), daemon=True).start()

    def _run_2d_test_plan(self, test_plan):
        self.TEST_RUNNING.emit(True)
        self.RESET_2D_PLAN.emit()
        self.SHOW_2D_PLAN_MESSAGE.emit(True)
        try:
            for row in test_plan:
                x_pos = self._plan_value(row[1])
                y_pos = self._plan_value(row[2])
                target_x = self.current_x_2d if x_pos is None else x_pos
                target_y = self.current_y_2d if y_pos is None else y_pos
                self.HIGHLIGHT_2D_PLAN.emit()
                self.set_all_positions_2d(x_pos, y_pos)
                self._wait_until_2d_at(target_x, target_y)
                self._wait_until(add_sec_to_current_time(row[0]))

                if self.stop_plan:
                    self.stop_plan = False
                    break
        finally:
            self.SHOW_2D_PLAN_MESSAGE.emit(False)
            self.TEST_RUNNING.emit(False)

    def _run_3d_test_plan(self, test_plan):
        self.TEST_RUNNING.emit(True)
        self.RESET_3D_PLAN.emit()
        self.SHOW_3D_PLAN_MESSAGE.emit(True)
        try:
            for row in test_plan:
                self.HIGHLIGHT_3D_PLAN.emit()
                self.set_all_positions_3d(
                    self._plan_value(row[1]),
                    self._plan_value(row[2]),
                    self._plan_value(row[3]),
                )
                self._wait_until_correct_pos(self._driver_3d_settled)
                self._wait_until(add_sec_to_current_time(row[0]))

                if self.stop_plan:
                    self.stop_plan = False
                    break
        finally:
            self.SHOW_3D_PLAN_MESSAGE.emit(False)
            self.TEST_RUNNING.emit(False)

    @staticmethod
    def _plan_value(value):
        # Blank cells stay None so that axis keeps its current position.
        if value == "":
            return None
        return float(value)

    def _wait_until(self, target_time: datetime):
        while datetime.now(timezone.utc) < target_time and not self.stop_plan:
            sleep(0.1)

    def _wait_until_2d_at(self, target_x: float, target_y: float):
        while not self.stop_plan and not self._2d_at_target(target_x, target_y):
            sleep(0.1)

    def _2d_at_target(self, target_x: float, target_y: float) -> bool:
        return (
            abs(self.current_x_2d - target_x) <= _2D_ARRIVAL_TOLERANCE
            and abs(self.current_y_2d - target_y) <= _2D_ARRIVAL_TOLERANCE
        )

    def _wait_until_correct_pos(self, is_settled):
        # PLC status lags the command; without this settle time the loop exits
        # immediately while still ready/not-moving and every point is fired at once.
        sleep(0.3)
        while not is_settled() and not self.stop_plan:
            sleep(0.1)

    def _stop_plan(self):
        self.stop_plan = True