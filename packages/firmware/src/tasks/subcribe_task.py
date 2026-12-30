import asyncio
import gc
import json
import time

from lib.async_websocket_client import AsyncWebsocketClient
from lib.config import Config
from lib.i18n import translate as _t
from lib.logger import Logger
from lib.picozero import pico_led
from lib.singleton import Singleton
from modules.st7735 import ST7735
from modules.steppers import Steppers
from services.drop import Drop
from services.sync_schedule import SyncSchedule
from tasks.display_task import DisplayTask


class SubcribeTask(Singleton):
    MESSAGES = {  # noqa: RUF012
        "led": "dialog_action_led",
        "toggle_box": "dialog_action_toggle_box",
        "toggle_discard": "dialog_action_toggle_discard",
        "sync_info": "dialog_action_sync_info",
        "sync_schedule": "dialog_action_sync_schedule",
        "drop": "dialog_action_drop",
    }

    def __init__(self) -> None:
        super().__init__()

        self._logger = Logger("Subcribe")
        self._config = Config()
        self._display = DisplayTask()
        self._steppers = Steppers()

        self._ws: AsyncWebsocketClient | None = None
        self._connected_once = False
        self._http_in_progress = False
        self._heartbeat_task = None
        self._pong_received = False

        self._url = (
            self._config.api.get("url", "").replace("https", "wss")
            + "/ws?topic="
            + self._config.device.get("id", "")
        )

        self._pending_emits: list[dict] = []
        self._heartbeat_task: asyncio.Task | None = None

    async def execute(self) -> None:
        self._logger.info("Subcribe processor task started after 3 seconds.")
        await asyncio.sleep(1)

        while True:
            client = None
            connecting = True

            while self._http_in_progress:
                await asyncio.sleep_ms(100)

            if self._connected_once:
                self._logger.info("Reconnecting in 3 seconds...")
                self._set_status(_t("lcd_reconnecting_ws"))
            else:
                self._logger.info("Connecting to WebSocket...")
                self._set_status(_t("lcd_connecting_ws"))

            try:
                gc.collect()

                client = AsyncWebsocketClient(10)
                self._ws = client

                await client.handshake(self._url)
                connecting = False

                if self._connected_once:
                    self._logger.info("WebSocket reconnected")
                    self._set_status(_t("lcd_reconnected_ws"))
                else:
                    self._logger.info("WebSocket connected")
                    self._set_status(_t("lcd_connected_ws"))

                self._connected_once = True
                await self._flush_pending_emits()
                self._heartbeat_task = asyncio.create_task(self._heartbeat(client))

                while await client.open():
                    if self._http_in_progress:
                        break

                    message = await client.recv()
                    if message is None:
                        break

                    if isinstance(message, bytearray):
                        message = message.decode("utf-8")

                    await self._on_message(message)
                    gc.collect()

            except Exception as e:
                if self._http_in_progress:
                    self._logger.info(f"WebSocket paused for HTTP: {e}")
                elif connecting:
                    self._logger.error(f"WebSocket connect failed: {e}")
                    self._set_status(_t("lcd_ws_failed"), self._display._lcd.RED)
                else:
                    self._logger.error(f"WebSocket error: {e}")
                    self._set_status(_t("lcd_ws_lost"), self._display._lcd.RED)

            finally:
                if self._heartbeat_task is not None:
                    self._heartbeat_task.cancel()
                    self._heartbeat_task = None

                if not self._http_in_progress:
                    if self._ws is client:
                        self._ws = None

                    if client is not None:
                        try:
                            await client.close()
                        except:
                            pass

                del client
                gc.collect()

            if self._http_in_progress:
                while self._http_in_progress:
                    await asyncio.sleep_ms(100)
            else:
                await asyncio.sleep(3)

    async def run_http(self, service, *args):
        if self._http_in_progress:
            raise RuntimeError("Another HTTP operation is already in progress")

        client = self._ws
        if client is None:
            return await service.execute(*args)

        self._http_in_progress = True
        self._ws = None

        try:
            await client.close()
            gc.collect()

            return await service.execute(*args)
        finally:
            gc.collect()

            self._logger.info("HTTP operation completed")
            self._http_in_progress = False

    async def _on_message(self, msg: str) -> None:
        try:
            command = json.loads(msg)

            if not isinstance(command, dict):
                return

            action = command.get("action")
            if action == "pong":
                self._pong_received = True
                return

            self._logger.info(f"Received action: {action}")
            if action not in self.MESSAGES:
                return

            self._show_info_dialog(_t(self.MESSAGES[action]), action != "drop")
            emit_key = {
                "toggle_box": "emit_toggle_box_received",
                "toggle_discard": "emit_toggle_discard_received",
            }.get(action, self.MESSAGES[action])
            await self._emit({"type": "info", "content": _t(emit_key)})

            if action == "led":
                value = int(command.get("payload", "0"))
                pico_led.value = value

                msg = _t("dialog_led_on" if value else "dialog_led_off")
                self._show_result_dialog(True, msg)
                await self._emit({"type": "success", "content": msg})

            if action == "toggle_box":
                await self._emit(
                    {
                        "type": "info",
                        "content": _t("emit_toggle_box_received"),
                    }
                )
                is_open = self._steppers.get_angle("drawer") >= 60
                if is_open:
                    self._steppers.close("drawer")
                else:
                    self._steppers.open("drawer")

                dialog_msg = _t("dialog_box_close" if is_open else "dialog_box_open")
                emit_msg = _t("emit_box_close" if is_open else "emit_box_open")
                self._show_result_dialog(True, dialog_msg)
                await self._emit({"type": "success", "content": emit_msg})

            if action == "toggle_discard":
                await self._emit(
                    {
                        "type": "info",
                        "content": _t("emit_toggle_discard_received"),
                    }
                )
                is_open = self._steppers.get_angle("discard") >= 300
                if is_open:
                    self._steppers.close("discard")
                else:
                    self._steppers.open("discard")

                dialog_msg = _t(
                    "dialog_discard_close" if is_open else "dialog_discard_open"
                )
                emit_msg = _t("emit_discard_close" if is_open else "emit_discard_open")
                self._show_result_dialog(True, dialog_msg)
                await self._emit({"type": "success", "content": emit_msg})

            elif action == "sync_info":
                await self._emit(
                    {
                        "type": "info",
                        "content": _t("emit_sync_info_received"),
                    }
                )

                payload = command.get("payload", {})
                name = payload.get("name", "")
                position = payload.get("position", "")

                if not name or not position:
                    self._show_result_dialog(False, _t("dialog_invalid_device_info"))
                    return await self._emit(
                        {
                            "type": "error",
                            "content": _t("emit_sync_info_failed"),
                        }
                    )

                self._config.update(
                    "device",
                    {"name": name, "position": position},
                )

                self._show_result_dialog(True, _t("dialog_sync_info_success"))
                await self._emit(
                    {
                        "type": "success",
                        "content": _t("emit_sync_info_success"),
                    }
                )

            elif action == "sync_schedule":
                await self._emit(
                    {
                        "type": "info",
                        "content": _t("emit_sync_schedule_received"),
                    }
                )

                if await self.run_http(SyncSchedule()):
                    self._logger.info("Schedule synced!")
                    self._show_result_dialog(True, _t("dialog_sync_success"))
                    await self._emit(
                        {
                            "type": "success",
                            "content": _t("emit_sync_schedule_success"),
                        }
                    )
                else:
                    self._logger.error("Schedule sync failed!")
                    self._show_result_dialog(False, _t("dialog_sync_failed"))
                    await self._emit(
                        {
                            "type": "error",
                            "content": _t("emit_sync_schedule_failed"),
                        }
                    )

            elif action == "drop":
                await self._emit(
                    {
                        "type": "info",
                        "content": _t("emit_drop_received"),
                    }
                )

                raw_items = command.get("payload", [])
                if not isinstance(raw_items, list):
                    raise ValueError("Drop payload must be a list")

                items = [
                    item
                    for item in raw_items
                    if isinstance(item, dict) and item.get("slot")
                ]

                self._show_drop_items(items)

                await asyncio.sleep_ms(500)

                if await self.run_http(Drop(), items):
                    self._logger.info("Drop success!")
                    self._show_result_dialog(True, _t("dialog_drop_success"))
                    await self._emit(
                        {
                            "type": "success",
                            "content": _t("emit_drop_success"),
                        }
                    )
                else:
                    self._logger.error("Drop failed!")
                    self._show_result_dialog(False, _t("dialog_drop_failed"))
                    await self._emit(
                        {
                            "type": "error",
                            "content": _t("emit_drop_failed"),
                        }
                    )

        except Exception as e:
            self._logger.error(f"Command {action} failed: {e}")

            if action in self.MESSAGES:
                self._show_result_dialog(False, _t("dialog_operation_failed"))

                try:
                    await self._emit(
                        {
                            "type": "error",
                            "content": f"Command failed: {action}",
                        }
                    )
                except Exception:
                    pass

        finally:
            gc.collect()

    async def _emit(self, payload: dict) -> None:
        client = self._ws

        if client is not None:
            try:
                await client.send(json.dumps({"action": "message", "payload": payload}))
                return
            except Exception as e:
                self._logger.error(f"Emit failed: {e}")

        self._pending_emits.append(payload)

    async def _flush_pending_emits(self) -> None:
        while self._pending_emits and self._ws is not None:
            payload = self._pending_emits[0]
            try:
                await self._emit(payload)
                self._pending_emits.pop(0)
            except Exception as e:
                self._logger.error(f"Flush emit failed: {e}")
                break

    def _set_status(self, status: str, color: int | None = None) -> None:
        self._status_id = getattr(self, "_status_id", 0) + 1

        lcd = self._display._lcd
        lcd.fill_rect(pos=(0, 120), size=(160, 8), color=lcd.BLACK)
        lcd.text(
            pos=(0, 120),
            text=status,
            color=color if color is not None else lcd.WHITE,
            center=True,
        )

        if status in (_t("lcd_connected_ws"), _t("lcd_reconnected_ws")):
            asyncio.create_task(self._clear_status(self._status_id))

    async def _clear_status(self, status_id: int) -> None:
        await asyncio.sleep(5)

        if self._status_id != status_id:
            return

        lcd = self._display._lcd
        lcd.fill_rect(pos=(0, 120), size=(160, 8), color=lcd.BLACK)

    def _show_info_dialog(self, message: str, center_y: bool = False) -> None:
        self._display.show_dialog("info")
        self._display._lcd.text(
            pos=(0, center_y and 56 or 32),
            text=message,
            color=ST7735.WHITE,
            center=True,
        )

    def _show_result_dialog(self, success: bool, message: str) -> None:
        level = "success" if success else "error"
        self._display.show_dialog(level, timeout=3)

        self._display._lcd.text(
            pos=(0, 56),
            text=message,
            color=ST7735.WHITE,
            center=True,
        )

    def _show_drop_items(self, items: list) -> None:
        self._display.show_dialog("info")
        self._display._lcd.text(
            pos=(0, 30),
            text=_t("dialog_drop"),
            color=ST7735.WHITE,
            center=True,
        )

        self._display.render_items(items, start_y=45, max_items=6)

    async def _heartbeat(self, client: AsyncWebsocketClient) -> None:
        try:
            while await client.open() and not self._http_in_progress:
                await asyncio.sleep(15)

                if not await client.open() or self._http_in_progress:
                    break

                try:
                    self._pong_received = False
                    await client.send(json.dumps({"action": "ping"}))

                    start_ms = time.ticks_ms()
                    while (
                        await client.open()
                        and not self._http_in_progress
                        and not self._pong_received
                        and time.ticks_diff(time.ticks_ms(), start_ms) < 5000
                    ):
                        await asyncio.sleep_ms(100)

                    if not self._pong_received:
                        raise Exception("WebSocket Pong timeout")

                except Exception as e:
                    self._logger.error(f"WebSocket software ping failed: {e}")
                    await client.close()
                    break

        except asyncio.CancelledError:
            pass
