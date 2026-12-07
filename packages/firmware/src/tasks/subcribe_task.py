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

try:
    from services.drop import Item
except Exception:
    pass


class SubcribeTask(Singleton):
    def __init__(self) -> None:
        """Initialize the subscription task and its API and notification services."""
        super().__init__()

        self._logger = Logger("Subcribe")
        self._ws: AsyncWebsocketClient | None = None

        self._config = Config()

        self._url = (
            self._config.api.get("url", "").replace("https", "wss")
            + "/ws?topic="
            + self._config.device.get("id", "")
        )

    async def execute(self) -> None:
        """Start listening for device subscription messages.

        Subscribes to the device endpoint and registers the message handler.
        Automatically reconnects after connection loss using the configured
        reconnection interval, retry delay, and timeout.
        """
        self._logger.info("Subcribe processor task started after 5s.")
        await asyncio.sleep(5)

        while True:
            client = None

            try:
                gc.collect()

                client = AsyncWebsocketClient(10)
                self._ws = client

                self._logger.info("Connecting WebSocket...")
                await client.handshake(self._url)
                self._logger.info("WebSocket connected!")

                while await client.open():
                    message = await client.recv()
                    if message is None:
                        break

                    if isinstance(message, bytearray):
                        message = message.decode("utf-8")

                    await self._on_message(message)
                    gc.collect()

            except Exception as e:
                self._logger.error(f"WebSocket error: {e}")

            finally:
                self._ws = None

                if client is not None:
                    try:
                        await client.close()
                    except Exception:
                        pass

                del client
                gc.collect()

            self._logger.info("Reconnecting in 3 seconds...")
            await asyncio.sleep(3)

    async def _on_message(self, msg: str) -> None:
        """Process an incoming subscription message.

        Parses the JSON message and dispatches the requested action. Supported
        actions include controlling the LED, synchronizing device information,
        synchronizing schedules, and executing drop operations.

        Emits notifications to report operation progress and results. Invalid
        messages or processing errors are caught, and garbage collection is
        performed after message handling.

        Args:
            msg: The incoming message encoded as a JSON string.
        """
        command: dict | None = None

        try:
            gc.collect()
            command = json.loads(msg)
            if command is None:
                return

            action = command.get("action")
            self._logger.info(f"Received action: {action}")

            if action == "led":
                payload = command.get("payload", "0")
                value = int(payload)
                pico_led.value = value

                content = f"Led: {'ON' if value else 'OFF'}"
                self._logger.info(content)
                await self._emit({"type": "success", "content": content})

            if action == "sync_info":
                await self._emit(
                    {"type": "info", "content": _t("emit_sync_info_received")}
                )

                payload = command.get("payload", {})
                name = payload.get("name", "")
                position = payload.get("position", "")
                if not name or not position:
                    return

                self._config.update("device", {"name": name, "position": position})
                self._logger.info("Info synced!")
                await self._emit(
                    {"type": "success", "content": _t("emit_sync_info_success")}
                )

                DisplayTask().layout()

            if action == "sync_schedule":
                await self._emit(
                    {"type": "info", "content": _t("emit_sync_schedule_received")}
                )

                await asyncio.sleep_ms(500)
                if await SyncSchedule().execute():
                    self._logger.info("Schedule synced!")
                    await self._emit(
                        {"type": "success", "content": _t("emit_sync_schedule_success")}
                    )
                else:
                    self._logger.error("Schedule sync failed!")
                    await self._emit(
                        {"type": "error", "content": _t("emit_sync_schedule_failed")}
                    )

            if action == "drop":
                await self._emit({"type": "info", "content": _t("emit_drop_received")})

                raw_items = command.get("payload", [])
                if not isinstance(raw_items, list):
                    raise ValueError("Drop payload must be a list")

                items: list[Item] = (  # pyright: ignore[reportAssignmentType]
                    item
                    for item in raw_items
                    if isinstance(item, dict) and item.get("slot")
                )

                await asyncio.sleep_ms(500)
                if await Drop().execute(items):
                    self._logger.info("Drop success!")
                    await self._emit(
                        {"type": "success", "content": _t("emit_drop_success")}
                    )
                else:
                    self._logger.error("Drop failed!")
                    await self._emit(
                        {"type": "error", "content": _t("emit_drop_failed")}
                    )

        finally:
            if command is not None:
                del command

            gc.collect()

    async def _emit(self, payload: dict) -> None:
        client = self._ws
        if client is None:
            return

        try:
            msg = json.dumps(payload)
            await client.send(msg)
        finally:
            del client
