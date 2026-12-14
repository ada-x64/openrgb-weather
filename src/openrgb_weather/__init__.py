#!/usr/bin/env python3
import os
import time

import requests
from openrgb import OpenRGBClient
from openrgb.utils import RGBColor

STOPS = [
    (32, (210, 218, 225)),  # slate white
    (60, (105, 160, 75)),   # grassy green
    (70, (245, 205, 75)),   # warm yellow
    (85, (230, 125, 105)),  # peachy red
]

#STOPS = [
#    (32, (255, 0, 0)),  # slate white
#    (60, (0, 255, 0)),   # grassy green
#    (70, (0, 255, 255)),   # warm yellow
#    (85, (0, 0, 255)),  # peachy red
#]

WEATHER_INTERVAL = 10 * 60
FADE_SECONDS = 30
FADE_STEPS = 30


def color_for_temp(temp_f):
    if temp_f <= STOPS[0][0]:
        return STOPS[0][1]
    if temp_f >= STOPS[-1][0]:
        return STOPS[-1][1]

    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        if t0 <= temp_f <= t1:
            ratio = (temp_f - t0) / (t1 - t0)
            return tuple(round(a + (b - a) * ratio) for a, b in zip(c0, c1))


def fade(devices, start, end):
    for step in range(1, FADE_STEPS + 1):
        ratio = step / FADE_STEPS
        color = RGBColor(*(
            round(a + (b - a) * ratio)
            for a, b in zip(start, end)
        ))

        for device in devices:
            device.set_color(color)
            time.sleep(0.1)

        time.sleep(max(0, FADE_SECONDS / FADE_STEPS - 0.1 * len(devices)))


def fetch_temperature():
    latitude = os.environ["LATITUDE"]
    longitude = os.environ["LONGITUDE"]

    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m",
            "temperature_unit": "fahrenheit",
            "timezone": "auto",
        },
        timeout=15,
    )
    response.raise_for_status()
    return float(response.json()["current"]["temperature_2m"])


def main():
    client = OpenRGBClient(name="Weather RGB")
    devices = client.devices
    if not devices:
        raise RuntimeError("OpenRGB found no devices.")

    current_color = STOPS[0][1]

    while True:
        try:
            temp_f = fetch_temperature()
            target_color = color_for_temp(temp_f)
            print(f"{temp_f:.1f}°F -> RGB {target_color}")
            fade(devices, current_color, target_color)
            current_color = target_color
        except Exception as exc:
            print(f"Weather/OpenRGB update failed: {exc}")

        time.sleep(WEATHER_INTERVAL)


if __name__ == "__main__":
    main()

