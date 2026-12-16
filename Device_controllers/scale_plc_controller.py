import csv
import time
from pathlib import Path
from threading import Lock, Thread
from time import sleep

from PySide6.QtCore import Signal

from Device_controllers.polling_plc_controller import PollingPLCController
from Device_controllers.tenso_scanner_controller import TensoScannerController
from Utils.device_csv_logger import DeviceCsvLogger
from Utils.helper_functions import byte_to_bits


class ScalePLCController(PollingPLCController):
    SCALE_DATA = Signal(dict)
    POS_DATA = Signal(dict)
    STATUS_DATA = Signal(dict)

    COEFFS_PATH = Path("./App_data/scale_plc_coefficients.csv")
    DEFAULT_COEFFS_PATH = Path("./App_data/default_scale_plc_coefficients.csv")

    CSV_HZ_MIN = 1
    CSV_HZ_MAX = 200
    DEFAULT_CSV_HZ = 100
    _GUI_EMIT_PERIOD_S = 0.1

    # DB100 byte offsets. Register 26 stays 0 (normal pitch/roll/yaw) unless a sinusoid is on.
    _SCALE_MODE_BYTE = 26
    _SINUSOID_RUN_BYTE = 44
    _SINUSOID_AXES = {
        "pitch": {"amplitude": 32, "frequency": 40, "offset": 50, "mode": 2},
        "yaw": {"amplitude": 28, "frequency": 36, "offset": 46, "mode": 1},
        "roll": {"amplitude": 54, "frequency": 58, "offset": 62, "mode": 3},
    }

    def __init__(self, ip_address="192.168.10.12"):
        super().__init__(ip_address, read_nb=101, write_nb=100, param_nb=4)
        self.tenso_scanners = (TensoScannerController("192.168.10.96"),
                               TensoScannerController("192.168.10.97"))
        self.tenso_data = {"ch1_tso1": 0, "ch2_tso1": 0, "ch3_tso1": 0,
                           "ch1_tso2": 0, "ch2_tso2": 0, "ch3_tso2": 0,}

        self._is_all_homed: bool | None = None
        self._active_sinusoid: str | None = None
        # TEMP: collect samples for column averages
        self._tenso_samples: list[list] = []
        self._tare_offsets = [0.0] * 6
        self._last_raw_values = [0.0] * 6
        self._coeffs: list[list[float]] = []
        self._offsets: list[float] = []
        self._force_lock = Lock()
        self._scanner1_ready = False
        self._scanner2_ready = False
        self._csv_hz = self.DEFAULT_CSV_HZ
        self._last_csv_us: int | None = None
        self._prev_csv_sample_us: int | None = None
        self._csv_sample_dt_us = 2495
        self._next_gui_t = 0.0
        self._csv = DeviceCsvLogger(
            basename="scale_forces",
            header=["Timestamp_ms", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
            delimiter=",",
            ip=self.ip,
        )
        self.load_coefficients()
        self.bind_emits()
        self.set_tenso_save_frequency(self.DEFAULT_CSV_HZ)

    def set_csv_path(self, path):
        self._csv.set_directory(path if path else "")

    def start_csv_logging(self):
        self._csv.start()

    def stop_csv_logging(self):
        self._csv.stop()

    def _read_main_data(self) -> list | None:
        try:
            scale_data = self._read_plc_data(self.read_nb, 0, 34, '>4dH')

            status_data = byte_to_bits(((scale_data[4] & 0xFF) << 8) | (scale_data[4] >> 8), "little")

            self._is_all_homed = bool(status_data[10])

            return [{"roll": scale_data[2], "pitch": scale_data[1], "yaw": scale_data[0], "axis_4": scale_data[3]},
                    {"ready": status_data[0], "moving": status_data[2], "allhoomed": status_data[10]}]

        except Exception:
            return None

    def bind_emits(self) -> None:
        self.tenso_scanners[0].set_sample_callback(
            lambda data, timestamp_us: self._handle_tenso_data(data, 1, timestamp_us)
        )
        self.tenso_scanners[1].set_sample_callback(
            lambda data, timestamp_us: self._handle_tenso_data(data, 2, timestamp_us)
        )
        self.PLC_CONNECTED.connect(self._on_plc_connected)

    def _on_plc_connected(self, connected: bool = True) -> None:
        if not connected:
            self._is_all_homed = None
            return
        self._is_all_homed = None
        self.connect_to_tenso_scanners()
        Thread(target=self._home_after_status, daemon=True).start()

    def _home_after_status(self) -> None:
        while self.connected and self._is_all_homed is None:
            sleep(0.05)
        if self.connected and not self._is_all_homed:
            self.home_scale()

    def connect_to_tenso_scanners(self, connected: bool = True) -> None:
        if not connected:
            return
        self.tenso_scanners[0].start()
        self.tenso_scanners[1].start()

    def set_tenso_save_frequency(self, hz: int) -> None:
        hz = max(self.CSV_HZ_MIN, min(self.CSV_HZ_MAX, int(hz)))
        self._csv_hz = hz
        self._last_csv_us = None
        self._prev_csv_sample_us = None
        publish_hz = max(hz, 10)
        for scanner in self.tenso_scanners:
            scanner.set_publish_hz(publish_hz)

    def _handle_tenso_data(self, data: list, id: int, timestamp_us: int) -> None:
        with self._force_lock:
            if id == 1:
                self.tenso_data["ch1_tso1"] = data[0]
                self.tenso_data["ch2_tso1"] = data[1]
                self.tenso_data["ch3_tso1"] = data[2]
                self._scanner1_ready = True
            else:
                self.tenso_data["ch1_tso2"] = data[0]
                self.tenso_data["ch2_tso2"] = data[1]
                self.tenso_data["ch3_tso2"] = data[2]
                self._scanner2_ready = True
                if self._scanner1_ready and self._scanner2_ready:
                    self._make_calculations(timestamp_us)

    def _csv_due(self, timestamp_us: int) -> bool:
        if self._last_csv_us is None:
            self._last_csv_us = timestamp_us
            self._prev_csv_sample_us = timestamp_us
            return True
        incoming = timestamp_us - self._prev_csv_sample_us
        self._prev_csv_sample_us = timestamp_us
        if 0 < incoming <= 2_000_000:
            self._csv_sample_dt_us = incoming
        period_us = int(round(1_000_000 / self._csv_hz))
        elapsed = timestamp_us - self._last_csv_us
        if elapsed + self._csv_sample_dt_us // 2 >= period_us:
            self._last_csv_us = timestamp_us
            return True
        return False

    def get_coefficients(self) -> tuple[list[list[float]], list[float]]:
        with self._force_lock:
            return [row[:] for row in self._coeffs], self._offsets[:]

    def set_coefficients(self, coeffs: list[list[float]], offsets: list[float]) -> None:
        with self._force_lock:
            self._coeffs = [row[:] for row in coeffs]
            self._offsets = offsets[:]
        self.save_coefficients()

    def reset_coefficients(self) -> None:
        self.load_coefficients(self.DEFAULT_COEFFS_PATH)
        self.save_coefficients()

    def load_coefficients(self, path: Path | None = None) -> None:
        coeffs_path = path or self.COEFFS_PATH
        if not coeffs_path.exists():
            with self._force_lock:
                self._coeffs = [[0.0] * 6 for _ in range(6)]
                self._offsets = [0.0] * 6
            self.save_coefficients()
            return
        with coeffs_path.open(newline="") as f:
            rows = list(csv.reader(f))
        # Excel-like: header + S1..S6 + Offset row, columns Fx..Mz
        body = rows[1:] if rows and rows[0] and rows[0][0] == "" else rows
        coeffs = [[float(v) for v in row[1:7]] for row in body[:6]]
        offsets = [float(v) for v in body[6][1:7]]
        with self._force_lock:
            self._coeffs = coeffs
            self._offsets = offsets

    def save_coefficients(self) -> None:
        self.COEFFS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with self._force_lock:
            coeffs = [row[:] for row in self._coeffs]
            offsets = self._offsets[:]
        with self.COEFFS_PATH.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["", "Fx", "Fy", "Fz", "Mx", "My", "Mz"])
            for i, row in enumerate(coeffs):
                writer.writerow([f"S{i + 1}", *row])
            writer.writerow(["Offset", *offsets])

    def tare(self) -> None:
        with self._force_lock:
            self._tare_offsets = self._last_raw_values[:]

    def _make_calculations(self, timestamp_us: int) -> None:
        sensors = [
            self.tenso_data["ch1_tso1"],
            self.tenso_data["ch2_tso1"],
            self.tenso_data["ch3_tso1"],
            self.tenso_data["ch1_tso2"],
            self.tenso_data["ch2_tso2"],
            self.tenso_data["ch3_tso2"],
        ]
        coeffs, offsets = self._coeffs, self._offsets
        raw = [
            sum(sensors[i] * coeffs[i][j] for i in range(6)) + offsets[j]
            for j in range(6)
        ]
        self._last_raw_values = raw
        values = [raw[j] - self._tare_offsets[j] for j in range(6)]

        if self._csv_due(timestamp_us):
            self._csv.write_row([timestamp_us // 1000, *values])
        now = time.perf_counter()
        if now >= self._next_gui_t:
            self.SCALE_DATA.emit({"x": values[0], "y": values[1], "z": values[2],
                                  "mx": values[3], "my": values[4], "mz": values[5]})
            self._next_gui_t = now + self._GUI_EMIT_PERIOD_S

    def _emit_read_data(self, data) -> None:
        self.POS_DATA.emit(data[0])
        self.STATUS_DATA.emit(data[1])

    def home_scale(self):
        super().home_driver(18)

    def set_pitch_yaw_roll(self, pitch: float, yaw: float, roll: float) -> None:
        self._active_sinusoid = None
        self._set_sinusoid_run(False)
        self._set_scale_mode(0)
        self.set_pitch(pitch)
        self.set_yaw(yaw)
        self.set_roll(roll)
        self.start_driver()

    def set_yaw(self, yaw: float):
        self._write_element(2, yaw)

    def set_pitch(self, pitch: float):
        self._write_element(6, pitch)

    def set_roll(self, roll: float):
        self._write_element(10, roll)

    def set_sinusoid(
        self,
        enabled: bool,
        amplitude: float = 0.0,
        frequency: float = 0.0,
        offset: float = 0.0,
        axis: str = "pitch",
    ) -> None:
        spec = self._SINUSOID_AXES.get(axis)
        if spec is None:
            return
        if not enabled:
            if self._active_sinusoid not in (None, axis):
                return
            self._set_sinusoid_run(False)
            self._set_scale_mode(0)
            self._active_sinusoid = None
            return
        self._write_element(spec["amplitude"], float(amplitude))
        self._write_element(spec["frequency"], float(frequency))
        self._write_element(spec["offset"], float(offset))
        self._set_scale_mode(spec["mode"])
        self._set_sinusoid_run(True)
        self._active_sinusoid = axis

    def _set_scale_mode(self, mode: int) -> None:
        self._write_plc_int(self.write_nb, self._SCALE_MODE_BYTE, int(mode))

    def _set_sinusoid_run(self, enabled: bool) -> None:
        self._write_plc_data(self.write_nb, self._SINUSOID_RUN_BYTE, 1, b'\x01' if enabled else b'\x00')

    def close_device(self) -> None:
        for scanner in self.tenso_scanners:
            scanner.close_device()
            scanner.wait(3000)
        self.stop_csv_logging()
        super().close_device()
