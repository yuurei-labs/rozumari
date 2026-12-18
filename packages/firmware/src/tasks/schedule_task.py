import asyncio
import gc

from lib.i18n import translate as _t
from lib.logger import Logger
from lib.schedule import Schedule
from lib.singleton import Singleton
from lib.utils import Utils
from services.drop import Drop
from tasks.display_task import DisplayTask
from tasks.subcribe_task import SubcribeTask

try:
    from typing import Literal
except:
    pass


class ScheduleTask(Singleton):
    def __init__(self) -> None:
        """Initialize the schedule processor and load stored schedules."""
        super().__init__()
        self._logger = Logger("ScheduleTask")
        self._drop = Drop()
        self._utils = Utils()
        self._schedule = Schedule()
        self._schedule.load()

        self._display = DisplayTask()
        self._subscribe = SubcribeTask()

    async def execute(self) -> None:
        """Run the schedule processing loop.

        Checks pending schedules against the current date and time, executes
        matching schedules, and updates their status based on execution results.
        Optional and required item failures are logged separately.

        The task synchronizes its execution interval with the beginning of
        each minute and performs garbage collection after each processing cycle.
        """
        self._logger.info("Schedule processor task started.")

        while True:
            try:
                current = self._utils.get_current_time()
                current_date = f"{current[0]:04d}-{current[1]:02d}-{current[2]:02d}"
                current_time = f"{current[3]:02d}:{current[4]:02d}"

                pending_schedules = self._schedule.pending_schedules

                for s in pending_schedules:
                    s_date = s.get("date")
                    s_time = s.get("time", "00:00:00")[:5]
                    s_id = s.get("id")

                    if s_date == current_date and s_time == current_time:
                        self._logger.info(
                            f"Triggering schedule [{s_id}] at {current_date} {current_time}"
                        )

                        items = s.get("items", [])
                        self._show_schedule_dialog("info", items)

                        if await self._subscribe.run_http(self._drop, items, s_id):
                            self._schedule.update_status(s_id, "completed")
                            if self._drop.optional_failures:
                                self._logger.warning(
                                    f"Schedule [{s_id}] completed with optional failures: "
                                    f"{[i.get('slot') for i in self._drop.optional_failures]}"
                                )
                                self._show_schedule_dialog("warning", items, timeout=3)
                            else:
                                self._logger.info(
                                    f"Schedule [{s_id}] completed successfully!"
                                )
                                self._show_schedule_dialog("success", items, timeout=3)
                        else:
                            self._schedule.update_status(s_id, "failed")
                            self._logger.error(
                                f"Schedule [{s_id}] failed! Required items failed: "
                                f"{[i.get('slot') for i in self._drop.required_failures]}"
                            )
                            self._show_schedule_dialog("error", items, timeout=3)

            except Exception as e:
                self._logger.error(f"Error in ScheduleTask loop: {e}")
                self._show_schedule_dialog("error", items, timeout=3)
            finally:
                gc.collect()

            now_sec = self._utils.get_current_time()[5]
            sleep_time = 60 - now_sec
            if sleep_time <= 0:
                sleep_time = 60

            await asyncio.sleep(sleep_time)

    def _show_schedule_dialog(
        self,
        level: "Literal['info', 'success', 'error', 'warning']",
        items: list,
        timeout: int | None = None,
    ) -> None:
        self._display.show_dialog(level, timeout=timeout)

        self._display._lcd.text(
            pos=(0, 30),
            text=_t("dialog_schedule"),
            color=self._display._lcd.WHITE,
            center=True,
        )

        self._display.render_items(items, start_y=45, max_items=5)
