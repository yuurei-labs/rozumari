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
    STEPPER_DISCARD,
    STEPPER_DRAWER,
)
from lib.i18n import translate as _t
from lib.logger import Logger
from lib.picozero import Servo, Speaker, Stepper
from lib.singleton import Singleton
from modules.button import Button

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
        """Initialize the medicine dispensing system.

        Sets up the servos, stepper motors, sensors, buzzer, button, configuration,
        and notification services. Registers the pill-drop sensor interrupt.
        Skips reinitialization when the singleton instance is already initialized.
        """
        super().__init__()
        if hasattr(self, "_servos"):
            return

        self._logger = Logger("Drop")
        self._config = Config()
        self._api = Api()

        self._servos: dict[str, Servo] = {
            "0-0": Servo(SERVO00),
            "0-1": Servo(SERVO01),
            "1-0": Servo(SERVO10),
            "1-1": Servo(SERVO11),
        }

        self._stepper_drawer = Stepper(STEPPER_DRAWER)
        self._stepper_discard = Stepper(STEPPER_DISCARD)

        self._sensor_drop = Pin(SENSOR_DROP, Pin.IN, Pin.PULL_UP)
        self._sensor_check = Pin(SENSOR_CHECK, Pin.IN, Pin.PULL_UP)

        self._buzzer = Speaker(BUZZER)
        self._button = Button()

        self._drop_count = 0
        self._last_drop_ms = 0
        self._check_detected = False
        self._last_check_ms = 0

        self.optional_failures: list[Item] = []
        self.required_failures: list[Item] = []
        self._dispensed_items: list[Item] = []

        self._sensor_drop.irq(trigger=DROP_IRQ_TRIGGER, handler=self._on_pill_drop)

    async def execute(
        self, items: "list[Item]", schedule_id: str | None = None
    ) -> bool:
        """Execute a medicine dispensing cycle.

        Dispenses the requested quantities from their assigned slots, records
        optional and required dispensing failures, and aborts if any required
        item fails.

        After successful dispensing, opens the drawer, waits for the user to
        take the medicine, and checks for leftover pills. Sends notifications
        about the dispensing result.

        Args:
            items: List of medicine items containing slot, medicine name,
                quantity, and required status.
            schedule_id: Optional identifier of the associated schedule.

        Returns:
            True if the dispensing cycle completes without required failures
            or leftover pills; otherwise, False.
        """
        self.optional_failures.clear()
        self.required_failures.clear()
        self._dispensed_items.clear()

        drop_timeout = int(self._config.timeout.get("drop", 5))
        open_timeout = int(self._config.timeout.get("open", 10))
        close_timeout = int(self._config.timeout.get("close", 10))

        for item in items:
            slot = str(item.get("slot", ""))
            medicine = str(item.get("medicine", "Unknown"))
            quantity = int(item.get("quantity", 1))
            is_required = bool(item.get("isRequired", True))

            self._drop_count = 0
            success = await self._dispense_slot(slot, quantity, drop_timeout)

            if self._drop_count > 0:
                self._dispensed_items.append(
                    {
                        "slot": slot,
                        "quantity": self._drop_count,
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
        self._stepper_drawer.rotate(1 / 4, direction="cw")
        await asyncio.sleep_ms(300)

        self._logger.info(f"Waiting up to {open_timeout}s for user to take medicine...")
        await self._wait_for_user_or_timeout(open_timeout)

        self._logger.info("Closing drawer...")
        self._stepper_drawer.rotate(1 / 4, direction="ccw")
        await asyncio.sleep_ms(300)

        self._logger.info(
            f"Opening discard gate and checking left-over pills for {close_timeout}s..."
        )
        self._check_detected = False
        self._last_check_ms = 0
        self._sensor_check.irq(trigger=DROP_IRQ_TRIGGER, handler=self._on_pill_check)

        try:
            self._stepper_discard.rotate(1 / 8, direction="cw")

            start_check_ms = time.ticks_ms()
            close_timeout_ms = close_timeout * 1000

            while time.ticks_diff(time.ticks_ms(), start_check_ms) < close_timeout_ms:
                if self._check_detected or self._sensor_check.value() == 0:
                    msg = _t("notify_untaken")
                    self._logger.error(msg)
                    self._stepper_discard.rotate(1 / 8, direction="ccw")

                    if schedule_id:
                        await self._update_schedule_status(schedule_id, "failed")

                    await self._update_slot_quantity(self._dispensed_items)

                    await self._send_notify(
                        level="error",
                        title=_t("notify_medicine_not_taken"),
                        body=msg,
                        payload={"optional_failures": self.optional_failures},
                        schedule_id=schedule_id,
                    )
                    return False

                await asyncio.sleep_ms(50)

        finally:
            self._sensor_check.irq(handler=None)

        self._logger.info(
            "No left-over pills detected. Closing discard gate (1/16, ccw)..."
        )
        self._stepper_discard.rotate(1 / 8, direction="ccw")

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
            self._drop_count += 1

    def _on_pill_check(self, pin: Pin) -> None:
        now = time.ticks_ms()
        if time.ticks_diff(now, self._last_check_ms) < 200:
            return
        if pin.value() == 0:
            self._last_check_ms = now
            self._check_detected = True

    async def _wait_for_user_or_timeout(self, timeout_s: int) -> None:
        """Wait for the user to acknowledge taking the medicine.

        Monitors the button until it is pressed or the specified timeout
        expires. Plays a confirmation beep when the button is pressed and
        periodic reminder beeps while waiting.

        Args:
            timeout_s: Maximum waiting time in seconds.
        """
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
        """Dispense a specified quantity of pills from a slot.

        Activates the slot's servo and monitors the pill-drop counter until
        the requested quantity is reached or the timeout expires. Stops the
        servo between detected drops and always turns it off afterward.

        Args:
            slot: Identifier of the dispensing slot.
            quantity: Number of pills to dispense.
            timeout_s: Maximum time allowed for dispensing, in seconds.

        Returns:
            True if the requested quantity is dispensed successfully;
            otherwise, False.
        """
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

            while self._drop_count < quantity:
                if self._drop_count > last_seen_count:
                    last_seen_count = self._drop_count
                    start_ms = time.ticks_ms()
                    self._logger.info(
                        f"Slot {slot}: Dropped {self._drop_count}/{quantity}"
                    )
                    if self._drop_count < quantity:
                        servo.off()
                        await asyncio.sleep_ms(150)
                        servo.value = SERVO_SLOW_SPEED

                if time.ticks_diff(time.ticks_ms(), start_ms) > timeout_ms:
                    self._logger.error(
                        f"Slot {slot}: Timeout after {timeout_s}s! "
                        f"Only dropped {self._drop_count}/{quantity}"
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
