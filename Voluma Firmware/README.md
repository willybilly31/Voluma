# Voluma

Extract the ZIP before starting.

## XIAO RP2040

1. Download the [CircuitPython UF2 for the XIAO RP2040](https://circuitpython.org/board/seeeduino_xiao_rp2040/).
2. Hold the XIAO's **B** button while plugging it in. Copy the UF2 to the `RPI-RP2` drive.
3. Copy the three files from the ZIP's `CIRCUITPY` folder to the root of the `CIRCUITPY` drive. Unplug and reconnect the XIAO.

## Windows

1. Download `deej.exe` and put it beside `config.yaml` in the `Windows` folder. [Download deej](https://github.com/omriharel/deej/releases/tag/v0.9.10)
2. In Device Manager, find the two COM ports that appear when Voluma is plugged in. Set `com_port` in `config.yaml` to the higher one.
3. Run `deej.exe`. Play audio in Discord, Spotify, or Firefox and move its slider.

If the sliders do nothing, close deej from the system tray, try the other COM port, and reopen it.

## Change controls

- Edit `slider_mapping` in `Windows/config.yaml` to change the apps.
- Edit `BUTTON_ACTIONS` in `voluma_config.py` to change the shortcuts.
