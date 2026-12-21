import asyncio
import gc
import time

from lib.config import Config
from lib.i18n import translate as _t
from lib.schedule import Schedule
from lib.singleton import Singleton
from lib.utils import Utils
from modules.button import Button
from modules.st7735 import ST7735
from services.gen_link_qr import GenLinkQr

try:
    from typing import Literal
except:
    pass


class DisplayTask(Singleton):
    COLORS = {  # noqa: RUF012
        "info": ST7735.BLUE,
        "success": ST7735.GREEN,
        "warning": ST7735.YELLOW,
        "error": ST7735.RED,
    }

    def __init__(self) -> None:
        """Initialize the display task and its dependencies."""
        super().__init__()

        self._lcd = ST7735()
        self._utils = Utils()

        self._schedule = Schedule()
        self._last_schedule_snapshot: list = []

        self._button = Button()
        self._gen_link_qr = GenLinkQr()

        self._is_dialog: bool = False
        self._dialog_task: asyncio.Task | None = None

        self._current: tuple[int, ...] | None = None

    def layout(self) -> None:
        """Initialize the LCD layout and render the initial screen.

        Resets cached display state and renders the current time and schedule.
        """
        self._lcd.fill(ST7735.BLACK)

        device = Config().device
        name = str(device.get("name") or device.get("model") or "Rozumari")
        position = device.get("position")

        self._lcd.text(
            pos=(4, 4),
            text=f"{name}{f' - {position}' if position else ''}",
            color=ST7735.WHITE,
        )
        self._render_time(force=True)
        self._lcd.hline(pos=(4, 28), length=152, color=ST7735.BLUE)

        self._lcd.text(
            pos=(4, 34), text=_t("lcd_time_items_status"), color=ST7735.WHITE
        )
        self._lcd.hline(pos=(4, 44), length=152, color=ST7735.WHITE)

        self._last_date_hm = ""
        self._last_date_ss = ""

        self._last_schedule_snapshot = []
        self._render_schedule(force=True)

    def show_dialog(
        self,
        level: "Literal['info', 'success', 'error','warning']" = "info",
        timeout: int | None = None,
    ) -> None:
        self._is_dialog = True

        if self._dialog_task is not None:
            self._dialog_task.cancel()
            self._dialog_task = None

        if timeout is not None:
            self._dialog_task = asyncio.create_task(self._dialog_timeout_task(timeout))

        self._lcd.fill(ST7735.BLACK)

        color = self.COLORS.get(level, ST7735.WHITE)
        self._lcd.rect(pos=(4, 4), size=(152, 112), color=color)
        self._lcd.text(
            pos=(0, 12), text=_t(f"dialog_{level}"), color=color, center=True
        )

    def close_dialog(self) -> None:
        self._is_dialog = False

        task = self._dialog_task
        self._dialog_task = None
        if task is not None and task is not asyncio.current_task():
            task.cancel()

        self.layout()

    async def execute(self) -> None:
        """Run the main display loop.

        Periodically updates the displayed time and schedules, checks for
        long button presses, and performs garbage collection every 60 seconds.
        """
        last_gc_ms = time.ticks_ms()

        while True:
            if self._is_dialog == False:
                self._render_time()
                self._render_schedule()

                if self._button.check_long_press(5000):
                    await self._on_long_press_5s()

                if time.ticks_diff(time.ticks_ms(), last_gc_ms) >= 60_000:
                    gc.collect()
                    last_gc_ms = time.ticks_ms()

            await asyncio.sleep(1)

    async def _on_long_press_5s(self) -> None:
        """Handle a button long press by displaying a pairing QR code.

        Generates and displays a QR code, then waits for a button press or
        a 60-second timeout before restoring the default display layout.
        """
        self._lcd.fill(ST7735.BLACK)
        self._lcd.text(
            pos=(0, 60), text=_t("lcd_generating_qr"), color=ST7735.CYAN, center=True
        )

        matrix = await self._gen_link_qr.execute()
        if not matrix:
            self._lcd.fill(ST7735.BLACK)
            self._lcd.text(
                pos=(0, 60), text=_t("lcd_qr_failed"), color=ST7735.RED, center=True
            )
            await asyncio.sleep(2)
            self.layout()
            gc.collect()
            return

        self._draw_qr_matrix(matrix)
        del matrix
        gc.collect()

        self._button.clear_pressed()
        start_ms = time.ticks_ms()
        duration_ms = 60 * 1000

        while time.ticks_diff(time.ticks_ms(), start_ms) < duration_ms:
            if not self._button.is_active and self._button.consume_pressed():
                break
            await asyncio.sleep_ms(200)

        self.layout()

    def _render_time(self, force: bool = False) -> None:
        self._current = self._utils.get_current_time()
        date_hm = f"{self._current[2]:02d}-{self._current[1]:02d}-{self._current[0]:04d} {self._current[3]:02d}:{self._current[4]:02d}"
        date_ss = f"{self._current[5]:02d}"

        x_static, x_seconds = 4, 106

        if force or date_hm != self._last_date_hm:
            self._last_date_hm = date_hm

            self._lcd.fill_rect(pos=(x_static, 16), size=(128, 8), color=ST7735.BLACK)
            self._lcd.text(pos=(x_static, 16), text=f"{date_hm}:", color=ST7735.CYAN)

        if force or date_ss != self._last_sec:
            self._last_sec = date_ss

            self._lcd.fill_rect(pos=(x_seconds, 16), size=(16, 8), color=ST7735.BLACK)
            self._lcd.text(pos=(x_seconds, 16), text=date_ss, color=ST7735.CYAN)

    def _render_schedule(self, force: bool = False) -> None:
        schedules = self._schedule.pending_schedules

        now = self._current
        if now is None:
            return

        now_minutes = now[3] * 60 + now[4]
        now_seconds = now[5]

        def schedule_minutes(schedule):
            raw_time = str(schedule.get("time", "00:00:00"))
            parts = raw_time.split(":")

            hour = int(parts[0])
            minute = int(parts[1])
            second = int(parts[2]) if len(parts) > 2 else 0

            target = hour * 60 + minute
            diff = target - now_minutes

            if diff < -720:
                diff += 1440
            elif diff > 720:
                diff -= 1440

            return diff * 60 + second - now_seconds

        schedules = sorted(
            schedules,
            key=lambda s: (
                0 if 0 <= schedule_minutes(s) <= 900 else 1,
                schedule_minutes(s),
            ),
        )

        current_snapshot = [
            (
                s.get("time"),
                tuple(
                    (
                        item.get("medicine"),
                        item.get("quantity"),
                        item.get("isRequired"),
                    )
                    for item in s.get("items", [])
                ),
            )
            for s in schedules
        ]

        if not force and current_snapshot == self._last_schedule_snapshot:
            return

        self._last_schedule_snapshot = current_snapshot

        self._lcd.fill_rect(
            pos=(0, 48),
            size=(160, 80),
            color=ST7735.BLACK,
        )

        if not schedules:
            self._lcd.text(
                pos=(0, 76),
                text=_t("lcd_no_schedules"),
                color=ST7735.WHITE,
                center=True,
            )
            return

        y = 52
        row_height = 12

        for schedule in schedules:
            items = schedule.get("items", [])

            for index, item in enumerate(items):
                if y + row_height > 128:
                    return

                time_text = ""
                if index == 0:
                    raw_time = str(schedule.get("time", "00:00:00"))
                    time_text = raw_time[:5]

                medicine = str(item.get("medicine") or "Unknown")
                quantity = item.get("quantity", 0)
                quantity = ("0" if quantity < 9 else "") + str(quantity)

                self._lcd.text(pos=(4, y), text=f"{time_text:<5} |", color=ST7735.WHITE)
                self._lcd.text(pos=(52, y), text=medicine[:11], color=ST7735.WHITE)
                self._lcd.text(pos=(124, y), text=f"| {quantity}", color=ST7735.WHITE)

                y += row_height

    def render_items(self, items: list[dict], start_y: int = 30, max_items: int = 5):
        horizontal_padding = 12
        text_width = self._lcd.size()[0] - horizontal_padding * 2

        for index, item in enumerate(items[:max_items]):
            y = start_y + index * 10
            name = item.get("medicine") or "-"
            quantity = item.get("quantity")

            label = str(name)
            if quantity is not None:
                label = f"{label} x{quantity}"

            self._lcd.text(
                pos=(horizontal_padding, y),
                text=f"{item.get('slot', '-')}: {label}"[: text_width // 8],
                color=ST7735.WHITE,
            )

        remaining = len(items) - max_items
        if remaining > 0:
            self._lcd.text(
                pos=(0, start_y + max_items * 10),
                text=f"+{remaining} more",
                color=ST7735.YELLOW,
                center=True,
            )

    def render_items(self, items: list[dict], start_y: int = 30, max_items: int = 5):
        horizontal_padding = 12
        text_width = self._lcd.size()[0] - horizontal_padding * 2

        for index, item in enumerate(items[:max_items]):
            y = start_y + index * 10
            name = item.get("medicine") or "-"
            quantity = item.get("quantity")

            label = str(name)
            if quantity is not None:
                label = f"{label} x{quantity}"

            self._lcd.text(
                pos=(horizontal_padding, y),
                text=f"{item.get('slot', '-')}: {label}"[: text_width // 8],
                color=ST7735.WHITE,
            )

        remaining = len(items) - max_items
        if remaining > 0:
            self._lcd.text(
                pos=(0, start_y + max_items * 10),
                text=f"+{remaining} more",
                color=ST7735.YELLOW,
                center=True,
            )

    def _draw_qr_matrix(self, matrix: list[list[bool]]) -> None:
        """Render a QR code matrix on the LCD.

        Scales and centers the QR code within the display boundaries and
        draws its modules using RGB565 pixel data.

        Args:
            matrix: Two-dimensional boolean matrix representing the QR code.
        """
        self._lcd.fill(ST7735.BLACK)
        size = len(matrix)

        scale = 128 // size
        scale = max(scale, 1)

        qr_pixel_size = size * scale
        offset_x = (160 - qr_pixel_size) // 2
        offset_y = (128 - qr_pixel_size) // 2

        pad = 3
        bg_x = max(0, offset_x - pad)
        bg_y = max(0, offset_y - pad)
        bg_w = min(160 - bg_x, qr_pixel_size + pad * 2)
        bg_h = min(128 - bg_y, qr_pixel_size + pad * 2)
        self._lcd.fill_rect(pos=(bg_x, bg_y), size=(bg_w, bg_h), color=ST7735.WHITE)

        black_hi = (ST7735.BLACK >> 8) & 0xFF
        black_lo = ST7735.BLACK & 0xFF
        white_hi = (ST7735.WHITE >> 8) & 0xFF
        white_lo = ST7735.WHITE & 0xFF

        row_buf = bytearray(qr_pixel_size * scale * 2)

        for r, row in enumerate(matrix):
            idx = 0
            for cell in row:
                ch = black_hi if cell else white_hi
                cl = black_lo if cell else white_lo
                for _ in range(scale):
                    row_buf[idx] = ch
                    row_buf[idx + 1] = cl
                    idx += 2

            line_bytes = qr_pixel_size * 2
            for s in range(1, scale):
                start = s * line_bytes
                row_buf[start : start + line_bytes] = row_buf[0:line_bytes]

            y = offset_y + r * scale
            self._lcd.blit(x=offset_x, y=y, w=qr_pixel_size, h=scale, data=row_buf)

    async def _dialog_timeout_task(self, timeout: int) -> None:
        try:
            for remaining in range(timeout, 0, -1):
                self._lcd.text(
                    pos=(0, 104),
                    text=f"{remaining}s",
                    color=ST7735.WHITE,
                    center=True,
                )
                await asyncio.sleep(1)
            self.close_dialog()
        except asyncio.CancelledError:
            pass
