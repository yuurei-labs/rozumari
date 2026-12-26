import asyncio
import time

from machine import Pin
from micropython import const

from lib.api import Api
from lib.config import Config
from lib.constants import (
    BUZZER,
    SENSOR_CHECK,
    SENSOR_DROP,
    SERVO00,
    SERVO01,
    SERVO10,
    SERVO11,
)
from lib.i18n import translate as _t
from lib.logger import Logger
from lib.picozero import Servo, Speaker
from lib.singleton import Singleton
from modules.button import Button
from modules.steppers import Steppers
from tasks.display_task import DisplayTask

try:
    from typing import Literal, TypedDict

    class Item(TypedDict):
        slot: str
        medicine: str
        quantity: int
        isRequired: bool
except Exception:
    pass

SERVO_SLOW_SPEED = const(0.56)
DROP_IRQ_TRIGGER = Pin.IRQ_FALLING


class Drop(Singleton):
    def __init__(self) -> None:
        super().__init__()
        if hasattr(self, "_servos"):
            return

        self._logger = Logger("Drop")
        self._config = Config()
        self._api = Api()
        self._display_task = DisplayTask()

        self._servos: dict[str, Servo] = {
            "0-0": Servo(SERVO00),
            "0-1": Servo(SERVO01),
            "1-0": Servo(SERVO10),
            "1-1": Servo(SERVO11),
        }
        self._steppers = Steppers()

        self._sensor_drop = Pin(SENSOR_DROP, Pin.IN, Pin.PULL_UP)
        self._sensor_check = Pin(SENSOR_CHECK, Pin.IN, Pin.PULL_UP)

        self._buzzer = Speaker(BUZZER)
        self._button = Button()

        self._count = 0
        self._last_drop_ms = 0
        self._check_detected = False
        self._last_check_ms = 0

        self.optional_failures: list[Item] = []
        self.required_failures: list[Item] = []
        self.taken_failures: list[Item] = []
        self._dispensed_items: list[Item] = []

        self._sensor_drop.irq(trigger=DROP_IRQ_TRIGGER, handler=self._on_pill_drop)

    async def execute(
        self, items: "list[Item]", schedule_id: str | None = None
    ) -> bool:
        self.optional_failures.clear()
        self.required_failures.clear()
        self.taken_failures.clear()
        self._dispensed_items.clear()

        drop_timeout = int(self._config.timeout.get("drop", 5))
        open_timeout = int(self._config.timeout.get("open", 10))
        close_timeout = int(self._config.timeout.get("close", 10))

        if self._steppers.get_angle("discard") >= 300:
            self._logger.info("Discard gate is open; closing it before dispensing.")
            self._steppers.close("discard")

        if self._steppers.get_angle("drawer") >= 60:
            self._logger.info("Drawer is open; closing it before dispensing.")
            self._steppers.close("drawer")

        for index, item in enumerate(items):
            slot = str(item.get("slot", ""))
            medicine = str(item.get("medicine", "Unknown"))
            quantity = int(item.get("quantity", 1))
            is_required = bool(item.get("isRequired", True))

            self._count = 0
            success = await self._dispense_slot(slot, quantity, drop_timeout)
            self._display_task.render_item_status(
                index,
                "success" if success else "failed",
            )

            if self._count > 0:
                self._dispensed_items.append(
                    {
                        "slot": slot,
                        "quantity": self._count,
                        "medicine": medicine,
                        "isRequired": is_required,
                    }
                )

            if not success:
                typed_item: Item = {
                    "slot": slot,
                    "quantity": quantity,
                    "medicine": medicine,
                    "isRequired": is_required,
                }
                if is_required:
                    self.required_failures.append(typed_item)
                    self._logger.error(
                        f"Drop failed for REQUIRED item at slot {slot} (qty: {quantity})!"
                    )
                else:
                    self.optional_failures.append(typed_item)
                    self._logger.warning(
                        f"Drop failed for OPTIONAL item at slot {slot} (qty: {quantity}). Continuing..."
                    )

            await asyncio.sleep_ms(500)

        if self.required_failures:
            msg = _t("notify_required_failures", count=len(self.required_failures))

            self._logger.error(msg)
            await self._update_slot_quantity(self._dispensed_items)

            if schedule_id:
                await self._update_schedule_status(schedule_id, "failed")

            await self._send_notify(
                level="error",
                title=_t(
                    "notify_schedule_failed" if schedule_id else "notify_drop_failed"
                ),
                body=msg,
                payload={
                    "required_failures": self.required_failures,
                    "optional_failures": self.optional_failures,
                },
                schedule_id=schedule_id,
            )
            return False

        if self.optional_failures:
            self._logger.warning(
                f"Dispense finished with {len(self.optional_failures)} optional failure(s), proceeding to open drawer."
            )

        self._logger.info("Opening drawer...")
        self._steppers.open("drawer")
        await asyncio.sleep_ms(300)

        self._logger.info(f"Waiting up to {open_timeout}s for user to take medicine...")
        await self._wait_for_user_or_timeout(open_timeout)

        self._logger.info("Closing drawer...")
        self._steppers.close("drawer")
        await asyncio.sleep_ms(300)

        self._logger.info(
            f"Opening discard gate and checking left-over pills for {close_timeout}s..."
        )
        self._check_detected = False
        self._count = 0
        self._last_check_ms = 0
        self._sensor_check.irq(trigger=DROP_IRQ_TRIGGER, handler=self._on_pill_check)

        try:
            self._steppers.open("discard")

            start_check_ms = time.ticks_ms()
            close_timeout_ms = close_timeout * 1000

            while time.ticks_diff(time.ticks_ms(), start_check_ms) < close_timeout_ms:
                if self._sensor_check.value() == 0 and not self._check_detected:
                    self._check_detected = True
                    self._count = max(1, self._count)
                await asyncio.sleep_ms(50)

            if self._check_detected:
                self._record_taken_failures()
                msg = _t("notify_untaken")
                self._logger.error(msg)
                self._steppers.close("discard")

                if schedule_id:
                    await self._update_schedule_status(schedule_id, "failed")

                await self._update_slot_quantity(self._dispensed_items)

                await self._send_notify(
                    level="error",
                    title=_t("notify_medicine_not_taken"),
                    body=msg,
                    payload={
                        "optional_failures": self.optional_failures,
                        "taken_failures": self.taken_failures,
                    },
                    schedule_id=schedule_id,
                )
                return False

        finally:
            self._sensor_check.irq(handler=None)

        self._logger.info(
            "No left-over pills detected. Closing discard gate (1/16, ccw)..."
        )
        self._steppers.close("discard")

        if self.optional_failures:
            msg = _t("notify_optional_failures", count=len(self.optional_failures))

            self._logger.warning(msg)
            await self._send_notify(
                level="warning",
                title=_t(
                    "notify_schedule_warning" if schedule_id else "notify_drop_warning"
                ),
                body=msg,
                payload={"optional_failures": self.optional_failures},
                schedule_id=schedule_id,
            )
        else:
            msg = _t("notify_success")
            self._logger.info(msg)
            await self._send_notify(
                level="info",
                title=_t(
                    "notify_schedule_completed"
                    if schedule_id
                    else "notify_drop_completed"
                ),
                body=msg,
                schedule_id=schedule_id,
            )

        self._logger.info("Medicine schedule cycle completed successfully!")
        if schedule_id:
            await self._update_schedule_status(schedule_id, "completed")
        else:
            await self._update_slot_quantity(self._dispensed_items)

        return True

    def _on_pill_drop(self, pin: Pin) -> None:
        now = time.ticks_ms()
        if time.ticks_diff(now, self._last_drop_ms) < 200:
            return

        if pin.value() == 0:
            self._last_drop_ms = now
            self._count += 1

    def _on_pill_check(self, pin: Pin) -> None:
        now = time.ticks_ms()
        if time.ticks_diff(now, self._last_check_ms) < 200:
            return
        if pin.value() == 0:
            self._last_check_ms = now
            self._check_detected = True
            self._count += 1

    def _record_taken_failures(self) -> None:
        remaining = self._count

        for item in self._dispensed_items:
            if remaining <= 0:
                break

            quantity = min(int(item["quantity"]), remaining)
            self.taken_failures.append(
                {
                    "slot": item["slot"],
                    "quantity": quantity,
                    "medicine": item["medicine"],
                    "isRequired": item["isRequired"],
                }
            )
            remaining -= quantity

    async def _wait_for_user_or_timeout(self, timeout_s: int) -> None:
        self._button.clear_pressed()
        start_ms = time.ticks_ms()
        timeout_ms = timeout_s * 1000
        last_beep_ms = time.ticks_ms() - 1000  # pyright: ignore[reportOperatorIssue]

        while time.ticks_diff(time.ticks_ms(), start_ms) < timeout_ms:
            if self._button.consume_pressed():
                self._logger.info("User pressed button!")
                self._buzzer.play(880, 0.1)
                break

            now = time.ticks_ms()
            if time.ticks_diff(now, last_beep_ms) >= 600:
                last_beep_ms = now
                self._buzzer.play(440, 0.1)

            await asyncio.sleep_ms(50)
        else:
            self._logger.warning(
                f"Open timeout ({timeout_s}s) reached without button press."
            )

    async def _dispense_slot(
        self, slot: str, quantity: int, timeout_s: int = 5
    ) -> bool:
        servo = self._servos.get(slot)
        if not servo:
            self._logger.error(f"Invalid slot: {slot}")
            return False

        if quantity <= 0:
            return True

        self._logger.info(f"Slot {slot}: Dispensing {quantity} pill(s)...")
        last_seen_count = 0
        start_ms = time.ticks_ms()
        timeout_ms = timeout_s * 1000

        try:
            servo.value = SERVO_SLOW_SPEED

            while self._count < quantity:
                if self._count > last_seen_count:
                    last_seen_count = self._count
                    start_ms = time.ticks_ms()
                    self._logger.info(
                        f"Slot {slot}: Dropped {self._count}/{quantity}"
                    )
                    if self._count < quantity:
                        servo.off()
                        await asyncio.sleep_ms(150)
                        servo.value = SERVO_SLOW_SPEED

                if time.ticks_diff(time.ticks_ms(), start_ms) > timeout_ms:
                    self._logger.error(
                        f"Slot {slot}: Timeout after {timeout_s}s! "
                        f"Only dropped {self._count}/{quantity}"
                    )
                    return False

                await asyncio.sleep_ms(10)

            self._logger.info(f"Slot {slot}: Completed ({quantity}/{quantity})")
            return True

        finally:
            servo.off()

    async def _update_schedule_status(
        self, schedule_id: str, status: "Literal['completed', 'failed']"
    ) -> None:
        await self._api.post(
            f"/api/schedules/{schedule_id}/update-status",
            body={"status": status},
        )

    async def _update_slot_quantity(self, items: "list[Item]") -> None:
        quantities = {}

        for item in items:
            slot = item["slot"]
            quantity = int(item["quantity"])

            if quantity <= 0:
                continue

            quantities[slot] = quantities.get(slot, 0) + quantity

        if not quantities:
            return

        slots = [
            {"position": slot, "capacity": quantity}
            for slot, quantity in quantities.items()
        ]

        await self._api.post(
            "/api/devices/update-capacity",
            body={"mode": "subtraction", "slots": slots},
        )

        del quantities

    async def _send_notify(
        self,
        *,
        level: "Literal['info' , 'warning' , 'error']",
        title: str,
        body: str,
        payload: dict | None = None,
        schedule_id: str | None = None,
    ):
        await self._api.post(
            "/api/notifications/send",
            body={
                "level": level,
                "title": title,
                "body": body,
                "payload": payload if payload is not None else {},
                "scheduleId": schedule_id,
            },
        )
