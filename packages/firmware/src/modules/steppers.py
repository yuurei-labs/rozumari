from lib.constants import STEPPER_DISCARD, STEPPER_DRAWER
from lib.picozero import Stepper
from lib.singleton import Singleton


class Steppers(Singleton):
    def __init__(self) -> None:
        super().__init__()

        self._drawer = Stepper(STEPPER_DRAWER)
        self._discard = Stepper(STEPPER_DISCARD)

    def _get(self, kind):
        if kind == "drawer":
            return self._drawer
        elif kind == "discard":
            return self._discard
        else:
            raise Exception("Unknown stepper")

    def open(self, kind: str):
        stepper = self._get(kind)
        stepper.rotate(
            1 / 4 if kind == "drawer" else 1 / 8,
            "cw" if kind == "drawer" else "ccw",
        )

    def close(self, kind: str):
        stepper = self._get(kind)
        stepper.rotate(
            1 / 4 if kind == "drawer" else 1 / 8,
            "ccw" if kind == "drawer" else "cw",
        )

    def get_angle(self, kind: str):
        stepper = self._get(kind)
        return stepper.angle
