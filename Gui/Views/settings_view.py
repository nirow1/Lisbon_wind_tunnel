from threading import Thread

from openpyxl import load_workbook
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon, QIntValidator
from PySide6.QtWidgets import QFileDialog, QHeaderView, QTableWidgetItem, QWidget

from Device_controllers.scale_plc_controller import ScalePLCController
from Device_controllers.tlaskan_controller import TlaskanController
from Device_controllers.tunnel_plc_controller import TunnelPLCController
from Gui.Custom_functions.saving_thread import SavingThread
from Qt_files.Qt_python.ui_wind_tunnel_settings_view import Ui_Form


class SettingsView(QWidget):
    RETURN_TO_MAIN = Signal()
    TUNNEL_SAVE_HZ = Signal(int)
    PID_CURRENT = Signal(list)

    def __init__(self, plc: TunnelPLCController, scales: ScalePLCController, tlaskans: list[TlaskanController]):
        QWidget.__init__(self)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self._average_speed = [0]
        self._req_velocity: float = 0.0

        self.default_values = [0, 0.0010000000474974513, 6.0, 256, 5.0, 0.25, 25.0, 0.699999988079071,
                               0.699999988079071, 30.0, 4.0, 0.05000000074505806, 10.0, 0, 0, 256, 1.25]

        self.regulation: bool = False

        self.plc = plc
        self.scales = scales
        self.tlaskans = tlaskans
        self._init_pid_page()
        self._init_balances_page()
        self._init_acquisition_page()

    #___________________________ PID page______________________
    def _init_pid_page(self):
        order = [0, 30, 34, 38, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76.1, 76.2, 78, 80]
        for row in range(len(order)):
            default = self.default_values[row] if row < len(self.default_values) else ""
            default_item = QTableWidgetItem(str(default))
            default_item.setFlags(default_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.ui.pid_tw.setItem(row, 0, default_item)

            current_item = QTableWidgetItem("")
            current_item.setFlags(current_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.ui.pid_tw.setItem(row, 1, current_item)

            self.ui.pid_tw.setItem(row, 2, QTableWidgetItem(""))

        self.PID_CURRENT.connect(self._show_pid_current)
        self.ui.pid_btn.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.pid_pg))
        self.ui.save_pid_btn.clicked.connect(self._set_values)
        self.ui.default_pid_btn.clicked.connect(self._set_defaults)
        # PLC_CONNECTED emits bool — call _confirm_changes only on connect
        self.plc.PLC_CONNECTED.connect(lambda connected: self._check_parameters() if connected else None)

    def _set_defaults(self):
        for row, value in enumerate(self.default_values):
            self.ui.pid_tw.setItem(row, 2, QTableWidgetItem(str(value)))

    def _set_values(self):
        order = [0, 30, 34, 38, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76.1, 76.2, 78, 80]
        values = {}
        for row, key in enumerate(order):
            item = self.ui.pid_tw.item(row, 2)
            values[key] = float(item.text()) if item is not None and item.text() != "" else 0.0

        Thread(target=self._send_and_confirm, args=(values,), daemon=True).start()

    def _send_and_confirm(self, values: dict):
        self.plc.set_parameter_data(values)
        self._check_parameters()

    def _check_parameters(self):
        data = self.plc.read_parameter_data()
        if data is None:
            return

        bool_38 = data[10]
        bool_76 = data[20]
        bool_78 = data[21]

        data_dict = {
            0: data[0], 2: data[1], 6: data[2], 10: data[3], 14: data[4],
            18: data[5], 22: data[6], 26: data[7], 30: data[8], 34: data[9], 38: bool_38,
            40: data[11], 44: data[12], 48: data[13], 52: data[14], 56: data[15], 60: data[16],
            64: data[17], 68: data[18], 72: data[19],
            76.1: (bool_76 >> 1) & 1, 76.2: (bool_76 >> 2) & 1,
            78: bool_78, 80: data[22]
        }

        order = [0, 30, 34, 38, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76.1, 76.2, 78, 80]
        self.PID_CURRENT.emit([data_dict.get(key, "") for key in order])

    def _show_pid_current(self, values: list):
        for row, value in enumerate(values):
            current_item = QTableWidgetItem(str(value))
            current_item.setFlags(current_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            self.ui.pid_tw.setItem(row, 1, current_item)

    #___________________________ Balances page______________________
    def _init_balances_page(self):
        self.ui.load_coefs_btn.setIcon(QIcon("./App_data/dir_icon.png"))
        self.ui.coefficient_tw.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self._load_coeff_table(*self.scales.get_coefficients())

        self.ui.balances_btn.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.balances_pg))
        self.ui.save_balance_btn.clicked.connect(self._save_coefficients)
        self.ui.default_balance_btn.clicked.connect(self._load_default_coefficients)
        self.ui.load_coefs_btn.clicked.connect(self._load_coefficients)

    def _save_coefficients(self):
        values = self._read_coeff_table()
        if values is None:
            return
        self.scales.set_coefficients(*values)
        self._load_coeff_table(*self.scales.get_coefficients())

    def _load_default_coefficients(self):
        self.scales.reset_coefficients()
        self._load_coeff_table(*self.scales.get_coefficients())

    def _load_coefficients(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Excel file",
            "",
            "Excel Files (*.xlsx *.xlmx);;All Files (*)",
        )
        if not file_path:
            return

        self.ui.load_coefs_le.setText(file_path)
        workbook = load_workbook(file_path, data_only=True, read_only=True)
        sheet = workbook.active
        coeffs = [
            [float(sheet.cell(row=row, column=col).value) for col in range(1, 7)]
            for row in range(1, 7)
        ]
        offsets = [float(sheet.cell(row=7, column=col).value) for col in range(1, 7)]
        workbook.close()
        self._load_coeff_table(coeffs, offsets)

    @staticmethod
    def _format_coeff(value: float) -> str:
        return f"{value:.10f}".rstrip("0").rstrip(".")

    def _load_coeff_table(self, coeffs: list[list[float]], offsets: list[float]) -> None:
        for row in range(6):
            for col in range(6):
                self.ui.coefficient_tw.setItem(row, col, QTableWidgetItem(self._format_coeff(coeffs[row][col])))
        for col in range(6):
            self.ui.coefficient_tw.setItem(6, col, QTableWidgetItem(self._format_coeff(offsets[col])))

    def _read_coeff_table(self) -> tuple[list[list[float]], list[float]] | None:
        coeffs = []
        try:
            for row in range(6):
                coeffs.append([float(self.ui.coefficient_tw.item(row, col).text()) for col in range(6)])
            offsets = [float(self.ui.coefficient_tw.item(6, col).text()) for col in range(6)]
        except (AttributeError, ValueError):
            return None
        return coeffs, offsets

    #___________________________ Acquisition page______________________
    def _init_acquisition_page(self):
        self.ui.tenso_frequency_le.setValidator(
            QIntValidator(ScalePLCController.CSV_HZ_MIN, ScalePLCController.CSV_HZ_MAX, self)
        )
        self.ui.tenso_frequency_le.setPlaceholderText(
            f"{ScalePLCController.CSV_HZ_MIN}-{ScalePLCController.CSV_HZ_MAX}"
        )

        validator = QIntValidator(TlaskanController.CSV_HZ_MIN, TlaskanController.CSV_HZ_MAX, self)
        for line_edit, cur_label in (
            (self.ui.tlaskan_1_frequency_le, self.ui.tlaskan_1_cur_acq),
            (self.ui.tlaskan_2_frequency_le, self.ui.tlaskan_2_cur_acq),
        ):
            line_edit.setValidator(validator)
            line_edit.setPlaceholderText(f"{TlaskanController.CSV_HZ_MIN}-{TlaskanController.CSV_HZ_MAX}")
            cur_label.setText(str(TlaskanController.DEFAULT_CSV_HZ))

        self.ui.tunnel_frequency_le.setValidator(
            QIntValidator(SavingThread.SAVE_HZ_MIN, SavingThread.SAVE_HZ_MAX, self)
        )
        self.ui.tunnel_frequency_le.setPlaceholderText(
            f"{SavingThread.SAVE_HZ_MIN}-{SavingThread.SAVE_HZ_MAX}"
        )
        self.ui.tunnel_cur_acq.setText(str(SavingThread.DEFAULT_SAVE_HZ))

        self.ui.acquisition_btn.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.acquisition_pg))
        self.ui.tenso_frequency_bnt.clicked.connect(self._set_tenso_save_frequency)
        self.ui.tlaskan_1_frequency_bnt.clicked.connect(lambda: self._set_tlaskan_save_frequency(0))
        self.ui.tlaskan_2_frequency_bnt_3.clicked.connect(lambda: self._set_tlaskan_save_frequency(1))
        self.ui.tunnel_frequency_bnt.clicked.connect(self._set_tunnel_save_frequency)

    def _set_tenso_save_frequency(self):
        text = self.ui.tenso_frequency_le.text().strip()
        if not text:
            return
        hz = int(text)
        if not (ScalePLCController.CSV_HZ_MIN <= hz <= ScalePLCController.CSV_HZ_MAX):
            return
        self.scales.set_tenso_save_frequency(hz)

    def _set_tlaskan_save_frequency(self, index: int):
        line_edits = (self.ui.tlaskan_1_frequency_le, self.ui.tlaskan_2_frequency_le)
        cur_labels = (self.ui.tlaskan_1_cur_acq, self.ui.tlaskan_2_cur_acq)
        text = line_edits[index].text().strip()
        if not text:
            return
        try:
            hz = int(text)
        except ValueError:
            return
        if not (TlaskanController.CSV_HZ_MIN <= hz <= TlaskanController.CSV_HZ_MAX):
            return
        self.tlaskans[index].set_csv_save_frequency(hz)
        line_edits[index].setText(str(hz))
        cur_labels[index].setText(str(hz))

    def _set_tunnel_save_frequency(self):
        text = self.ui.tunnel_frequency_le.text().strip()
        if not text:
            return
        try:
            hz = int(text)
        except ValueError:
            return
        if not (SavingThread.SAVE_HZ_MIN <= hz <= SavingThread.SAVE_HZ_MAX):
            return
        self.TUNNEL_SAVE_HZ.emit(hz)
        self.ui.tunnel_frequency_le.setText(str(hz))
        self.ui.tunnel_cur_acq.setText(str(hz))
