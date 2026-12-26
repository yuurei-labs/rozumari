import json
import time

import network

from lib.config import Config
from lib.i18n import translate as _t
from lib.singleton import Singleton

try:
    from collections.abc import Callable
except:
    pass


class BleService(Singleton):
    def __init__(self, handle_send: "Callable[[str], None]") -> None:
        super().__init__()
        self._handle_send = handle_send

        self._config = Config()

    def execute(self, msg: str) -> None:
        try:
            if msg == "ping":
                self._handle_send("pong")

            if msg.startswith("wifi"):
                self._send_notify("info", _t("ble_wifi_received"))
                _, ssid, password = msg.split(".")
                if self._test_wifi(ssid, password):
                    self._config.update("wifi", {"ssid": ssid, "password": password})
                    self._send_notify("success", _t("ble_wifi_success"))
                else:
                    self._send_notify("error", _t("ble_wifi_failed", ssid=ssid))

            elif msg.startswith("general"):
                self._send_notify("info", _t("ble_general_received"))
                _, timezone, sync_time, language = msg.split(".")

                self._config.update(
                    "general",
                    {
                        "timezone": int(timezone),
                        "syncTime": sync_time,
                        "language": language,
                    },
                )
                self._send_notify("success", _t("ble_general_saved"))

            elif msg.startswith("timeout"):
                self._send_notify("info", _t("ble_timeout_received"))
                _, drop, open, close = msg.split(".")
                self._config.update(
                    "timeout",
                    {"drop": int(drop), "open": int(open), "close": int(close)},
                )
                self._send_notify("success", _t("ble_timeout_saved"))

        except Exception as e:
            self._handle_send(_t("ble_config_error", error=str(e)))

    def _send_notify(self, msg_type: str, content: str) -> None:
        payload = json.dumps({"type": msg_type, "content": content})
        self._handle_send(payload)

    def _test_wifi(self, ssid: str, password: str, timeout_s: int = 10) -> bool:
        wlan = network.WLAN(network.STA_IF)
        wlan.active(True)

        if wlan.isconnected():
            wlan.disconnect()
            time.sleep_ms(200)

        wlan.connect(ssid, password)
        start_ms = time.ticks_ms()
        timeout_ms = timeout_s * 1000

        while time.ticks_diff(time.ticks_ms(), start_ms) < timeout_ms:
            if wlan.isconnected():
                return True

            status = wlan.status()
            if status < 0:
                break

            time.sleep_ms(250)

        wlan.disconnect()
        return False
