#!/usr/bin/env python3
import time

from openrgb import OpenRGBClient
from openrgb.utils import RGBColor

COLORS = [
    (210, 218, 225),  # slate white
    (105, 160, 75),   # grassy green
    (245, 205, 75),   # warm yellow
    (230, 125, 105),  # peachy red
]

FADE_SECONDS = 2
FADE_STEPS = 30
PAUSE_SECONDS = 1


def set_color(devices, rgb):
    color = RGBColor(*rgb)
    for device in devices:
        device.set_color(color, fast=True)
        time.sleep(0.1)


def fade(devices, start, end):
    for step in range(1, FADE_STEPS + 1):
        ratio = step / FADE_STEPS
        rgb = tuple(
            round(a + (b - a) * ratio)
            for a, b in zip(start, end)
        )
        set_color(devices, rgb)
        time.sleep(max(0, FADE_SECONDS / FADE_STEPS - 0.1 * len(devices)))


def main():
    client = OpenRGBClient(name="Weather RGB Color Test")
    devices = client.devices

    if not devices:
        raise RuntimeError("OpenRGB found no devices.")

    current = COLORS[0]
    set_color(devices, current)
    print("Cycling through weather colors. Press Ctrl+C to stop.")

    try:
        while True:
            for target in COLORS[1:] + COLORS[:1]:
                print(f"Setting RGB {target}")
                fade(devices, current, target)
                current = target
                time.sleep(PAUSE_SECONDS)
    except KeyboardInterrupt:
        print("\nColor test stopped.")


if __name__ == "__main__":
    main()

