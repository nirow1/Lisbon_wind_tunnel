import threading
import time
from struct import unpack

from PySide6.QtCore import Signal

from Device_controllers.fjtech_socket_controller import SocketDeviceController


class TlaskanController(SocketDeviceController):
    PRESSURE_DATA = Signal(list)
    DEVICE_CONNECTED = Signal(bool)

    SENSOR_COUNT = 12
    HEADER_LEN = 22
    PAYLOAD_LEN = 72
    TRAILER_LEN = 8  # \r\n\r\nOK\r\n
    FRAME_LEN = HEADER_LEN + PAYLOAD_LEN + TRAILER_LEN  # 102
    FRAME_PREFIX = b"AT+RAM_RW=6,72,BIN,?\r\n"
    FRAME_TRAILER = b"\r\n\r\nOK\r\n"
    PRESSURE_SCALE = 249.089
    STRUCT_FMT = "=" + "BfB" * SENSOR_COUNT

    CSV_HZ_MIN = 1
    CSV_HZ_MAX = 50
    DEFAULT_CSV_HZ = 25
    _GUI_EMIT_PERIOD_S = 0.1

    _csv_basename = "tlaskan_data"
    _csv_delimiter = ";"
    _csv_header = ["Timestamp_ms"] + [f"S{i}_Press" for i in range(1, SENSOR_COUNT + 1)]

    def __init__(self, ip="192.168.10.98"):
        super().__init__(ip)
        self._tare_offsets = [0.0] * self.SENSOR_COUNT
        self._last_raw_pressures = [0.0] * self.SENSOR_COUNT
        self.processed_pressure = []
        self._running = False
        self._data_lock = threading.Lock()
        self._csv_period_s = 1.0 / self.DEFAULT_CSV_HZ
        self._next_csv_t = 0.0
        self._next_gui_t = 0.0
        self._frame_received = threading.Event()

    def set_csv_save_frequency(self, hz: int) -> None:
        hz = max(self.CSV_HZ_MIN, min(self.CSV_HZ_MAX, int(hz)))
        self._csv_period_s = 1.0 / hz

    def run(self):
        self._running = True
        self._connect_to_tlaskan()

    def _connect_to_tlaskan(self):
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            if not self._running:
                return
            print(f"[Tlaskan {self.ip}] Connect attempt {attempt}/{max_attempts}...")
            if self._connect_socket(timeout=2.0):
                print(f"[Tlaskan {self.ip}] Connected")
                self.DEVICE_CONNECTED.emit(True)
                self._sock.send(b"AT+RAM_RW=5,1\x0d\x0a")
                self._sock.send(b"\x01")
                self._drain_rx()
                self._sock.settimeout(1.0)
                self._start_communication()
                return
            print(f"[Tlaskan {self.ip}] Connect attempt {attempt}/{max_attempts} failed")
            if attempt < max_attempts:
                time.sleep(2)
        self._running = False
        print(f"[Tlaskan {self.ip}] Giving up after {max_attempts} attempts — thread closing")
        self.DEVICE_CONNECTED.emit(False)

    def _drain_rx(self) -> None:
        """Discard whatever is already in the socket (enable handshake leftovers)."""
        prev = self._sock.gettimeout()
        self._sock.settimeout(0.05)
        try:
            while True:
                chunk = self._sock.recv(4096)
                if not chunk:
                    break
        except TimeoutError:
            pass
        except OSError:
            pass
        finally:
            self._sock.settimeout(prev if prev is not None else 1.0)

    def _start_communication(self):
        self._worker_thread = threading.Thread(target=self._send_measure_request, daemon=True)
        self._worker_thread.start()
        self._receive_pressure_data()

    def _mark_disconnected(self):
        """Emit once when the socket is no longer usable (peer gone / I/O failed)."""
        if not self.connected:
            return
        self.connected = False
        self._frame_received.set()  # unblock sender if waiting
        self.DEVICE_CONNECTED.emit(False)

    def _send_measure_request(self):
        """One AT request → wait for one OK frame, paced to the CSV period."""
        cmd = f"AT+RAM_RW=6,{self.PAYLOAD_LEN},BIN,?\r\n".encode("ascii")
        next_t = time.perf_counter()
        while self.connected:
            self._frame_received.clear()
            try:
                self._sock.send(cmd)
            except OSError:
                self._mark_disconnected()
                break
            # Wait for the matching reply so commands don't queue up on the device.
            self._frame_received.wait(timeout=1.0)
            next_t += self._csv_period_s
            delay = next_t - time.perf_counter()
            if delay > 0:
                time.sleep(delay)
            else:
                next_t = time.perf_counter()

    def _parse_pressure_payload(self, payload: bytes) -> list[float]:
        """Unpack BIN payload into scaled pressures."""
        values = unpack(self.STRUCT_FMT, payload)
        pressures = []
        for i in range(self.SENSOR_COUNT):
            base = i * 3
            pressures.append(float(values[base + 1]) * self.PRESSURE_SCALE)
        return pressures

    def _receive_pressure_data(self):
        """Accumulate TCP bytes; peel fixed 102-byte frames (prefix + BIN + OK)."""
        self._next_csv_t = 0.0
        self._next_gui_t = 0.0
        buf = bytearray()
        while self.connected:
            try:
                chunk = self._sock.recv(1024)
                if not chunk:
                    self._mark_disconnected()
                    break
                buf.extend(chunk)

                while True:
                    start = buf.find(self.FRAME_PREFIX)
                    if start < 0:
                        keep = len(self.FRAME_PREFIX) - 1
                        if len(buf) > keep:
                            del buf[:-keep]
                        break
                    if start > 0:
                        del buf[:start]
                    if len(buf) < self.FRAME_LEN:
                        break

                    trailer = bytes(buf[self.HEADER_LEN + self.PAYLOAD_LEN : self.FRAME_LEN])
                    if trailer != self.FRAME_TRAILER:
                        # False sync inside binary — drop one byte and resync.
                        del buf[0]
                        continue

                    payload = bytes(buf[self.HEADER_LEN : self.HEADER_LEN + self.PAYLOAD_LEN])
                    del buf[: self.FRAME_LEN]
                    self._frame_received.set()

                    pressures = self._parse_pressure_payload(payload)
                    with self._data_lock:
                        self._last_raw_pressures = [round(p, 3) for p in pressures]
                        self.processed_pressure = [
                            self._last_raw_pressures[i] - self._tare_offsets[i]
                            for i in range(len(pressures))
                        ]
                        processed = list(self.processed_pressure)

                    now = time.perf_counter()
                    if now >= self._next_csv_t:
                        timestamp_ms = int(time.time() * 1000)
                        self._write_csv_row([timestamp_ms, *processed])
                        self._next_csv_t = now + self._csv_period_s
                    if now >= self._next_gui_t:
                        self.PRESSURE_DATA.emit(processed)
                        self._next_gui_t = now + self._GUI_EMIT_PERIOD_S
            except TimeoutError:
                continue
            except OSError:
                self._mark_disconnected()
                break
        buf.clear()

    def _on_disconnect(self):
        self._set_ram_register_blind(5, 0)

    def disconnect(self):
        was_connected = self.connected
        self._running = False
        super().disconnect()
        if was_connected:
            self.DEVICE_CONNECTED.emit(False)
        self.wait(3000)

    def tare(self):
        with self._data_lock:
            if not self.connected or not self.processed_pressure:
                return
            self._tare_offsets = self._last_raw_pressures[:]
            self.processed_pressure = [0.0] * len(self._tare_offsets)
            processed = list(self.processed_pressure)
        self.PRESSURE_DATA.emit(processed)


if __name__ == "__main__":
    tls = TlaskanController()
    try:
        tls.run()
    except KeyboardInterrupt:
        print("\nStopping TLASKAN...")
    finally:
        tls.disconnect()
        print("TLASKAN connection closed.")
