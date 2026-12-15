import struct
import threading
import time
from typing import Callable

from Device_controllers.fjtech_socket_controller import SocketDeviceController


class TensoScannerController(SocketDeviceController):
    DEFAULT_PUBLISH_HZ = 100
    PUBLISH_HZ_MIN = 1
    PUBLISH_HZ_MAX = 200
    # Max-speed mode sends one frame of 20 samples about every 50 ms.
    # Each sample's first word is a device clock in microseconds (~2495 per sample).
    _SAMPLE_DT_US = 2495

    def __init__(self, ip="192.168.10.96"):
        super().__init__(ip)
        self._rx_buffer = bytearray()
        self._sample_callback: Callable[[list, int], None] | None = None
        self._publish_hz = self.DEFAULT_PUBLISH_HZ
        self._sample_dt_us = self._SAMPLE_DT_US
        self._dt_seen: list[int] = []
        self._last_tick: int | None = None
        self._clock_us = 0
        self._last_publish_us: int | None = None

    def set_sample_callback(self, callback: Callable[[list, int], None] | None) -> None:
        self._sample_callback = callback

    def set_publish_hz(self, hz: int) -> None:
        hz = max(self.PUBLISH_HZ_MIN, min(self.PUBLISH_HZ_MAX, int(hz)))
        self._publish_hz = hz
        self._last_publish_us = None

    def _reset_sample_clock(self) -> None:
        self._dt_seen = []
        self._sample_dt_us = self._SAMPLE_DT_US
        self._last_tick = None
        self._clock_us = 0
        self._last_publish_us = None

    def _note_tick(self, tick: int) -> int:
        """Map the device clock onto a microsecond timestamp that keeps sample spacing."""
        tick &= 0xFFFFFFFF
        if self._last_tick is None:
            self._last_tick = tick
            self._clock_us = int(time.time() * 1_000_000)
            return self._clock_us
        dt = (tick - self._last_tick) & 0xFFFFFFFF
        self._last_tick = tick
        if 0 < dt <= 2_000_000:
            self._clock_us += dt
            if 500 <= dt <= 10_000 and len(self._dt_seen) < 32:
                self._dt_seen.append(dt)
                if len(self._dt_seen) == 32:
                    ordered = sorted(self._dt_seen)
                    self._sample_dt_us = ordered[len(ordered) // 2]
        else:
            self._clock_us = int(time.time() * 1_000_000)
        return self._clock_us

    def _publish_due(self, timestamp_us: int) -> bool:
        # Wall-clock checks collapse a whole frame to one sample, because the
        # 20 samples are unpacked in a few microseconds. Step the device clock instead.
        if self._last_publish_us is None:
            self._last_publish_us = timestamp_us
            return True
        period_us = int(round(1_000_000 / self._publish_hz))
        elapsed = timestamp_us - self._last_publish_us
        if elapsed + self._sample_dt_us // 2 >= period_us:
            self._last_publish_us = timestamp_us
            return True
        return False

    def run(self):
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            if self._connect():
                self._start_streaming()
                self._join_worker_thread(timeout=None)
                return
            if attempt < max_attempts:
                time.sleep(2)
        self.connected = False

    def _connect(self):
        if not self._connect_socket(timeout=2.0):
            return False
        self._rx_buffer.clear()
        # Previous sessions may leave the device streaming; stop and clear the socket.
        self._set_ram_register_blind(8, 0)   # mode = disable
        self._set_ram_register_blind(18, 0)  # stream enable = off
        self._drain_socket()
        return True

    def _drain_socket(self):
        if self._sock is None:
            return
        self._rx_buffer.clear()
        prev_timeout = self._sock.gettimeout()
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
            self._sock.settimeout(prev_timeout if prev_timeout is not None else 2.0)

    def _start_streaming(self):
        try:
            # Complete both AT writes before the reader thread touches the socket.
            # send_ram_write keeps any trailing 0xAA payload in _rx_buffer.
            self.send_ram_write(18, 1)  # stream enable
            self.send_ram_write(8, 1)   # mode = max speed
            self._worker_thread = threading.Thread(target=self._receive_stream, daemon=True)
            self._worker_thread.start()
        except Exception:
            pass

    def _recv_at_response(self, token: bytes, max_bytes: int = 4096) -> bytes:
        """Read until an AT token appears; keep any trailing binary in _rx_buffer."""
        buf = bytearray()
        while token not in buf:
            if self._rx_buffer:
                buf.extend(self._rx_buffer)
                self._rx_buffer.clear()
                if token in buf:
                    break
            chunk = self._sock.recv(1024)
            if not chunk:
                raise ConnectionError("Socket closed while waiting for AT response")
            buf.extend(chunk)
            if len(buf) >= max_bytes and token not in buf:
                raise RuntimeError(
                    f"AT token {token!r} not found; got {bytes(buf[:32])!r}..."
                )

        start = buf.find(token)
        nl = buf.find(b"\n", start)
        end = nl + 1 if nl != -1 else start + len(token)
        self._rx_buffer.extend(buf[end:])
        return bytes(buf[:end])

    def send_ram_write(self, reg, value):
        cmd = f"AT+RAM_RW={reg},1\r\n"
        self._sock.sendall(cmd.encode("ascii"))
        self._recv_at_response(b"Waiting")
        self._sock.sendall(bytes([value]))
        self._recv_at_response(b"OK")

    def _recv_exact(self, size):
        data = bytearray()
        while len(data) < size:
            need = size - len(data)
            if self._rx_buffer:
                take = min(need, len(self._rx_buffer))
                data.extend(self._rx_buffer[:take])
                del self._rx_buffer[:take]
                continue
            chunk = self._sock.recv(need)
            if not chunk:
                raise ConnectionError("Socket closed while reading")
            data.extend(chunk)
        return data

    def _sync_header(self):
        header_bytes = self._recv_exact(2)
        while header_bytes != b"\xAA\xAA":
            header_bytes = header_bytes[1:] + self._recv_exact(1)
        return header_bytes

    @staticmethod
    def _channels_from_sample(unpacked_sample, active_mask):
        channels = [None, None, None, None]
        val_idx = 1
        for i in range(4):
            if active_mask & (1 << i):
                channels[i] = unpacked_sample[val_idx]
                val_idx += 1
        return channels

    def _receive_stream(self):
        header_format = "<HIHB"
        header_size = struct.calcsize(header_format)
        self._reset_sample_clock()

        while self.connected:
            try:
                full_header = self._sync_header() + self._recv_exact(header_size - 2)
                _, _, active_mask, sample_count = struct.unpack(header_format, full_header)

                num_active = (active_mask & 0xF).bit_count()
                sample_size = 4 + num_active * 4
                payload = self._recv_exact(sample_count * sample_size)

                sample_format = "<I" + ("I" * num_active)
                offset = 0
                for _ in range(sample_count):
                    unpacked = struct.unpack(sample_format, payload[offset: offset + sample_size])
                    timestamp_us = self._note_tick(unpacked[0])
                    channels = self._channels_from_sample(unpacked, active_mask)
                    if self._publish_due(timestamp_us):
                        callback = self._sample_callback
                        if callback is not None:
                            callback(channels[:3], timestamp_us)

                    offset += sample_size

            except TimeoutError:
                continue
            except Exception:
                return

    def _on_disconnect(self):
        self._set_ram_register_blind(8, 0)   # mode = disable
        self._set_ram_register_blind(18, 0)  # stream enable = off

    def close_device(self):
        super().close_device()
        self._rx_buffer.clear()


if __name__ == "__main__":
    controller = TensoScannerController()
    try:
        controller.start()
        input("\nStreaming... Press ENTER to stop.\n")
    except KeyboardInterrupt:
        print("\nStopping tenzoscan...")
    finally:
        controller.close_device()
        controller.wait(3000)
