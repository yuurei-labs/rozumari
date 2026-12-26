import time

from machine import Pin

from lib.constants import BUTTON, SENSOR_DROP
from lib.picozero import Button
from modules.st7735 import ST7735

lcd = ST7735()
ir = Pin(SENSOR_DROP)
button = Button(BUTTON)
count, last_drop_ms = 0, 0


def on_detect(pin: Pin):
    global count, last_drop_ms

    now = time.ticks_ms()
    if time.ticks_diff(now, last_drop_ms) < 500:
        return

    value = pin.value()
    if value == 0:
        last_drop_ms = now
        count += 1
        print(f"detected: {count}")


def on_click():
    global count
    count = 0
    print("reset")


lcd.init()
lcd.rotation(1)
lcd.fill(ST7735.BLACK)

ir.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=on_detect)
button.when_activated = on_click


while True:
    lcd.text(
        pos=(0, 56),
        text=f"Detected: {count:02d}",
        color=ST7735.WHITE,
        size=2,
        center=True,
    )
