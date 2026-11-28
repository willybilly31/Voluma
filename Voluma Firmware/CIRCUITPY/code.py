import time

import analogio
import board
import digitalio
import keypad
import pwmio
import supervisor
import usb_cdc
import usb_hid
from neopixel_write import neopixel_write

import voluma_config as config


SLIDER_PINS = (board.A0, board.A1, board.A2)  # RV1, RV2, RV3
BUTTON_PINS = (board.D4, board.D5, board.D6)  # SW2, SW3, SW4
RGB_PINS = (board.D7, board.D8, board.D10)  # Red, green, blue

SAMPLE_SECONDS = 0.005
SEND_INTERVAL_MS = 25
FLASH_MS = 200
SLIDER_DEADBAND = 5
MAX_SLIDER_VALUE = 1023
TICKS_MASK = (1 << 29) - 1


def elapsed_ms(now, earlier):
    # CircuitPython ticks_ms wraps at 2**29.
    return (now - earlier) & TICKS_MASK


def slider_level(raw, quiet, loud):
    position = (raw - quiet) / (loud - quiet)
    return round(max(0, min(1, position)) * MAX_SLIDER_VALUE)


def slider_frame(levels):
    # deej expects three pipe-separated integers followed by CRLF.
    return ("%d|%d|%d\r\n" % tuple(levels)).encode()


def hid_action(action, keyboard, media):
    if action[0] == "media":
        usage = action[1]
        return media, bytes((usage & 0xFF, usage >> 8)), bytes(2)

    kind, modifiers, keys = action
    if kind != "keyboard" or len(keys) > 6:
        raise ValueError("A keyboard action can hold up to six keys.")
    report = bytes((modifiers, 0) + keys + (0,) * (6 - len(keys)))
    return keyboard, report, bytes(8)


def tap(action):
    if supervisor.runtime.usb_connected:
        device, press, release = action
        try:
            device.send_report(press)
            device.send_report(release)
        except OSError:
            # USB can be suspended while the board is still powered.
            pass


def set_rgb(outputs, pixel, color):
    for output, brightness in zip(outputs, color):
        # The PCB LED shares a 3.3 V anode, so a low output lights a channel.
        output.duty_cycle = (255 - brightness) * 257

    if pixel is not None:
        red, green, blue = color
        neopixel_write(pixel, bytes((green, red, blue)))


def main():
    data = usb_cdc.data
    if data is None:
        raise RuntimeError("Copy boot.py to CIRCUITPY and reconnect USB.")
    data.write_timeout = 0

    keyboard, media = usb_hid.devices
    actions = [hid_action(action, keyboard, media) for action in config.BUTTON_ACTIONS]
    buttons = keypad.Keys(
        BUTTON_PINS,
        value_when_pressed=False,
        pull=True,
        interval=SAMPLE_SECONDS,
        debounce_threshold=4,
    )

    sliders = [analogio.AnalogIn(pin) for pin in SLIDER_PINS]
    filtered = [slider.value for slider in sliders]
    levels = [
        slider_level(value >> 6, *calibration)
        for value, calibration in zip(filtered, config.SLIDER_CALIBRATION)
    ]

    outputs = [
        pwmio.PWMOut(pin, frequency=1000, duty_cycle=65535)
        for pin in RGB_PINS
    ]
    pixel = None
    if config.MIRROR_XIAO_NEOPIXEL:
        pixel_power = digitalio.DigitalInOut(board.NEOPIXEL_POWER)
        pixel_power.switch_to_output(value=True)
        pixel = digitalio.DigitalInOut(board.NEOPIXEL)
        pixel.switch_to_output(value=False)
        time.sleep(0.01)

    last_send = last_debug = flash_at = supervisor.ticks_ms()
    flash_color = current_color = None

    while True:
        now = supervisor.ticks_ms()

        for index, slider in enumerate(sliders):
            filtered[index] = (3 * filtered[index] + slider.value + 2) // 4
            value = slider_level(filtered[index] >> 6, *config.SLIDER_CALIBRATION[index])
            previous = levels[index]
            if value != previous and (
                value in (0, MAX_SLIDER_VALUE) or abs(value - previous) >= SLIDER_DEADBAND
            ):
                levels[index] = value
                flash_color, flash_at = config.SLIDER_COLORS[index], now

        event = buttons.events.get()
        while event is not None:
            if event.pressed:
                tap(actions[event.key_number])
                flash_color, flash_at = config.BUTTON_COLOR, now
            event = buttons.events.get()

        connected = data.connected
        if connected and elapsed_ms(now, last_send) >= SEND_INTERVAL_MS:
            last_send = now
            if data.out_waiting == 0:
                data.write(slider_frame(levels))

        if config.PRINT_RAW_SLIDERS and usb_cdc.console.connected:
            if elapsed_ms(now, last_debug) >= 250:
                last_debug = now
                print("Raw RV1/RV2/RV3", tuple(value >> 6 for value in filtered))

        if flash_color is not None and elapsed_ms(now, flash_at) >= FLASH_MS:
            flash_color = None
        color = flash_color or (config.CONNECTED_COLOR if connected else config.IDLE_COLOR)
        if color != current_color:
            set_rgb(outputs, pixel, color)
            current_color = color

        time.sleep(SAMPLE_SECONDS)


main()
