import asyncio
import gc
import json

from lib.async_websocket_client import AsyncWebsocketClient
from lib.config import Config
from lib.i18n import translate as _t
from lib.logger import Logger
from lib.picozero import pico_led
from lib.singleton import Singleton
from services.drop import Drop
from services.sync_schedule import SyncSchedule
from tasks.display_task import DisplayTask


class SubcribeTask(Singleton):
    """Process realtime commands received through WebSocket."""

    def __init__(self) -> None:
        """Initialize the subscription task."""
        super().__init__()

        self._logger = Logger("Subcribe")
        self._config = Config()
        self._display = DisplayTask()

        self._ws: AsyncWebsocketClient | None = None
        self._connected_once = False

        self._url = (
            self._config.api.get("url", "").replace("https", "wss")
            + "/ws?topic="
            + self._config.device.get("id", "")
        )

    async def execute(self) -> None:
        """Connect to WebSocket and process incoming messages.

        Automatically reconnects when the connection is interrupted.
        """
        self._logger.info("Subcribe processor task started after 5 seconds.")
        await asyncio.sleep(5)

        while True:
            client = None
            connecting = True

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

                while await client.open():
                    message = await client.recv()
                    if message is None:
                        break

                    if isinstance(message, bytearray):
                        message = message.decode("utf-8")

                    await self._on_message(message)
                    gc.collect()

            except Exception as e:
                if connecting:
                    self._logger.error(f"WebSocket connect failed: {e}")
                    self._set_status(_t("lcd_ws_failed"), self._display._lcd.RED)
                else:
                    self._logger.error(f"WebSocket error: {e}")
                    self._set_status(_t("lcd_ws_lost"), self._display._lcd.RED)

            finally:
                self._ws = None

                if client is not None:
                    try:
                        await client.close()
                    except Exception:
                        pass

                del client
                gc.collect()

            await asyncio.sleep(3)

    async def _run_http(self, service, *args):
        """Execute an HTTP operation without an active WebSocket connection.

        Args:
            service: Service instance providing an execute method.
            *args: Arguments passed to the service.

        Returns:
            The result returned by the service.
        """
        client = self._ws

        if client is None:
            return await service.execute(*args)

        await client.close()
        self._ws = None
        gc.collect()

        try:
            return await service.execute(*args)
        finally:
            gc.collect()
            self._logger.info("Reconnecting WebSocket...")
            self._set_status(_t("lcd_reconnecting_ws"))

            try:
                await client.handshake(self._url)
                self._ws = client

                self._logger.info("WebSocket reconnected")
                self._set_status(_t("lcd_reconnected_ws"))
            except Exception as e:
                self._logger.error(f"WebSocket reconnect failed: {e}")
                self._set_status(_t("lcd_ws_failed"), self._display._lcd.RED)
                raise

    async def _on_message(self, msg: str) -> None:
        """Parse and execute an incoming WebSocket command.

        Args:
            msg: Incoming JSON message.
        """
        try:
            command = json.loads(msg)

            if not isinstance(command, dict):
                return

            action = command.get("action")
            self._logger.info(f"Received action: {action}")

            if action == "led":
                value = int(command.get("payload", "0"))
                pico_led.value = value

                await self._emit(
                    {
                        "type": "success",
                        "content": "Led: {}".format("ON" if value else "OFF"),
                    }
                )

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
                    return

                self._config.update(
                    "device",
                    {"name": name, "position": position},
                )

                self._display.layout()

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

                synced = await self._run_http(SyncSchedule())

                if synced:
                    self._logger.info("Schedule synced!")
                    await self._emit(
                        {
                            "type": "success",
                            "content": _t("emit_sync_schedule_success"),
                        }
                    )
                else:
                    self._logger.error("Schedule sync failed!")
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

                await asyncio.sleep_ms(500)

                success = await self._run_http(Drop(), items)

                if success:
                    self._logger.info("Drop success!")
                    await self._emit(
                        {
                            "type": "success",
                            "content": _t("emit_drop_success"),
                        }
                    )
                else:
                    self._logger.error("Drop failed!")
                    await self._emit(
                        {
                            "type": "error",
                            "content": _t("emit_drop_failed"),
                        }
                    )

        finally:
            gc.collect()

    async def _emit(self, payload: dict) -> None:
        """Send a notification through the active WebSocket.

        Args:
            payload: Notification data to serialize and send.
        """
        client = self._ws

        if client is not None:
            await client.send(json.dumps(payload))

    def _set_status(self, status: str, color: int | None = None) -> None:
        """Display a connection status on the bottom LCD row.

        Args:
            status: Status text to display.
            color: Text color. Defaults to white.
        """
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
        """Clear a temporary connection status after five seconds.

        Args:
            status_id: Identifier of the status to clear.
        """
        await asyncio.sleep(5)

        if self._status_id != status_id:
            return

        lcd = self._display._lcd
        lcd.fill_rect(pos=(0, 120), size=(160, 8), color=lcd.BLACK)
